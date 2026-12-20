# Manufacturer data. "line" text follows Southern Design's own regional line sheets.
# terr: territories whose 2024 line sheet lists the brand.
A, M, V = "ar", "md", "va"
BRANDS = [
 # slug, name, category, short product noun, line description, extra bullets, territories, related guides
 ("american-marsh", "American Marsh", "pumps", "pumps", "Self-priming, split case and vertical turbine pumps for water, municipal and general industrial duty.",
  ["Self-priming pumps", "Horizontal split case pumps", "Vertical turbine pumps", "End suction pumps"], [A, M, V], ["pump-cavitation", "pump-running-off-curve"]),
 ("aplex", "Aplex", "pumps", "reciprocating pumps", "High-pressure reciprocating pumps built to withstand harsh conditions.",
  ["High-pressure plunger and piston pumps", "Duties where a centrifugal pump cannot make the pressure"], [M], ["water-hammer-pulsation"]),
 ("aurora", "Aurora", "pumps", "pumps", "Split case and general industry pumps.",
  ["Horizontal split case pumps", "End suction and inline pumps", "General industrial and building-services duty"], [M], ["pump-cavitation", "pump-running-off-curve"]),
 ("ebara", "Ebara", "pumps", "submersible pumps", "Heavy-duty dewatering and submersible sump pumps.",
  ["Submersible dewatering pumps", "Submersible sump pumps"], [A], ["repair-or-replace-pump"]),
 ("fairbanks", "Fairbanks", "pumps", "pumps", "Heavy-duty vertical turbine and split case pumps.",
  ["Vertical turbine pumps", "Horizontal split case pumps", "Municipal water and wastewater duty"], [M], ["pump-cavitation", "pump-running-off-curve"]),
 ("finish-thompson", "Finish Thompson", "pumps", "chemical pumps", "Sealless mag-drive, self-priming, vertical and stainless steel centrifugal pumps, drum and barrel pumps, and FTI Air air-operated double diaphragm pumps.",
  ["Sealless magnetic drive centrifugal pumps in polypropylene, PVDF and ETFE-lined ANSI-dimensional designs", "Self-priming magnetic drive pumps", "Vertical sealless pumps", "Stainless steel centrifugal pumps", "Drum and barrel pumps", "FTI Air air-operated double diaphragm (AODD) pumps"], [A, M, V], ["mag-drive-pump-failure", "mag-drive-vs-mechanical-seal-pump", "water-hammer-pulsation"]),
 ("graco", "Graco", "pumps", "diaphragm and peristaltic pumps", "Electric and air-operated diaphragm pumps and peristaltic pumps, including the Graco Quantm electric diaphragm range.",
  ["Air-operated double diaphragm pumps", "Graco Quantm electric diaphragm pumps", "Peristaltic (hose) pumps"], [A, M, V], ["water-hammer-pulsation"]),
 ("hisco", "Hisco", "pumps", "ANSI pumps and parts", "ANSI centrifugal pumps, including parts to fit Goulds, Flowserve and Summit pumps, plus self-priming trash pumps.",
  ["ANSI centrifugal process pumps", "Replacement parts to fit Goulds, Flowserve and Summit ANSI pumps", "Self-priming trash pumps"], [A, M, V], ["repair-or-replace-pump", "ansi-vs-api-610-pumps", "pump-running-off-curve", "mechanical-seal-keeps-failing"]),
 ("john-crane", "John Crane", "seals", "mechanical seals", "Mechanical seals and seal support systems.",
  ["Cartridge and component mechanical seals", "Seal support systems", "Seal selection for the fluid, pressure and temperature"], [M], ["mechanical-seal-keeps-failing", "types-of-mechanical-seals", "mechanical-seal-cross-reference", "seal-pot"]),
 ("liquiflo", "Liquiflo", "pumps", "gear pumps", "Mag-drive and sealed gear pumps in corrosion-resistant materials.",
  ["Magnetic drive gear pumps", "Sealed gear pumps", "Metering and transfer of corrosive chemicals"], [A, M, V], ["mag-drive-pump-failure"]),
 ("lotus", "Lotus", "pumps", "industrial mixers", "Custom-engineered bottom, top and side-entry industrial mixers.",
  ["Top-entry mixers", "Side-entry mixers", "Bottom-entry mixers"], [M], []),
 ("nomad", "Nomad", "pumps", "AODD pumps and parts", "Aftermarket air-operated diaphragm pumps and parts.",
  ["Air-operated double diaphragm pumps", "Aftermarket AODD replacement parts"], [A, M, V], ["water-hammer-pulsation", "repair-or-replace-pump"]),
 ("ppc", "PPC", "seals", "mechanical seals", "Metal bellows, split and pusher mechanical seals.",
  ["Metal bellows seals", "Split seals", "Pusher seals"], [A, M, V], ["mechanical-seal-keeps-failing", "types-of-mechanical-seals", "mechanical-seal-cross-reference"]),
 ("richter", "Richter", "pumps", "PFA-lined pumps and valves", "PFA-lined mag-drive and sealed pumps with solids-handling capability, plus PFA-lined control, relief and sampling valves.",
  ["PFA-lined magnetic drive pumps", "PFA-lined mechanically sealed pumps", "PFA-lined control, relief and sampling valves"], [A, M, V], ["mag-drive-pump-failure", "mag-drive-vs-mechanical-seal-pump"]),
 ("sulzer", "Sulzer", "pumps", "pumps, agitators and mixers", "Pumps, agitators, mixers and separators.",
  ["Process pumps", "Agitators and mixers", "Separators"], [A], ["pump-running-off-curve", "mechanical-seal-keeps-failing"]),
 ("toshiba", "Toshiba", "motors", "motors and drives", "Electric motors, drives and control panels.",
  ["Electric motors", "Variable frequency drives", "Control panels"], [A, M, V], ["pump-running-off-curve", "pump-bearing-failure"]),
 ("weg", "WEG", "motors", "motors and drives", "Electric motors, variable frequency drives and soft starters.",
  ["Electric motors", "Variable frequency drives", "Soft starters and controls"], [A, M, V], ["pump-running-off-curve", "pump-bearing-failure"]),
 ("us-seal", "U.S. Seal Mfg.", "seals", "component seals", "Component mechanical seals supporting a wide range of pump applications.",
  ["Component mechanical seals", "Replacement seals for common pump models"], [A, M, V], ["mechanical-seal-keeps-failing", "types-of-mechanical-seals", "mechanical-seal-cross-reference"]),
 ("amrri", "AMRRI", "reliability", "lubrication audits and training", "Lubrication audit and training services.",
  ["Plant lubrication audits", "ICML certification training"], [A, M, V], ["pump-bearing-failure"]),
 ("basetek", "BaseTek", "reliability", "pump baseplates", "Corrosion-resistant foundations and baseplates to fit ANSI and close-coupled pumps.",
  ["Corrosion-resistant pump baseplates", "Foundations for ANSI and close-coupled pumps"], [A, M, V], ["pump-bearing-failure", "repair-or-replace-pump"]),
 ("blacoh", "Blacoh", "reliability", "pulsation dampeners and surge suppressors", "Fluid control products that solve pulsation, vibration, water hammer and surge in pump systems.",
  ["Pulsation dampeners", "Surge suppressors", "Inlet stabilizers"], [A, M, V], ["water-hammer-pulsation"]),
 ("flexicraft", "Flexicraft", "reliability", "flexible piping", "Flexible piping solutions, Hosecraft USA hoses and Stayflow strainers.",
  ["Expansion joints and flexible connectors", "Hosecraft USA hoses", "Stayflow strainers"], [A, M, V], ["water-hammer-pulsation", "pump-cavitation"]),
 ("isomag", "Isomag", "reliability", "bearing isolators", "Magnetic bearing isolators.",
  ["Magnetic face bearing isolators", "Protection against water and dust entering bearing housings"], [M], ["pump-bearing-failure"]),
 ("inpro-seal", "Inpro/Seal", "reliability", "bearing isolators and shaft seals", "Bearing isolators and compound shaft seals that keep contamination out of bearing housings.",
  ["Bearing isolators", "Compound bearing isolators", "Air mizer shaft seals"], [A, M, V], ["pump-bearing-failure"]),
 ("load-controls", "Load Controls", "reliability", "pump power monitors", "Power monitors for equipment protection.",
  ["Motor power monitors", "Trips on underload (dry running) and overload"], [A, M, V], ["mag-drive-pump-failure", "pump-running-off-curve", "mechanical-seal-keeps-failing"]),
 ("lube-it", "Lube-It", "reliability", "lubrication management software", "Software that organizes machine lubrication data for precision lubrication practice.",
  ["Lubrication routes and schedules", "Lubricant and machine records"], [A, M, V], ["pump-bearing-failure"]),
 ("sdm-mri", "SDM MRI", "reliability", "condition monitoring", "Real-time condition monitoring that detects off-design operation and predicts equipment failure.",
  ["Real-time condition monitoring", "Alerts on off-design operation"], [A, M, V], ["pump-running-off-curve", "calculate-pump-mtbf"]),
 ("safematic", "Safematic", "reliability", "seal water control", "Seal water control and monitoring devices.",
  ["Seal water flow control", "Seal water monitoring"], [A, M, V], ["mechanical-seal-keeps-failing", "types-of-mechanical-seals"]),
 ("trico", "Trico", "reliability", "lubrication equipment", "Lubrication protection equipment and lubrication management.",
  ["Constant level oilers", "Breathers and sight glasses", "Lubrication management"], [A, M, V], ["pump-bearing-failure"]),
 ("cla-val", "Cla-Val", "valves", "automatic control valves", "A full line of automatic control valves.",
  ["Pressure reducing and relief valves", "Pump control valves", "Level control valves"], [A, M, V], ["water-hammer-pulsation"]),
 ("nibco", "NIBCO", "valves", "valves", "Butterfly, ball, gate, globe and check valves.",
  ["Butterfly valves", "Ball valves", "Gate, globe and check valves"], [A, M, V], ["water-hammer-pulsation"]),
 ("pmv", "PMV", "valves", "valve positioners", "Modular positioners, switches and feedback signals for valve automation.",
  ["Valve positioners", "Limit switches", "Position feedback"], [A, M, V], ["water-hammer-pulsation"]),
]
CATS = {
 "pumps": ("pumps", "Industrial pumps", "Pumps"),
 "seals": ("mechanical-seals", "Mechanical seals", "Mechanical seals"),
 "valves": ("valves", "Valves and valve automation", "Valves and automation"),
 "motors": ("motors-drives", "Motors and drives", "Motors and drives"),
 "reliability": ("reliability-accessories", "Reliability accessories", "Reliability accessories"),
}
TERR = {
 "ar": ("arkansas", "Arkansas", "Arkansas"),
 "md": ("maryland-dc-delaware", "Maryland, DC and Delaware", "Maryland, DC and Delaware"),
 "va": ("virginia-carolinas", "Virginia and the Carolinas", "Virginia, North Carolina and South Carolina"),
}
PUMP_TYPES = [
 ("ANSI centrifugal process pumps", ["hisco", "sulzer"]),
 ("Split case and vertical turbine pumps", ["american-marsh", "aurora", "fairbanks"]),
 ("Magnetic drive (sealless) pumps", ["finish-thompson", "richter", "liquiflo"]),
 ("Air-operated and electric diaphragm pumps", ["graco", "finish-thompson", "nomad"]),
 ("Gear pumps", ["liquiflo"]),
 ("High-pressure reciprocating pumps", ["aplex"]),
 ("Submersible and self-priming pumps", ["ebara", "american-marsh", "hisco", "finish-thompson"]),
 ("Peristaltic pumps", ["graco"]),
 ("Mixers and agitators", ["milton-roy", "sulzer"]),
 # Category and application pages (long-tail research, December 2026). Makers are drawn from the types above.
 ("Positive displacement pumps", ["liquiflo", "graco", "finish-thompson", "nomad", "aplex"]),
 ("Chemical transfer pumps", ["finish-thompson", "richter", "graco", "liquiflo", "nomad"]),
 ("Metering pumps", ["liquiflo", "graco"]),
 ("ANSI pump replacement parts", ["hisco"]),
 # Confirmed by Southern Design, December 2026: they supply slurry, sanitary and drum pumps and build pump skids.
 ("Slurry pumps", ["graco", "nomad", "sulzer"]),
 ("Sanitary pumps", ["q-pumps", "graco"]),
 ("Drum pumps", ["finish-thompson", "graco"]),
 ("Pump skids", []),
]
# Makers named in the pump type lists that do not have a manufacturer page yet: slug -> (name, one line).
NO_PAGE = {
 "milton-roy": ("Milton Roy", "Industrial mixers and agitators."),
 "q-pumps": ("Q-Pumps", "Sanitary pumps for food, beverage and pharmaceutical plants."),
}
# Text shown in place of a list of makers, where Southern Design asked for it.
PT_TEXT = {"Pump skids": "Custom engineered solutions for any pumping arrangement."}

