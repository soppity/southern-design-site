"""The index behind the site's search box.

One entry per page a buyer might be looking for. Each entry has the title and one line that are shown in the results,
plus words that are matched but never shown: what the page covers, and the words buyers actually type
(symptoms, abbreviations, other spellings of a brand name).

build.py writes the result to site/assets/search.json. site.js fetches it the first time a search box is used."""
import re
from pumptypes import PUMP_PAGES
from brands import NO_PAGE, PT_TEXT

# Words buyers type that the page itself may not use. Only add a word where the page really answers it.
SAID_AS = {
 # problem guides: the symptom as an operator would describe it
 "types-of-mechanical-seals": "single double dual tandem cartridge component pusher bellows split packing gland flush plan api 682 seal selection balanced unbalanced tandem back-to-back face materials silicon carbide viton epdm",
 "mechanical-seal-cross-reference": "cross reference interchange equivalent replacement john crane type 1 type 2 type 21 us seal type e type d shaft size identify seal",
 "mag-drive-vs-mechanical-seal-pump": "sealless vs sealed magnetic drive versus mechanical seal comparison which pump",
 "ansi-vs-api-610-pumps": "ansi vs api asme b73.1 api 610 centerline mounted refinery difference",
 "seal-pot": "seal pot reservoir barrier fluid buffer fluid plan 52 plan 53 53a thermosyphon seal support system level dropping",
 "mechanical-seal-keeps-failing": "seal leak leaking leaks leakage dripping seal failure failed seal faces o-ring flush short seal life",
 "pump-cavitation": "noise noisy loud gravel marbles rattling crackling npsh suction vibration pitting impeller damage",
 "pump-running-off-curve": "bep best efficiency point oversized throttled low flow high flow vibration recirculation overload amps motor tripping",
 "pump-bearing-failure": "bearing hot overheating temperature noisy bearing oil grease lubrication contamination vibration",
 "npsh-calculation": "npsh npsha npshr net positive suction head available required suction pressure vapor pressure margin cavitation boiling hot liquid",
 "calculate-pump-mtbf": "mtbf mean time between failures bad actors kpi metrics failure rate",
 "water-hammer-pulsation": "banging bang knocking hammering surge pulsation pipe shaking vibration slam pressure spike",
 "mag-drive-pump-failure": "magnetic drive magdrive sealless decoupling decoupled dry run dry running no flow overheating melted",
 "repair-or-replace-pump": "rebuild overhaul new pump old pump obsolete cost worth repairing",
 "pump-reliability-program": "reliability programme rcm preventive predictive maintenance plan fewer failures",
 # services
 "pump-repair": "rebuild overhaul fix broken failed repair shop rotating equipment rcfa root cause failure analysis warranty turnaround test inspection report pump down emergency",
 "mechanical-seal-repair": "seal rebuild seal exchange reconditioned lapping refurbish cartridge seal repair industrial",
 "field-service": "installation install technician on site onsite turnkey maintenance outage planned troubleshooting",
 "hydraulic-system-analysis": "system curve simulation model sizing design engineering piping",
 "reliability-management": "rms reliability management system mtbf failure tracking root cause contract",
 "lubrication-training-audits": "icml mlt mla oil analysis lubrication course certification audit",
 # manufacturers: other spellings, parent brands, common abbreviations
 "american-marsh": "americanmarsh american-marsh",
 "aplex": "pentair plunger triplex",
 "aurora": "pentair",
 "fairbanks": "pentair fairbanks nijhuis fairbanks morse",
 "finish-thompson": "fti finishthompson db series db6 db8 db11 db15 db22 uc series pump parts",
 "graco": "aodd quantm husky 205 307 515 716 1050 1590 2150 3300 solotech rebuild kit parts",
 "nomad": "aodd",
 "john-crane": "johncrane crane type 1 type 2 type 21 8-1 5610 5620 4610 cartridge",
 "us-seal": "us seal usseal u s seal",
 "cla-val": "claval cla val 90-01 50-01 100-01 hytrol 60-11 81-02 210-01 crd crl pilot rebuild kit repair kit parts",
 "lube-it": "lubeit lube it",
 "load-controls": "loadcontrols",
 "basetek": "base tek",
 "toshiba": "vfd vsd variable speed drive as3 s15 g9 eqp global",
 "weg": "w22 cfw500 cfw11 cfw300 ssw07 vfd soft starter motor parts",
 "nibco": "ld-2000 ld2000 wd-2000 butterfly",
 "hisco": "goulds 3196 durco mark 3 flowserve summit 2196 ansi parts aftermarket replacement",
 "blacoh": "dampener dampeners damper pulsation surge",
 "pmv": "positioner",
 # industries
 "chemical": "chemical plant corrosive acid caustic hazardous",
 "pulp-paper": "paper mill pulp mill stock",
 "water-wastewater": "municipal utility treatment plant lift station sewage wwtp",
 "power-generation": "power plant power station utility",
 "pharmaceutical": "pharma",
 "steel": "steel mill",
 "bio-energy": "bioenergy biofuel",
}
PUMP_TYPE_WORDS = {
 "ANSI centrifugal process pumps": "ansi end suction centrifugal chemical process pump",
 "Split case and vertical turbine pumps": "double suction horizontal split case vertical turbine vtp water municipal",
 "Magnetic drive (sealless) pumps": "mag drive mag-drive magdrive sealless seal-less lined etfe pfa",
 "Air-operated and electric diaphragm pumps": "aodd air operated double diaphragm eodd electric diaphragm pneumatic",
 "Gear pumps": "gear positive displacement metering",
 "High-pressure reciprocating pumps": "plunger piston triplex high pressure positive displacement",
 "Submersible and self-priming pumps": "submersible sump dewatering self priming trash pump",
 "Peristaltic pumps": "hose pump tube",
 "Mixers and agitators": "mixer agitator tank mixing top entry side entry",
 "Positive displacement pumps": "pd pump positive displacement rotary reciprocating gear diaphragm peristaltic plunger",
 "Chemical transfer pumps": "chemical transfer acid caustic solvent bleach unloading corrosive",
 "Metering pumps": "metering dosing dose chemical feed injection",
 "Slurry pumps": "slurry abrasive solids sludge lime mud tailings hose pump",
 "Sanitary pumps": "sanitary hygienic food grade beverage dairy pharmaceutical cip clean in place 3-a fda",
 "Drum pumps": "drum barrel tote ibc container unloading transfer 55 gallon",
 "Pump skids": "skid package packaged system chemical feed skid injection skid dosing skid duplex engineered",
 "ANSI pump replacement parts": "goulds 3196 stx mtx ltx xlt parts impeller casing power end durco mark 3 flowserve summit 2196 aftermarket replacement interchangeable",
}
# Territories: the names buyers type. Manufacturers match on state names only, so a city or an abbreviation finds the location pages first.
STATE_NAMES = {"ar": "arkansas", "md": "maryland dc delaware", "va": "virginia north south carolina carolinas"}
PLACES = {"ar": "arkansas ar el dorado", "md": "maryland md dc washington delaware de millersville baltimore annapolis",
          "va": "virginia va north carolina nc south carolina sc carolinas"}