# Models and series buyers search by (keyword research, December 2026). Shown as a table on the manufacturer page.
# For Southern Design to confirm: which of these they quote, and where parts and rebuild kits are supplied.
# slug: (what the section is called, one line above the table, [[model or series, what it is]])
MODELS = {
 "hisco": ("Hisco ANSI pumps and replacement parts", "Send the pump make, model, size and frame size from the nameplate. We quote the parts or a complete pump.", [
  ["Parts to fit Goulds 3196", "Impellers, casings, shafts, sleeves and bearing frames. See [[products/pumps/goulds-3196-ansi-pump-parts/|replacement parts for Goulds 3196 and other ANSI pumps]]."],
  ["Parts to fit Flowserve and Summit ANSI pumps", "Replacement wet-end and power-end parts, matched to the model and size"],
  ["Complete ANSI pumps", "Built to ASME B73.1 dimensions, so they fit the baseplate and piping of the pump they replace"],
  ["Self-priming trash pumps", "For solids-laden water"],
 ]),
 "weg": ("WEG motors, drives and soft starters by series", "Send the nameplate data or the catalog number and we will quote the motor, drive or starter and its lead time.", [
  ["W22", "Three-phase induction motors in NEMA frames, the general-purpose and severe-duty range"],
  ["CFW500", "Variable frequency drive for pumps, fans and general machine duty"],
  ["CFW11", "Variable frequency drive for larger motors and more demanding control"],
  ["CFW300", "Compact variable frequency drive for small motors"],
  ["SSW07", "Soft starter that brings a motor up to speed gently, cutting starting current and pressure surge"],
  ["Motor parts", "Replacement parts for installed WEG motors. Send the motor's nameplate."],
 ]),
 "cla-val": ("Cla-Val valve models and parts", "Send the model number and size from the valve's nameplate. We quote the valve, the pilot or the rebuild kit.", [
  ["100-01 Hytrol", "The basic diaphragm main valve that most Cla-Val control valves are built on"],
  ["90-01", "Pressure reducing valve: holds a steady downstream pressure"],
  ["50-01", "Pressure relief and pressure sustaining valve"],
  ["60-11", "Booster pump control valve: opens and closes slowly as the pump starts and stops"],
  ["81-02", "Check valve with controlled opening and closing"],
  ["210-01", "Altitude valve for controlling the level in a tank or reservoir"],
  ["CRD and CRL pilots", "The pressure reducing (CRD) and pressure relief (CRL) pilots that set what the main valve does"],
  ["Parts and rebuild kits", "Diaphragms, discs, seats and repair kits for installed valves"],
 ]),
 "graco": ("Graco Husky, Quantm and SoloTech models and parts", "Send the model or the configuration number from the pump's tag. We quote the pump, the parts or the rebuild kit.", [
  ["Husky 205 and 307", "1/4 in and 3/8 in air-operated double diaphragm pumps for small transfers and dosing"],
  ["Husky 515 and 716", "1/2 in and 3/4 in air-operated double diaphragm pumps"],
  ["Husky 1050", "1 in air-operated double diaphragm pump, the most widely used size"],
  ["Husky 1590, 2150 and 3300", "1-1/2 in, 2 in and 3 in pumps for higher flows"],
  ["Quantm", "Electric double diaphragm pumps that replace an air-operated pump without the compressed air"],
  ["SoloTech", "Peristaltic (hose) pumps for metering and transfer"],
  ["Parts and rebuild kits", "Diaphragms, balls, seats and air valve kits for installed Husky pumps"],
 ]),
 "finish-thompson": ("Finish Thompson pump series and parts", "Send the model number from the pump's tag, or the liquid and duty. We quote the pump or the parts.", [
  ["DB series", "Sealless magnetic drive centrifugal pumps in polypropylene or PVDF, for corrosive liquids"],
  ["UC series", "ETFE-lined magnetic drive pumps built to ANSI dimensions, so they replace a sealed ANSI pump on the same baseplate"],
  ["SP series", "Self-priming magnetic drive pumps, for lifting liquid from sumps and from tanks emptied over the top"],
  ["VKC series", "Vertical sealless magnetic drive pumps in polypropylene or PVDF"],
  ["AC series", "Compact centrifugal pumps in 316 stainless steel"],
  ["Drum and barrel pumps", "Portable pumps for emptying drums and totes of acids, caustics and solvents"],
  ["FTI Air", "Air-operated double diaphragm pumps"],
  ["Pump parts", "Impellers, bushings, shafts, O-rings and drive magnets for installed pumps"],
 ]),
 "trico": ("Trico products", "Send the part number, or the equipment and what you want to protect. We quote the product and its lead time.", [
  ["Opto-Matic oilers", "Constant level oilers that hold the oil in a bearing housing at the right level"],
  ["Watchdog desiccant breathers", "Breathers that dry and filter the air drawn into a bearing housing, gearbox or reservoir"],
  ["Sight glasses and oil level indicators", "A clear view of the oil's level and condition without opening the housing"],
  ["Spectrum oil containers", "Colour-coded containers that keep each lubricant clean and stop them being mixed up"],
  ["Grease and oil dispensers", "Automatic lubricators that feed a measured amount to a bearing"],
 ]),
 "nibco": ("NIBCO valve series", "Send the figure number and size. We quote the valve and its lead time.", [
  ["LD-2000", "Lug-style butterfly valve in ductile iron"],
  ["WD-2000", "Wafer-style butterfly valve in ductile iron"],
  ["T-585-70", "Bronze full-port ball valve with threaded ends"],
  ["F-617-O", "Iron gate valve with flanged ends"],
  ["F-718-B", "Iron globe valve with flanged ends"],
  ["F-918-B", "Iron swing check valve with flanged ends"],
  ["Other ball, gate, globe and check valves", "Send the figure number stamped on the valve or its tag"],
 ]),
 "john-crane": ("John Crane seal types", "Send the seal type and size, or the pump make and model. We identify the seal and quote it.", [
  ["Type 1 and Type 2", "Elastomer bellows component seals, widely fitted to general-duty pumps"],
  ["Type 21", "Compact elastomer bellows component seal for pumps with limited space"],
  ["Type 8-1", "O-ring pusher component seal for process duty"],
  ["5610 and 5620", "Cartridge seals, single (5610) and dual (5620), for ANSI and other process pumps"],
  ["4610", "Cartridge elastomer bellows seal"],
  ["Seal support systems", "Reservoirs and piping for dual seals. See [[problems/seal-pot/|what a seal pot does]]."],
 ]),
 "toshiba": ("Toshiba drives and motors by series", "Send the model number or the motor nameplate. We quote the drive or motor and its lead time.", [
  ["AS3", "Variable frequency drive for pumps, fans and general industrial duty"],
  ["S15", "Compact variable frequency drive for small motors"],
  ["G9", "Heavy-duty variable frequency drive"],
  ["EQP Global", "Low-voltage severe-duty induction motors"],
 ]),
}