def _plain(x):
    """Text out of the content structures: strings, lists and tuples, with [[path|text]] links reduced to their text."""
    if isinstance(x, str): return re.sub(r"\[\[[^|\]]*\|([^\]]+)\]\]", r"\1", re.sub(r"<[^>]+>", " ", x))
    return " ".join(_plain(i) for i in x)

def _words(*parts):
    """Lower-case, de-duplicated words, in first-seen order."""
    seen = []
    for w in re.sub(r"[^a-z0-9]+", " ", " ".join(parts).lower().replace("&", " and ")).split():
        if w not in seen and len(w) > 1: seen.append(w)
    return seen

def _cap(s): return s[0].upper() + s[1:]

def build_index(B, GUIDES, SERVICES, INDUSTRIES, CATS, CAT_COPY, TERR, LOC, PUMP_TYPES, terr_tag, st_members, phone):
    """Each entry: t title, k kind, u address, s the line shown under the title,
    h words that say what the page is for (matched strongly), w words from the body of the page (matched weakly)."""
    E = []
    def add(title, kind, path, sub, strong, weak="", browse=True):
        seen = set(_words(title))
        h = [w for w in _words(strong) if w not in seen]; seen |= set(h) | set(_words(sub))
        E.append(dict(t=title, k=kind, u=path, s=sub, h=" ".join(h), w=" ".join(w for w in _words(weak) if w not in seen), browse=browse))

    for g in GUIDES:
        sub = g["h1"].split(": ", 1)[1] if g["h1"].startswith(g["nav"] + ": ") else g["h1"]
        add(g["nav"], "Problem guide", f"problems/{g['slug']}/", _cap(sub), g["query"] + " " + SAID_AS.get(g["slug"], ""),
            " ".join([g["short"], _plain(g["table"][2]), " ".join(h for h, _ in g["sections"]), " ".join(q for q, _ in g["faq"])]))

    for b in sorted(B.values(), key=lambda x: x["name"].lower()):
        add(b["name"], "Manufacturer", f"manufacturers/{b['slug']}/", f"{_cap(b['noun'])} · {terr_tag(b['terr'])}",
            " ".join([b["noun"], " ".join(b["items"]), SAID_AS.get(b["slug"], "")]), " ".join([b["line"], CATS[b["cat"]][1], " ".join(STATE_NAMES[t] for t in b["terr"])]))

    for c, (cslug, cname, cnav) in CATS.items():
        add(cnav, "Product", f"products/{cslug}/", CAT_COPY[c][1], cname + " supplier distributor", " ".join(b["name"] for b in B.values() if b["cat"] == c))
    PT = {p["pt"]: p for p in PUMP_PAGES}
    for pt, slugs in PUMP_TYPES:
        p = PT.get(pt)
        if p:
            add(p["nav"], "Pump type", f"products/pumps/{p['slug']}/", (PT_TEXT.get(pt) or "From " + ", ".join(B[s]["name"] if s in B else NO_PAGE[s][0] for s in slugs)),
                " ".join([pt, p["query"].replace("/", " "), PUMP_TYPE_WORDS.get(pt, "")]), _plain([p["how"], p["good"], [q for q, _ in p["faq"]]]))
        else:
            add(pt, "Pump type", "products/pumps/", (PT_TEXT.get(pt) or "From " + ", ".join(B[s]["name"] if s in B else NO_PAGE[s][0] for s in slugs)), PUMP_TYPE_WORDS.get(pt, ""), browse=False)

    for s in SERVICES:
        add(s["nav"], "Service", f"services/{s['slug']}/", s["lede"], " ".join([s["h1"], SAID_AS.get(s["slug"], "")]),
            " ".join([s["query"], " ".join(h for h, _ in s["sections"]), " ".join(_plain(bl) for _, bl in s["sections"]), " ".join(q for q, _ in s["faq"])]))

    for i in INDUSTRIES:
        add(i["name"], "Industry", f"industries/{i['slug']}/", i["h1"], "industry plants " + SAID_AS.get(i["slug"], ""), _plain(i["supply"]))

    for t, (slug, tname, tlong) in TERR.items():
        L = LOC[t]; here = PLACES[t] + " " + tlong
        add(tname, "Location", f"locations/{slug}/", f"{L['office']}{', ' + L['addr'][1].split(',')[0] if L['pa'] else ''} · {L['phone']}",
            here + " office address location", "near me distributor supplier pumps seals valves repair")
        add(f"Pump repair in {tname}", "Location", f"locations/{slug}/pump-repair/", f"Repair with the cause of failure written down. Call {L['phone']}.",
            here + " repair shop rebuild overhaul", "mechanical seal repair field service near me")
        for c in CATS:
            ms = st_members(t, c)
            if ms: add(f"{CATS[c][2]} in {tname}", "Location", f"locations/{slug}/{CATS[c][0]}/", ", ".join(x["name"] for x in ms), here + " distributor supplier " + CATS[c][1])

    add(f"Equipment down? Call {phone}", "Call", "tel:+1" + re.sub(r"\D", "", phone), "Or send the details and mark the request \u201cEquipment is down\u201d.", "pump emergency urgent breakdown broken stopped failed asap rush", browse=False)
    add("Request a quote", "Page", "contact/", f"One short form, or call {phone} if equipment is down.", "quote price pricing cost rfq lead time order buy purchase contact phone number email address offices")
    add("All manufacturers", "Page", "manufacturers/", "The full line card, A to Z, with the states where each is supplied.", "brands line card lines represented", browse=False)
    add("About Southern Design", "Page", "about/", "A product supplier and a reliability partner in one company.", "company history who we are sdm southern design and mechanical", browse=False)
    add("Customer portal login", "Page", "http://rms.mysoutherndesign.com/client", "Sign in to the Reliability Management System.", "log in sign in rms account client", browse=False)
    return E