# Brands where Southern Design has confirmed it is the manufacturer's authorized distributor or representative.
# Add a slug here once confirmed and the manufacturer page says "authorized distributor" in place of "represents".
# Confirmed by Southern Design's sales specialist, December 2026. Also named, with no page on the site yet: Q-Pumps, MRI, RMS.
AUTHORIZED = {"richter", "finish-thompson", "american-marsh", "aurora", "hisco", "john-crane", "ppc", "trico"}

# Extra sections and questions for manufacturer pages that sit on page 2 of Google
BRAND_EXTRA = {
 "nibco": dict(sections=[
  ("Which NIBCO valve for which job", [
   ["Butterfly valves: isolation and some throttling in larger lines. Compact and light for their size.", "Ball valves: fast quarter-turn shutoff in smaller lines.", "Gate valves: isolation, run fully open or fully closed. Not for throttling.", "Globe valves: throttling and flow regulation.", "Check valves: stop flow running backward when a pump stops."],
   "If a check valve slams when the pump stops, the cause is usually the system. See the guide to [[problems/water-hammer-pulsation/|water hammer and pulsation]].",
  ]),
  ("How to read a NIBCO figure number", [
   "The figure number is cast or stamped on the valve body or printed on its tag. The letter at the front gives the end connection: T is threaded, S is solder and F is flanged. The number that follows identifies the valve type and series. A T-585-70 and an S-585-70 are the same ball valve with different ends.",
   "Send the full figure number and the size. If the tag is missing, send the valve type, size, end connection and the liquid, and we will match it.",
  ]),
 ], faq=[
  ("Do you supply NIBCO valves to industrial plants?", "Yes. Southern Design supplies NIBCO butterfly, ball, gate, globe and check valves to plants and utilities in Arkansas, Maryland, DC, Delaware, Virginia and the Carolinas."),
  ("What do I need to send for a NIBCO valve quote?", "The figure number and size. For a new application, send the liquid, pressure, temperature, line size and how the valve will be operated."),
  ("Can you replace another make of valve with a NIBCO valve?", "Usually. Send the make, figure number, size and end connection of the installed valve, and we will quote the NIBCO equivalent."),
 ]),
 "trico": dict(sections=[
  ("What a constant level oiler does", [
   "A bearing housing needs its oil at one level. Too low and the bearing runs short of oil. Too high and the oil churns, heats up and leaks past the seals. A constant level oiler holds a reserve of oil in a reservoir beside the housing and feeds it in as the level drops, so the level stays where it was set.",
   "The level has to be set correctly when the oiler is fitted. A wrongly set oiler is a common cause of the bearing failures described in [[problems/pump-bearing-failure/|why pump bearings fail early]].",
  ]),
  ("Keeping water and dirt out of the oil", [
   "A bearing housing breathes. As it warms and cools, it draws in air, and with it moisture and dust. A desiccant breather dries and filters that air. Used with a [[manufacturers/inpro-seal/|bearing isolator]] on the shaft, it keeps the oil clean for much longer.",
   ["Fit a breather wherever a housing or reservoir has an open vent.", "Change it when the desiccant changes colour.", "Use a sight glass to check for water and darkened oil at a glance."],
  ]),
 ], faq=[
  ("Are you an authorized Trico distributor?", "Yes. Southern Design is an authorized Trico distributor in Arkansas, Maryland, DC, Delaware, Virginia and the Carolinas."),
  ("What is a constant level oiler?", "A reservoir fitted beside a bearing housing that tops up the oil automatically, so the oil stays at the level the bearing needs."),
  ("How often should a desiccant breather be changed?", "When the desiccant has changed colour through most of its depth. How long that takes depends on the humidity and how much the equipment breathes."),
 ]),
 "fairbanks": dict(sections=[
  ("Fairbanks, Fairbanks Morse and Fairbanks Nijhuis", [
   "These are the same pump line. The pumps were sold for many years as Fairbanks Morse pumps and are now made by Pentair as Fairbanks Nijhuis. A nameplate that reads Fairbanks Morse belongs to this line.",
  ]),
  ("Where Fairbanks pumps are used", [
   ["Vertical turbine pumps: wells, river and reservoir intakes, plant water supply and cooling water", "Horizontal split case pumps: municipal water distribution, plant water and other large clean-water flows", "Municipal water and wastewater stations, where a pump is expected to run for decades"],
   "See [[products/pumps/vertical-turbine-split-case-pumps/|vertical turbine and split case pumps]] for how each type works.",
  ]),
  ("What to send for a pump or parts quote", [
   ["For parts or a replacement: the nameplate data, including the model, size and serial number", "For a new pump: the flow and head, the liquid and its temperature", "For a vertical turbine pump: the depth to the water, the sump or well dimensions and the discharge arrangement", "The motor voltage and any specification the pump must meet"],
  ]),
 ], faq=[
  ("Is Fairbanks Morse the same as Fairbanks Nijhuis?", "Yes, for pumps. The Fairbanks Morse pump line is now made by Pentair under the Fairbanks Nijhuis name."),
  ("Can you help with an older Fairbanks Morse pump?", "Send the nameplate data and we will tell you what can be supplied for it, and whether repair or replacement makes more sense."),
  ("Where do you supply Fairbanks pumps?", "In Maryland, Washington DC and Delaware."),
 ]),
 "finish-thompson": dict(sections=[
  ("Where Finish Thompson pumps fit", [
   "Finish Thompson builds pumps for liquids that attack metal and that must not leak: acids, caustics, bleach, plating and etching chemicals, and waste treatment chemicals. A [[products/pumps/mag-drive-pumps/|magnetic drive pump]] has no shaft seal, so there is no seal to leak, flush or replace.",
   ["DB series: non-metallic pumps for small and medium flows, such as transfer, recirculation and tank unloading.", "UC series: ETFE-lined pumps built to ANSI dimensions for process duty. One can replace a sealed ANSI pump without changing the pipework or baseplate.", "FTI Air and drum pumps: for moving chemicals out of drums and totes, and for duties with solids or dry running that do not suit a centrifugal pump."],
   "Mag-drive pumps have limits. See [[problems/mag-drive-pump-failure/|why mag-drive pumps fail]] and the comparison of [[problems/mag-drive-vs-mechanical-seal-pump/|mag-drive and mechanically sealed pumps]].",
  ]),
  ("What to send for a pump or parts quote", [
   ["For parts: the model and serial number from the pump's tag", "For a new pump: the liquid and its concentration, temperature, flow and head or pressure", "Any solids, and whether the pump could run dry", "The motor voltage and whether the area is classified as hazardous"],
  ]),
 ], faq=[
  ("Do you supply Finish Thompson pumps and parts?", "Yes. Southern Design is an authorized Finish Thompson distributor and supplies pumps and replacement parts in Arkansas, Maryland, DC, Delaware, Virginia and the Carolinas."),
  ("Can a Finish Thompson mag-drive pump run dry?", "Dry running damages most mag-drive pumps, because the pumped liquid lubricates the bushings. Some models can be supplied with bushings that tolerate short dry runs. Tell us if it is a risk, and consider a [[manufacturers/load-controls/|power monitor]] that stops the pump when it loses liquid."),
  ("Will a Finish Thompson UC pump replace my sealed ANSI pump?", "In most cases, yes. The UC series is built to ANSI dimensions, so it fits the same baseplate and pipework. Send the existing pump's size and duty and we will confirm."),
 ]),
}
