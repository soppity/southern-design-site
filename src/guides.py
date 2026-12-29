# Problem guides. Blocks: str = paragraph, list = bullet list, ("ol", [...]) = numbered list.
# Links: [[path|text]]
GUIDES = [
dict(
 slug="mechanical-seal-keeps-failing",
 h1="Why does my mechanical seal keep failing?",
 title="Pump Seal Leaking? Why Mechanical Seals Keep Failing",
 meta="A pump seal that fails again and again is reacting to dry running, a failed flush, shaft movement or the wrong materials. How to read the seal and fix it.",
 query="pump seal leaking / mechanical seal failure",
 nav="Mechanical seal keeps failing",
 short="A mechanical seal that fails repeatedly is almost always reacting to something else in the pump or the system: dry running, a flush that is not reaching the faces, shaft movement from running away from the pump's best efficiency point, or materials that do not suit the fluid. Replacing the seal treats the symptom. Reading the failed seal faces tells you which cause to fix.",
 table=("What the failed seal is telling you", ["What you see", "Likely cause", "Check"], [
  ["Fine radial cracks on a hard face (heat checking)", "Faces ran dry, or the liquid flashed to vapor between them", "Flush flow and pressure, venting at start-up, suction conditions"],
  ["Chipped edges on the carbon face", "Vibration, or vapor forming and collapsing at the faces", "Cavitation, where the pump runs on its curve, the flush plan"],
  ["Wear track wider than the narrow face", "Shaft runout, misalignment or shaft deflection", "Alignment, bearing condition, distance from best efficiency point"],
  ["Deep grooves across the faces", "Abrasive solids between the faces", "Flush source cleanliness, face materials"],
  ["Swollen, soft or sticky O-rings", "Chemical attack on the elastomer", "Elastomer compatibility with the fluid and any cleaning chemicals"],
  ["Hard, cracked or flattened O-rings", "Too much heat", "Flush cooling, face heat, the elastomer's temperature limit"],
  ["Leaks from the first day", "Installation: wrong setting length, nicked O-ring, dirty faces", "Installation procedure, or move to a cartridge seal"],
 ]),
 sections=[
  ("Dry running and lost flush", [
   "Seal faces ride on a film of liquid a few microns thick. Lose that film for even a short time and the faces overheat. It happens when a pump is started before it is primed and vented, when the flush line or its orifice is blocked, or when the suction tank runs empty.",
   ["Vent the seal chamber before every start.", "Confirm flush flow at the seal, not only at the source.", "Fit a [[manufacturers/load-controls/|power monitor]] that trips the motor on low load, the signature of a dry pump.", "On water-flushed seals, use [[manufacturers/safematic/|seal water control]] so flow is set and visible."],
  ]),
  ("Running away from best efficiency point", [
   "A centrifugal pump run well to the left or right of its best efficiency point puts an uneven load on the impeller. The shaft bends slightly on every revolution, the seal faces open and close, and they wear or chip. If the pump also eats bearings, this is the first place to look. See [[problems/pump-running-off-curve/|how to tell if a pump is running off its curve]].",
  ]),
  ("Wrong materials for the fluid", [
   "Face pairs and elastomers have to suit the liquid, its temperature and any solids. A carbon face that works in clean water will not last in a slurry, and an elastomer that suits one chemical can swell or dissolve in another. Process changes, new cleaning chemicals and higher temperatures all catch out seals that were correctly chosen years ago.",
  ]),
  ("A flush plan that no longer fits", [
   "The flush plan controls the environment at the faces. Recirculating process liquid from the discharge works for clean, cool fluids. Liquids that are hot, dirty or close to their boiling point usually need a clean external flush or a dual seal with a barrier fluid from a [[problems/seal-pot/|seal pot]]. If the service has changed since the pump was installed, review the plan.",
  ]),
  ("Installation and mechanical condition", [
   "A seal cannot run true on a shaft that does not. Check shaft runout, end play and bearing condition before fitting a new seal; a commonly quoted limit for runout at the seal is about 0.002 in (0.05 mm). Component seals are set by hand and are easy to set wrong. Cartridge seals arrive preset and remove that risk. See [[problems/types-of-mechanical-seals/|types of mechanical seal]] for the choice.",
  ]),
  ("How to stop the repeat", [
   ("ol", ["Keep the failed seal. Do not clean it.", "Photograph both faces and the O-rings.", "Record run hours since the last change, and the flow, pressures and temperature the pump was running at.", "Have the seal examined and the cause written down, not just the part replaced.", "Track failures per pump so the next one is compared with the last."]),
   "Southern Design does this as [[services/mechanical-seal-repair/|seal repair with root cause failure analysis]], and tracks the history for contract customers in the [[services/reliability-management/|Reliability Management System]].",
  ]),
 ],
 faq=[
  ("How long should a mechanical seal last?", "There is no single figure. In a clean, cool, steady service a seal commonly runs for several years. If the same pump needs a seal more than once a year, the cause is in the pump or the system, not the seal."),
  ("Is some leakage from a mechanical seal normal?", "A working seal passes a very small amount of vapor that you normally cannot see. A visible, steady drip means the faces are damaged or not closing."),
  ("Will a cartridge seal fix repeat failures?", "It removes installation and setting errors. It will not fix dry running, a failed flush or a pump operating off its curve."),
  ("Can a failed mechanical seal be repaired?", "Often, yes. Faces can be relapped or replaced and elastomers renewed, and an exchange program keeps a ready seal on the shelf while the failed one is rebuilt."),
 ],
 services=["mechanical-seal-repair", "pump-repair", "reliability-management"],
 brands=["john-crane", "ppc", "us-seal", "safematic", "load-controls"],
),
dict(
 slug="pump-cavitation",
 h1="Pump cavitation: signs, causes and how to stop it",
 title="Pump Cavitation: Signs, Causes and How to Stop It",
 meta="Cavitation sounds like gravel in the pump and destroys impellers, seals and bearings. The signs, the causes on the suction side, and the fixes that work.",
 query="pump cavitation causes and fixes",
 nav="Pump cavitation",
 short="Cavitation happens when pressure at the pump inlet falls below the liquid's vapor pressure. Vapor bubbles form, then collapse violently inside the impeller. It sounds like gravel passing through the pump, it erodes the impeller, and the vibration shortens seal and bearing life. The fix is on the suction side: raise the net positive suction head available (NPSHa) or reduce what the pump requires (NPSHr).",
 table=("Signs and what they point to", ["What you notice", "Likely cause", "Check"], [
  ["Crackling or gravel noise that gets worse as flow rises", "Suction cavitation", "NPSHa against NPSHr at that flow"],
  ["Noise at low flow that eases as the discharge valve opens", "Recirculation inside the impeller", "How far left of best efficiency point the pump runs"],
  ["Pitting on the impeller vanes near the inlet", "Cavitation over a long period", "Suction conditions since the last overhaul"],
  ["Discharge pressure and flow that will not hold steady", "Vapor or entrained air", "Tank level, vortexing, air leaks in the suction line"],
  ["Seals and bearings failing early on the same pump", "Vibration from any of the above", "All of the above before replacing parts"],
 ]),
 sections=[
  ("What causes it", [
   ["Suction tank level too low, or the pump lifting from too far below.", "A clogged suction strainer or a partly closed suction valve.", "Suction pipe that is too long, too small or has too many fittings.", "Liquid that is hotter than the design assumed. Vapor pressure rises with temperature.", "Running too far right on the curve. NPSHr climbs as flow rises.", "A speed increase without rechecking suction conditions."],
  ]),
  ("NPSH in one paragraph", [
   "NPSHa is the pressure pushing liquid into the pump, expressed as head: the absolute pressure on the liquid surface, plus the height of the liquid above the pump centerline (minus if the pump lifts), minus friction losses in the suction line, minus the liquid's vapor pressure. It has to exceed the NPSHr on the pump curve with margin. The NPSHr printed on most curves is the point where the pump has already lost 3% of its head, so a pump running exactly at NPSHr is already cavitating. See [[problems/npsh-calculation/|how to calculate NPSH available]], with a worked example.",
  ]),
  ("How to fix it", [
   ["Raise the liquid level or lower the pump.", "Clean the suction strainer and open suction valves fully.", "Never throttle the suction valve to control flow. Control on the discharge.", "Shorten or enlarge the suction pipe, and give the pump a straight run into the inlet.", "Cool the liquid if the process allows.", "Move the operating point left by throttling the discharge or slowing the pump with a variable frequency drive.", "If the system cannot change, select a pump with a lower NPSHr."],
   "When the right fix is not obvious, [[services/hydraulic-system-analysis/|a hydraulic simulation of the system]] shows which change buys the most margin before anything is cut or bought.",
  ]),
  ("Cavitation or air?", [
   "Entrained air makes a similar noise and the same unstable gauge readings. Air gets in through a vortex in a shallow tank, through packing or flange joints on a suction line under vacuum, or from a return line that discharges above the liquid surface. Air problems do not usually pit the impeller, and they often change when the tank level changes.",
  ]),
 ],
 faq=[
  ("How quickly does cavitation damage a pump?", "Severe cavitation can pit an impeller within weeks. Mild cavitation may run for years while steadily shortening seal and bearing life. Either way the damage accumulates."),
  ("Does a variable frequency drive fix cavitation?", "Slowing the pump reduces both flow and NPSHr, which often stops it. Speeding the pump up makes cavitation worse."),
  ("How much NPSH margin do I need?", "There is no universal number. It depends on the pump type and how critical the service is. Common rules of thumb are a few feet above NPSHr, or a ratio of NPSHa to NPSHr comfortably above 1.1, with more margin for high-energy pumps. The Hydraulic Institute publishes guidance."),
 ],
 services=["hydraulic-system-analysis", "field-service", "pump-repair"],
 brands=["flexicraft", "load-controls", "sdm-mri"],
),
dict(
 slug="npsh-calculation",
 h1="NPSH explained: how to calculate NPSH available",
 title="NPSH Calculation: How to Work Out NPSH Available",
 meta="NPSHa is atmospheric head plus static head, minus friction and vapor pressure. The formula, a worked example, what NPSHr means and how much margin to leave.",
 query="npsh / npsh calculation",
 nav="NPSH calculation",
 short="Net positive suction head available (NPSHa) is how much pressure, above the liquid's vapor pressure, pushes liquid into the pump, expressed in feet of head. Work it out as the absolute pressure on the liquid surface, plus the height of the liquid above the pump centerline, minus friction in the suction line, minus the vapor pressure, all converted to head. It must exceed the NPSH the pump requires (NPSHr) with margin, or the pump cavitates.",
 table=("Worked example: water from an open tank", ["Term", "At 68\u00b0F", "At 180\u00b0F"], [
  ["Atmospheric pressure, as head (14.7 psia x 2.31 / specific gravity)", "+34.0 ft", "+35.0 ft"],
  ["Liquid surface above pump centerline", "+10.0 ft", "+10.0 ft"],
  ["Friction loss in the suction line", "\u22123.0 ft", "\u22123.0 ft"],
  ["Vapor pressure, as head (0.34 psia cold, 7.5 psia hot)", "\u22120.8 ft", "\u221217.9 ft"],
  ["<b>NPSH available</b>", "<b>40.2 ft</b>", "<b>24.1 ft</b>"],
 ]),
 sections=[
  ("The formula", [
   "NPSHa = Ha + Hs \u2212 Hf \u2212 Hvp",
   ["<b>Ha</b>: absolute pressure on the liquid surface, as head. For an open tank that is atmospheric pressure. For a closed vessel, use the vessel's absolute pressure.", "<b>Hs</b>: height of the liquid surface above the pump centerline. It is negative when the pump lifts from below.", "<b>Hf</b>: friction losses in the suction pipe, fittings, valves and strainer at the flow you are checking.", "<b>Hvp</b>: the liquid's vapor pressure at the pumping temperature, as head."],
   "Convert pressure to head with: feet = psi x 2.31 / specific gravity. Use absolute pressures throughout.",
  ]),
  ("What the worked example shows", [
   "The same tank, pipe and pump lose about 16 feet of NPSHa when the water is hot, because vapor pressure climbs steeply with temperature. Hot condensate, boiler feed and liquids near their boiling point are where NPSH problems show up first. Altitude matters too: atmospheric head falls by roughly a foot for every 1,000 feet of elevation.",
  ]),
  ("What NPSHr means", [
   "NPSHr (NPSH required) is printed on the pump curve and rises as flow rises. It is measured as the point where the pump has already lost 3% of its head to cavitation, so it is not a safe operating limit. A pump running with NPSHa equal to NPSHr is already cavitating.",
  ]),
  ("How much margin to leave", [
   "There is no single figure. The Hydraulic Institute's guidance (ANSI/HI 9.6.1) recommends a margin ratio of NPSHa to NPSHr that depends on the application, from about 1.1 for many general duties up to 2 or more for high suction energy pumps and critical services. Check the margin at the highest flow the pump will see, not only at the design point.",
  ]),
  ("If the margin is too small", [
   ["Raise the liquid level or lower the pump.", "Shorten or enlarge the suction line and remove unnecessary fittings.", "Keep suction strainers clean and suction valves fully open.", "Cool the liquid, or pressurize the vessel, if the process allows.", "Reduce the flow, or slow the pump with a variable frequency drive. NPSHr falls as flow falls.", "Choose a pump with a lower NPSHr, such as a larger, slower pump or one with an inducer."],
   "See [[problems/pump-cavitation/|pump cavitation]] for the symptoms, and [[services/hydraulic-system-analysis/|hydraulic system analysis]] when you want the options compared before anything is changed.",
  ]),
 ],
 faq=[
  ("What is the difference between NPSHa and NPSHr?", "NPSHa is what the system supplies to the pump. NPSHr is what the pump needs at a given flow, from the manufacturer's curve. NPSHa must be the larger, with margin."),
  ("Can NPSH available be negative?", "Not in practice. If the calculation gives zero or less, the liquid would boil in the suction line before it reached the pump."),
  ("Does NPSH apply to positive displacement pumps?", "Yes, though it is often stated as net positive inlet pressure (NPIP). Reciprocating pumps also need an allowance for acceleration head, because the liquid in the suction line speeds up and slows down on every stroke."),
  ("Why does NPSHa change with flow?", "Friction in the suction line rises with flow, so NPSHa falls as flow rises while NPSHr climbs. The two lines meet at the flow where cavitation begins."),
 ],
 services=["hydraulic-system-analysis", "field-service", "pump-repair"],
 brands=["flexicraft", "toshiba", "load-controls"],
),
dict(
 slug="pump-running-off-curve",
 h1="Is your pump running off its curve? How to tell and what to do",
 title="Pump BEP: How to Tell If a Pump Is Running Off Its Curve",
 meta="What best efficiency point (BEP) means, the signs of a pump running left or right of it, how to find the operating point in four steps, and how to bring it back.",
 query="pump curve / best efficiency point",
 nav="Pump running off its curve",
 short="A centrifugal pump is designed to run near its best efficiency point (BEP). Run it well to the left or right of that point and the hydraulic forces on the impeller rise sharply, bending the shaft and overloading the seal and bearings. If the same pump keeps needing seals or bearings, find out where it actually operates before replacing parts again.",
 table=("Left or right of best efficiency point", ["Where it runs", "What you notice", "Usual reasons"], [
  ["Left of BEP (too little flow)", "High discharge pressure, low motor amps, heat, vibration, noise that eases when the discharge valve opens", "Oversized pump, throttled discharge valve, demand lower than design"],
  ["Right of BEP (too much flow)", "Low discharge pressure, high amps or motor trips, cavitation noise", "System resistance lower than design, bypass left open, a parallel pump switched off"],
 ]),
 sections=[
  ("How to find the operating point", [
   ("ol", ["Read suction and discharge pressure at the pump.", "Convert the difference to head: feet of head = psi x 2.31 / specific gravity.", "Read flow if there is a meter, and motor amps.", "Plot the point on the manufacturer's curve for the impeller diameter and speed actually installed."]),
   "If the point sits well away from BEP, or does not sit on the curve at all, you have found something worth fixing. A point below the curve means internal wear or a wrong impeller.",
  ]),
  ("How to read a pump curve", [
   "A manufacturer's curve plots flow along the bottom against several lines: the head the pump makes at each flow (one line per impeller diameter), efficiency, the power drawn, and NPSHr. Best efficiency point is the flow where the efficiency line peaks, often marked on the head line. Read the line for the impeller diameter and speed actually fitted, not the largest one on the sheet.",
  ]),
  ("How far off is too far", [
   "The Hydraulic Institute describes a preferred operating region, commonly quoted as roughly 70% to 120% of BEP flow for most centrifugal pumps. Inside it, life is governed by normal wear. Outside it, shaft deflection, recirculation and cavitation shorten the life of seals and bearings.",
  ]),
  ("Why it happens", [
   "Safety factors get stacked at the design stage, so the pump arrives oversized. Processes change and nobody revisits the pump. Or a control valve is left to absorb the difference, burning energy and pushing the pump left.",
  ]),
  ("Ways to fix it", [
   ["Trim the impeller to suit the real duty.", "Fit a variable frequency drive and slow the pump down.", "Replace the pump or the impeller with one sized for the actual flow and head.", "Add a minimum-flow bypass for pumps that must run at low demand.", "Remove the restriction in the system if the pump is being held back."],
   "Southern Design models the system with [[services/hydraulic-system-analysis/|computer hydraulic simulation]] to choose between these before money is spent, and supplies [[manufacturers/toshiba/|Toshiba drives]] where slowing the pump is the answer.",
  ]),
  ("Protect the pump in the meantime", [
   "A [[manufacturers/load-controls/|power monitor]] reads motor load and trips the pump when it drifts too far in either direction. It is inexpensive protection while the permanent fix is planned.",
  ]),
 ],
 faq=[
  ("What is best efficiency point?", "It is the flow at which the pump converts the most shaft power into hydraulic power. It is also where the forces on the impeller are most balanced, which is why reliability is best there."),
  ("Can I leave the discharge valve throttled permanently?", "It works hydraulically, but it wastes energy at the valve, and if it pushes the pump too far left it trades one problem for another. Treat it as a temporary measure."),
  ("How do I convert pressure to head?", "Feet of head equals pressure in psi multiplied by 2.31 and divided by the liquid's specific gravity. For water, 10 psi is about 23 feet."),
 ],
 services=["hydraulic-system-analysis", "reliability-management", "field-service"],
 brands=["load-controls", "toshiba", "sdm-mri"],
),
dict(
 slug="pump-bearing-failure",
 h1="Why pump bearings fail early, and how to make them last",
 title="Pump Bearing Failure: Causes, Signs and How to Stop It",
 meta="The causes of pump bearing failure: water or dirt in the oil, wrong lubricant, misalignment and running off the curve. What the bearing and the oil tell you.",
 query="pump bearing failure causes",
 nav="Pump bearings failing early",
 short="Pump bearings rarely wear out from age. They fail early because the lubricant is contaminated, the wrong type or the wrong amount, or because the bearing is carrying loads it was not selected for: misalignment, imbalance, or hydraulic forces from running off the pump curve. Keep the oil clean, dry and at the right level, correct the loads, and most early bearing failures stop.",
 table=("What the bearing and the oil are telling you", ["What you see", "Likely cause", "Check"], [
  ["Milky or cloudy oil", "Water in the housing", "Housing seals or isolators, breather, wash-down practice"],
  ["Dark oil with a burnt smell", "Overheating: overfilled, wrong viscosity or overload", "Oil level, oil grade, bearing load"],
  ["Flaking on one side of the raceway", "Misalignment or excess thrust", "Shaft alignment, where the pump runs on its curve"],
  ["Evenly spaced lines across the raceway (fluting)", "Electrical current passing through the bearing, often with a variable frequency drive", "Shaft grounding, insulated bearings"],
  ["Rust-colored marks on the bore or outside diameter", "A loose fit on the shaft or in the housing", "Shaft and housing dimensions"],
  ["Dents at ball or roller spacing", "Damage during installation", "How bearings are fitted and handled"],
 ]),
 sections=[
  ("Contamination", [
   "Water and dirt are the usual killers. Lip seals wear a groove in the shaft and then let in wash-down water and dust. Housings breathe moist air every time they cool.",
   ["Replace lip seals with [[manufacturers/isomag/|bearing isolators]].", "Fit desiccant breathers.", "Store and transfer oil in sealed, labeled containers."],
  ]),
  ("Oil level and quantity", [
   "Too little oil starves the bearing. Too much churns and overheats it. On most oil-bath pump housings the correct level is around the center of the lowest ball. Constant level oilers hold that level only if they are set correctly, and a sight glass lets anyone confirm it at a glance. With grease, over-packing causes as many failures as neglect. [[manufacturers/trico/|Trico]] supplies the oilers, sight glasses and breathers.",
  ]),
  ("The wrong lubricant", [
   "Viscosity has to suit the bearing's speed and running temperature. Topping up with a different oil, or mixing incompatible greases, can leave a bearing worse off than it was.",
  ]),
  ("Loads the bearing was not selected for", [
   ["Misalignment between pump and motor, including pipe strain and soft foot.", "Radial load from [[problems/pump-running-off-curve/|running away from best efficiency point]].", "Imbalance after an impeller trim or repair.", "Vibration from [[problems/pump-cavitation/|cavitation]]."],
  ]),
  ("Turn it into a program", [
   "One-off fixes fade. A lubrication program holds the gains: the right lubricant at every point, clean storage, set routes and people trained to carry them out. Southern Design runs [[services/lubrication-training-audits/|plant lubrication audits and ICML certification training]] and supplies [[manufacturers/lube-it/|Lube-It]] software to manage the routes.",
  ]),
 ],
 faq=[
  ("How often should pump bearing oil be changed?", "Follow the pump manufacturer's interval as a starting point, then adjust for temperature and contamination. Oil analysis is a better guide than the calendar."),
  ("How hot is too hot for a pump bearing housing?", "Many housings run warm to the touch as a matter of course. A steady reading matters less than a change: a housing that suddenly runs hotter than it used to needs attention. Check the manufacturer's limit for the pump."),
  ("Do bearing isolators replace lip seals?", "Yes. They fit in the same housing bore, do not wear the shaft, and keep out water and dust far more effectively."),
 ],
 services=["lubrication-training-audits", "pump-repair", "reliability-management"],
 brands=["isomag", "trico", "lube-it", "amrri", "basetek"],
),
dict(
 slug="calculate-pump-mtbf",
 h1="How to calculate pump MTBF and find your bad actors",
 title="MTBF Calculation: How to Calculate Pump MTBF",
 meta="Pump MTBF is pumps in service times months, divided by failures. A worked example, what counts as a failure, and how to find the few pumps eating the budget.",
 query="mtbf calculation / how to calculate mtbf",
 nav="Calculating pump MTBF",
 short="Pump MTBF (mean time between failures) is the number of pumps in service multiplied by the time period, divided by the number of failures in that period. A plant with 400 pumps and 160 failures in 12 months has an MTBF of 30 months. The plant-wide number shows the trend. The per-pump numbers show which few machines, the bad actors, are consuming most of the repair budget.",
 table=("Worked example", ["Input", "Value"], [
  ["Pumps in service", "400"],
  ["Period", "12 months"],
  ["Failures in the period", "160"],
  ["MTBF = (400 x 12) / 160", "30 months"],
 ]),
 sections=[
  ("Decide what counts as a failure", [
   "The number only means something if a failure is defined the same way every time. A workable definition: any unplanned event that needs the pump opened or removed, including a seal change. Planned preventive work does not count. Write the definition down and keep to it.",
  ]),
  ("Calculate it per pump as well as for the plant", [
   "The plant-wide figure hides the detail. One pump that has failed five times in 18 months and one that has run for six years both disappear into the same average. Per-pump history is where the decisions are.",
  ]),
  ("Find the bad actors", [
   ("ol", ["List every pump with its failures over the last two to three years.", "Add the cost of each failure: repair parts, labor and downtime.", "Rank by total cost, then by number of failures.", "The same few tags will sit at the top of both lists. Those are the bad actors."]),
   "In most plants a small share of the pumps accounts for a large share of the failures and the spend. That is good news: fixing a handful of machines moves the plant-wide number.",
  ]),
  ("What to do with the list", [
   "Each bad actor gets a root cause analysis, not another repair. The causes repeat: [[problems/pump-running-off-curve/|running off the curve]], [[problems/mechanical-seal-keeps-failing/|seal environment]], [[problems/pump-bearing-failure/|lubrication]], [[problems/pump-cavitation/|suction conditions]]. Fix the cause, then watch the pump's own MTBF to confirm it worked.",
  ]),
  ("The data you need", [
   ["A complete, accurate equipment list.", "Every repair with its date, what was found and what was replaced.", "Parts and labor cost per repair.", "An estimate of downtime cost per pump."],
   "Most plants have this spread across work orders, purchase orders and people's memories. Southern Design's [[services/reliability-management/|Reliability Management System]] builds the database, reports MTBF and cost per machine, and tracks each root cause from failure to fix.",
  ]),
 ],
 faq=[
  ("What is a good MTBF for pumps?", "It varies widely with the industry, the type of pump and how failure is defined, so comparisons between plants are unreliable. The useful comparison is your own number against last year's."),
  ("How much history do I need?", "At least 12 months to get a number, and two to three years to identify bad actors with confidence."),
  ("What is the difference between MTBF and MTTR?", "MTBF measures how often equipment fails. MTTR, mean time to repair, measures how long it takes to get it running again. Reliability work raises the first; maintenance planning lowers the second."),
 ],
 services=["reliability-management", "pump-repair"],
 brands=["sdm-mri"],
),
dict(
 slug="water-hammer-pulsation",
 h1="Water hammer and pulsation in pump systems: causes and fixes",
 title="Water Hammer in Pipes and Pumps: Causes and Fixes",
 meta="Banging pipes, swinging gauges and broken supports come from water hammer or pump pulsation. What causes each and how dampeners, valves and drives fix them.",
 query="water hammer / water hammer in pipes",
 nav="Water hammer and pulsation",
 short="Water hammer is a pressure surge caused by liquid being stopped or started suddenly, usually by a fast-closing valve or a pump tripping. Pulsation is the rhythmic pressure swing that diaphragm, piston and other positive displacement pumps produce on every stroke. Both shake piping, break supports and damage gauges and seals. Both are fixed by slowing the change in velocity or absorbing it with a surge suppressor or pulsation dampener.",
 table=("Which one do you have?", ["What you notice", "Likely cause", "Check"], [
  ["A bang when a valve closes", "Water hammer from fast closure", "Valve type and closing time"],
  ["A bang when the pump stops", "Check valve slam, or the liquid column separating and rejoining", "Check valve type, how the pump is stopped"],
  ["A rhythmic thump in time with a diaphragm or piston pump", "Pulsation", "Whether a dampener is fitted, and its charge pressure"],
  ["Gauge needles swinging, pipe moving at start-up", "Pulsation, or air pockets and a fast start", "Dampener, venting, how the pump is started"],
 ]),
 sections=[
  ("Why it hits so hard", [
   "Moving liquid has momentum. Stop it instantly in a steel pipe and the pressure rises by very roughly 50 psi for every 1 ft/s of velocity that was stopped. A line flowing at 8 ft/s can see a surge several times its working pressure.",
  ]),
  ("Fixing water hammer", [
   ["Slow the valve. Longer closing times and controlled actuator speed remove most surges. [[manufacturers/pmv/|Positioners]] give that control on automated valves.", "Use non-slam check valves on pump discharges.", "Ramp pumps down with a [[manufacturers/toshiba/|variable frequency drive]] instead of tripping them.", "Use [[manufacturers/cla-val/|pump control and surge anticipating valves]] on long pipelines.", "Fit a [[manufacturers/blacoh/|surge suppressor]] close to the valve or pump that causes the surge."],
  ]),
  ("Fixing pulsation", [
   ["Fit a [[manufacturers/blacoh/|pulsation dampener]] on the discharge, as close to the pump as practical.", "Set the dampener charge to the manufacturer's recommendation for your system pressure. A dampener with the wrong charge does very little.", "On the suction side, an inlet stabilizer keeps the pump fed and stops the suction line shaking.", "Use [[manufacturers/flexicraft/|flexible connectors]] to keep vibration out of rigid pipework."],
  ]),
  ("When to model it", [
   "On long lines, high velocities or systems with several pumps and valves, surge behavior is hard to judge by eye. [[services/hydraulic-system-analysis/|Hydraulic simulation]] shows where the pressure peaks will be and what size of suppressor or change in valve timing removes them.",
  ]),
 ],
 faq=[
  ("Is water hammer dangerous?", "It can be. Repeated surges loosen supports and fatigue joints, and a severe surge can exceed the pressure rating of pipe, valves and instruments."),
  ("Where should a pulsation dampener be installed?", "On the pump discharge, as close to the pump as practical, with as few bends as possible between the two."),
  ("Do I need a dampener on the suction side too?", "If the suction line is long or the pump is starving on each stroke, an inlet stabilizer helps the pump fill and protects the suction piping."),
 ],
 services=["hydraulic-system-analysis", "field-service"],
 brands=["blacoh", "cla-val", "flexicraft", "graco", "pmv"],
),
dict(
 slug="mag-drive-pump-failure",
 h1="Why mag-drive pumps fail: dry running, decoupling and solids",
 title="Mag-Drive Pump Failure: Causes and How to Prevent It",
 meta="Why magnetic drive pumps fail: dry running, low flow, decoupling and solids. A table of what you find inside the pump and what caused it, and how to prevent each.",
 query="why do mag drive pumps fail",
 nav="Mag-drive pump failures",
 short="Magnetic drive pumps have no shaft seal to leak, but they rely on the pumped liquid to cool and lubricate their internal bushings. Most mag-drive failures come from running dry, running at too little flow, decoupling the magnets under excess torque, or passing solids through close internal clearances. Most are preventable with a power monitor and correct sizing for the liquid's specific gravity and viscosity.",
 table=("What you find and what it means", ["What you find", "Likely cause", "Check"], [
  ["Pump turning, no flow, motor load low", "Magnets decoupled, or the pump is dry", "Suction supply, start-up conditions, liquid specific gravity and viscosity"],
  ["Melted or distorted plastic parts, cracked bushings", "Ran dry", "Tank level control, operator procedure, dry-run protection"],
  ["Scored shaft and bushings", "Solids in the liquid", "Suction strainer, what is actually in the liquid"],
  ["Rub marks inside the containment shell", "Worn bushings let the rotor touch the shell", "Bushing wear at the last overhaul, run hours"],
  ["Heat damage after running at low flow", "Liquid in the drive section overheated or flashed", "Minimum flow, discharge valve position"],
 ]),
 sections=[
  ("Dry running", [
   "The bushings and thrust surfaces need liquid from the first second of operation. An empty suction tank, a closed suction valve or a lost prime can ruin them quickly. This is the most common mag-drive failure and the easiest to prevent.",
  ]),
  ("Decoupling", [
   "The magnets can only transmit so much torque. Ask for more and the inner magnet stops following the outer one: the motor spins, the impeller does not. It happens when the liquid is heavier or more viscous than the pump was sized for, on cold starts with thick liquid, or when solids jam the impeller. Stop the pump and restart it; running decoupled generates heat and can weaken the magnets.",
  ]),
  ("Too little flow", [
   "A small flow of liquid circulates behind the impeller to cool the drive. At very low flow that liquid heats up and can flash to vapor, which then behaves like dry running. Observe the manufacturer's minimum flow.",
  ]),
  ("Solids", [
   "Internal clearances are small. Abrasive particles wear the bushings and shaft, and ferrous particles collect on the magnets. Strain the suction, or choose a design made to pass solids.",
  ]),
  ("Protecting the pump", [
   ["Fit a [[manufacturers/load-controls/|power monitor]]. It reads motor power, which drops sharply when the pump runs dry or decouples, and trips the motor.", "Size the magnets for the real specific gravity and viscosity, including cold starts.", "Match the lining to the chemical: [[manufacturers/finish-thompson/|ETFE-lined]] and [[manufacturers/richter/|PFA-lined]] pumps cover most corrosive service, and [[manufacturers/liquiflo/|gear pumps]] cover metering duties."],
   "When one does fail, Southern Design carries out [[services/pump-repair/|mag-drive pump repair]] with a written cause.",
  ]),
 ],
 faq=[
  ("Can a mag-drive pump run dry at all?", "Some designs tolerate a brief dry start better than others, depending on bushing material. None should be run dry as a matter of practice. Protect the pump rather than rely on tolerance."),
  ("How do I know the magnets have decoupled?", "The motor runs but flow and pressure drop to nothing, and motor load falls well below normal. Stop the pump, find the reason, and restart."),
  ("When should I choose a mag-drive pump over a sealed pump?", "When a leak is unacceptable: toxic, corrosive, expensive or regulated liquids. For dirty or solids-laden liquids a sealed pump with the right seal is often the better choice."),
 ],
 services=["pump-repair", "hydraulic-system-analysis"],
 brands=["finish-thompson", "richter", "liquiflo", "load-controls"],
),
dict(
 slug="repair-or-replace-pump",
 h1="Should you repair or replace an industrial pump?",
 title="Repair or Replace an Industrial Pump? How to Decide",
 meta="Repair a pump that suits its duty and has a fixable cause. Replace one that is wrong for the job or costs too much to keep. Five questions that decide it.",
 query="repair or replace industrial pump",
 nav="Repair or replace a pump",
 short="Repair when the pump suits its duty, parts are available and the failure has a cause you can fix. Replace when the pump is wrong for the job, when the repair cost approaches the price of a new unit, or when waiting for parts will keep you down longer than a replacement would. The pump's repair history decides it more than the single failure in front of you.",
 table=("Five questions that decide it", ["Question", "Points to repair", "Points to replace"], [
  ["Is it the right pump for the duty?", "It runs near its best efficiency point and the materials suit the liquid", "It runs off its curve or the materials are being attacked"],
  ["What does its history say?", "Long runs between failures", "A bad actor with several failures in two to three years"],
  ["What will the repair cost?", "Well under half the price of a new pump", "Approaching or above half. Price both"],
  ["How long are parts?", "On the shelf or days away", "Long lead time or obsolete"],
  ["Can the repair include an upgrade?", "Yes: seal, bearing protection, baseplate, materials", "No upgrade would change the outcome"],
 ]),
 sections=[
  ("Start with the duty, not the damage", [
   "A pump that is wrong for its service will fail again however well it is rebuilt. Check [[problems/pump-running-off-curve/|where it runs on its curve]] and whether the wetted materials suit the liquid before deciding anything.",
  ]),
  ("Look at the history", [
   "One failure after years of service is a repair. The fifth failure in 18 months is a pattern, and the money spent so far belongs in the comparison. If you do not have the history to hand, that is the first thing to fix; see [[problems/calculate-pump-mtbf/|how to calculate MTBF and find bad actors]].",
  ]),
  ("Cost and lead time", [
   "A common rule of thumb is to price a replacement once a repair passes about half the cost of a new pump. Add the cost of downtime while parts arrive. For common ANSI process pumps, [[manufacturers/hisco/|Hisco]] supplies complete pumps and parts to fit Goulds, Flowserve and Summit models, which often shortens the wait.",
  ]),
  ("Upgrade while it is apart", [
   ["Change a component seal for a cartridge seal.", "Replace lip seals with bearing isolators.", "Move to a [[manufacturers/basetek/|corrosion-resistant baseplate]] if the old one has gone.", "Correct the impeller diameter if the pump has been running off its curve."],
  ]),
  ("What a good repair includes", [
   "A written inspection with measurements and photographs, the cause of failure, fits and clearances restored, the rotor balanced, and a record that goes into the pump's history. Southern Design's [[services/pump-repair/|pump repair]] is done this way.",
  ]),
 ],
 faq=[
  ("Is it worth repairing a pump that keeps failing?", "Only if the repair also removes the cause. Otherwise you are paying for the same failure again."),
  ("Can a pump be upgraded during a repair?", "Yes. Seals, bearing protection, materials and impeller diameter can all be changed while the pump is apart, usually for far less than a new unit."),
  ("Are aftermarket pump parts reliable?", "Parts made to the original dimensions and materials by an established manufacturer perform as the originals do. Ask what the part is made of and who made it."),
 ],
 services=["pump-repair", "mechanical-seal-repair", "reliability-management"],
 brands=["hisco", "basetek", "nomad"],
),
dict(
 slug="pump-reliability-program",
 h1="How to set up a pump reliability program",
 title="How to Set Up a Pump Reliability Program: 7 Steps",
 meta="A pump reliability program is a list of what you have, a record of every failure and its cost, and root cause work on the worst pumps. Seven steps to start.",
 query="pump reliability program",
 nav="Setting up a reliability program",
 short="A pump reliability program is a routine for finding out which pumps fail most, why, and what stops it. It needs three things: an accurate list of the pumps you have, a record of every failure with its cause and cost, and one person responsible for working through the worst machines. In most plants a small share of the pumps accounts for a large share of the repair spend, so the first job is to find them.",
 table=("What to record for every failure", ["Record", "Why it matters", "Where it usually comes from"], [
  ["Pump tag and service", "Ties the failure to one machine, not to a model", "Equipment list"],
  ["Date, and run time since the last repair", "Gives the time between failures", "Work order, hour meter"],
  ["What failed: seal, bearing, coupling, impeller, motor", "Shows the pattern on that pump", "Repair report"],
  ["Why it failed: the cause, not the part", "The only thing that prevents the next one", "Root cause analysis"],
  ["Parts and labor cost", "Ranks pumps by money, not by how often they are mentioned", "Purchase orders, time sheets"],
  ["Downtime, and what it cost", "Often larger than the repair itself", "Operations"],
 ]),
 sections=[
  ("1. List what you have", [
   "Walk the plant and record what is actually installed: tag, service, make, model, size, seal, motor. Records drift as pumps are swapped and rebuilt, so do not rely on the old list. Then rate each pump by what happens when it stops: a safety or environmental risk, lost production, or nothing because the spare takes over. That rating decides where the effort goes.",
  ]),
  ("2. Record every failure and what it cost", [
   "Agree what counts as a failure and keep to it. A common definition is any event that takes the pump out of service for repair. Record each one against the pump's tag, using the table above. Cost matters as much as count: a pump that fails twice a year at high cost deserves attention before one that fails four times for the price of a seal.",
  ]),
  ("3. Measure and rank", [
   "Calculate mean time between failures for the plant and for each pump; the guide to [[problems/calculate-pump-mtbf/|calculating pump MTBF]] has the formula and a worked example. Then sort the list by number of failures and by cost. The pumps at the top are the bad actors, and the list is usually short.",
  ]),
  ("4. Find the cause of each repeat failure", [
   "A bad actor gets a root cause analysis, not another repair. Keep the failed parts, read them, and check how the pump was running. The same causes come up from plant to plant:",
   ["The pump runs away from its best efficiency point. See [[problems/pump-running-off-curve/|running off the curve]].",
    "The seal runs dry, or its flush is not working. See [[problems/mechanical-seal-keeps-failing/|why seals keep failing]].",
    "Lubrication: the wrong oil, too much grease, or water and dirt getting in. See [[problems/pump-bearing-failure/|why bearings fail early]].",
    "Too little pressure at the pump inlet. See [[problems/pump-cavitation/|pump cavitation]].",
    "Misalignment, pipe strain or a baseplate that flexes."],
  ]),
  ("5. Fix the cause and write down the standard", [
   "Make the change the analysis points to: trim the impeller or change the control so the pump runs near its best efficiency point, correct the seal flush, fit bearing protection, regrout the base. Then make it the standard, so the next repair does not undo it: alignment tolerances, how seals are installed, which lubricant goes where. A repair shop that reports the cause with every repair makes this much easier.",
  ]),
  ("6. Watch condition between failures", [
   "Once the worst pumps are dealt with, monitoring catches the next problem early.",
   ["Vibration readings on a route, or continuous monitoring on critical machines",
    "Motor power monitoring, which shows dry running and off-design operation. See [[manufacturers/load-controls/|power monitors]].",
    "Oil analysis and a planned lubrication program. See [[services/lubrication-training-audits/|lubrication audits and training]].",
    "Operator rounds: leaks, noise, temperature, oil level"],
  ]),
  ("7. Review the numbers on a schedule", [
   "Look at MTBF, cost per pump and the bad actor list at a fixed interval, monthly or quarterly. Close out each root cause action and check that the pump has stopped failing. A program that is not reviewed turns back into a repair log.",
  ]),
  ("Who should run it", [
   "One named person, with time set aside for it. In a small plant that is the maintenance or reliability lead. Plants without that person can contract it: Southern Design's [[services/reliability-management/|Reliability Management System]] builds the equipment database, reports MTBF and cost per machine, and assigns a lead reliability engineer to work through the bad actors with you.",
  ]),
 ],
 faq=[
  ("What is a pump reliability program?", "A routine for recording pump failures, finding their causes and fixing those causes, so the same pumps stop failing. It combines an equipment list, failure and cost records, root cause analysis and condition monitoring."),
  ("What is a bad actor?", "A pump that fails far more often, or costs far more to keep running, than the rest. Bad actors are where a reliability program starts."),
  ("Do we need software to start?", "No. A spreadsheet with one row per failure is enough to start. Software earns its place when there are too many pumps and repairs for one person to keep straight."),
  ("How long before a reliability program shows results?", "The bad actor list is usually clear once a year of failure records is in one place. Results follow as each cause is fixed, so the timing depends on how quickly the changes are made."),
 ],
 services=["reliability-management", "pump-repair", "lubrication-training-audits"],
 brands=["load-controls", "sdm-mri", "trico", "isomag"],
),
dict(
 slug="types-of-mechanical-seals",
 h1="Types of mechanical seal, and how to choose one",
 title="Types of Mechanical Seals for Pumps: How to Choose",
 meta="The main types of mechanical seal for pumps: single and double, cartridge and component, pusher, bellows, split and balanced. What each is for and how to choose.",
 query="types of mechanical seal / double mechanical seal",
 nav="Types of mechanical seal",
 short="A mechanical seal stops liquid escaping along a pump shaft by holding two very flat faces together, one turning with the shaft and one fixed in the pump. The choices that matter are how many seals there are (single or double), how the seal is installed (component or cartridge) and how the faces are loaded (pusher, bellows or split). The liquid, its temperature and pressure, and what happens if it leaks decide which combination fits.",
 table=("Seal types at a glance", ["Type", "What it is", "Where it fits"], [
  ["Single seal", "One pair of faces, lubricated by the pumped liquid", "Clean, cool, non-hazardous liquids. The most common arrangement."],
  ["Double (dual) seal", "Two seals with a separate fluid between them", "Hazardous, toxic, hot or dirty liquids, and liquids that must not reach the air"],
  ["Component seal", "Separate parts assembled and set on the shaft by hand", "Standard pumps where the fitter knows the seal. Lowest part cost."],
  ["Cartridge seal", "Seal, sleeve and gland supplied as one preset unit", "Where installation errors have caused failures, and on most process pumps"],
  ["Pusher seal", "Springs push a face along the shaft, sealed by an O-ring that slides", "General duty. The sliding O-ring can stick in liquids that crystallize or leave deposits."],
  ["Metal bellows seal", "A welded bellows replaces the springs and the sliding O-ring", "Hot liquids and liquids that would clog a pusher seal"],
  ["Split seal", "Made in two halves that fit around the shaft", "Large pumps and mixers where taking the equipment apart is slow and costly"],
  ["Balanced seal", "Face geometry that lets the pump pressure load the faces less", "High pressure duties, and liquids close to boiling"],
 ]),
 sections=[
  ("How a mechanical seal works", [
   "One face turns with the shaft and the other is fixed to the pump casing. Springs or a bellows, helped by the pressure in the pump, hold them together. A film of liquid a few microns thick sits between the faces, lubricating and cooling them. A working seal passes a tiny amount of that liquid as vapor, which you normally cannot see. O-rings or gaskets seal the remaining paths between each face and the shaft or casing.",
  ]),
  ("Single or double mechanical seal", [
   "A single seal relies on the pumped liquid to lubricate its faces, and anything that passes the faces reaches the atmosphere. That is acceptable for clean, cool liquids that are safe to release in very small amounts.",
   "A double seal, also called a dual seal, has two seals in line with a separate fluid between them. If that fluid is held at a higher pressure than the pump, it is a barrier fluid and the process liquid cannot leak outward. If it is held at a lower pressure, it is a buffer fluid that catches what passes the inner seal. The fluid usually comes from a [[problems/seal-pot/|seal pot]] beside the pump.",
   ["Choose a double seal when the liquid is toxic, flammable or regulated.", "Choose one when the liquid is a poor lubricant: hot, close to boiling, or carrying abrasive solids.", "Choose one when the pump may run dry for short periods, since the barrier fluid keeps the faces wet.", "Otherwise a single seal is simpler and costs less to buy and maintain."],
  ]),
  ("Component or cartridge seal", [
   "A component seal arrives as loose parts. The fitter sets the spring compression on the shaft, and a small error shortens the seal's life. A cartridge seal arrives assembled on a sleeve with its gland, preset at the factory, and slides onto the shaft as one piece. It costs more to buy and removes the most common installation mistakes. A seal that leaks from the first day is usually an installation problem. See [[problems/mechanical-seal-keeps-failing/|why mechanical seals keep failing]].",
  ]),
  ("Pusher, bellows and split seals", [
   "In a pusher seal, springs move one face along the shaft as the faces wear, and an O-ring slides with it. Deposits on the shaft can stop that O-ring moving, which holds the faces open. A metal bellows seal has no sliding O-ring, so it suits hot liquids and liquids that leave deposits. A split seal is built in two halves and fits around the shaft without dismantling the pump, which matters on large equipment.",
  ]),
  ("Balanced and unbalanced seals for high pressure", [
   "The pressure in the pump pushes the seal faces together. In an unbalanced seal the full pressure acts on the faces, which is fine at low pressure and simple to make. As pressure rises, the faces run hotter, the liquid film between them thins and wear speeds up.",
   "A balanced seal has a step in the shaft sleeve or the face, so only part of the pressure loads the faces. It runs cooler and lasts longer at high pressure, and with light liquids that flash to vapor easily. A commonly quoted changeover is around 200 psi (14 bar) in the seal chamber, but speed, shaft size and the liquid all move it. Most cartridge seals for process pumps are balanced.",
  ]),
  ("Double seal layouts: tandem, back-to-back and face-to-face", [
   "The two seals in a double seal can be arranged in three ways.",
   ["Tandem: both seals face the same way, one behind the other. The usual layout with an unpressurized buffer fluid.", "Back-to-back: the two seals face away from each other. A long-established layout with a pressurized barrier fluid.", "Face-to-face: the two rotating faces run against a shared stationary ring. Short, so it fits where space along the shaft is tight."],
   "The API 682 standard names these by function. Arrangement 1 is a single seal, Arrangement 2 is a double seal with an unpressurized buffer fluid, and Arrangement 3 is a double seal with a pressurized barrier fluid.",
  ]),
  ("Seal face and O-ring materials", [
   "Two seals of the same type can behave very differently because of what they are made of. The faces and the O-rings are chosen for the liquid.",
   ["Carbon against silicon carbide: the general choice for clean liquids. Carbon is forgiving if the film between the faces is briefly lost.", "Silicon carbide against silicon carbide, or tungsten carbide: hard faces for liquids carrying abrasive solids. They do not tolerate dry running.", "FKM (Viton) O-rings: oils, fuels and many chemicals. Not for hot water, steam or ketones.", "EPDM O-rings: hot water, steam and caustics. Not for oils or hydrocarbons.", "FFKM and PTFE: aggressive chemicals and high temperatures, at a higher price."],
   "If a seal fails with swollen, hardened or cracked O-rings, check the material against the liquid before fitting the same seal again.",
  ]),
  ("Gland packing or a mechanical seal", [
   "Packing is rope-like material compressed around the shaft. It has to leak a little to stay cool, needs regular adjustment and wears the shaft or sleeve. A mechanical seal leaks almost nothing and needs no adjustment, but costs more and is less forgiving of dry running and solids. Packing still has a place on some slurry and water duties. Most process pumps are better served by a seal.",
  ]),
  ("Flush plans", [
   "A seal lasts when the liquid around its faces is clean, cool and under pressure. Flush plans are the standard piping arrangements, numbered in the API 682 standard, that keep it that way.",
   ["Plan 11: liquid from the pump discharge is fed back to the seal. The default for clean liquids.", "Plan 32: a clean liquid from an outside source is injected at the seal. Used when the pumped liquid is dirty or hot.", "Plan 52: a reservoir supplies unpressurized buffer fluid to a double seal.", "Plan 53: a pressurized reservoir supplies barrier fluid to a double seal."],
   "If the service has changed since the pump was installed, the plan may no longer suit it. On water-flushed seals, [[manufacturers/safematic/|seal water control]] sets the flow and makes it visible.",
  ]),
  ("What to send when you need a seal", [
   ["The pump make, model and size, or the seal's part number", "The liquid, its temperature and pressure, and any solids", "The shaft or sleeve diameter if the pump has been modified", "How the last seal failed, and how long it ran"],
   "Southern Design supplies new seals and offers [[services/mechanical-seal-repair/|seal repair and exchange programs]] with the cause of each failure written down.",
  ]),
 ],
 faq=[
  ("What are the main types of mechanical seal?", "Seals are described in three ways: by number (single or double), by installation (component or cartridge) and by how the faces are loaded (pusher, metal bellows or split). They are also balanced or unbalanced. A cartridge single pusher seal is the most common on process pumps."),
  ("What are the two types of seal found on pumps?", "Gland packing and mechanical seals. Packing is compressed rope that must leak slightly to stay cool. A mechanical seal runs two flat faces together and leaks almost nothing."),
  ("Which mechanical seal is used for high pressure?", "A balanced seal. Its geometry lets only part of the pump pressure load the faces, so they run cooler. Very high pressures or hazardous liquids usually call for a balanced double seal with a pressurized barrier fluid."),
  ("What is a mechanical seal?", "A device that seals the point where a rotating shaft passes through a pump casing. Two very flat faces, one rotating and one stationary, run against each other with a thin film of liquid between them."),
  ("What is the difference between a single and a double mechanical seal?", "A single seal has one pair of faces lubricated by the pumped liquid. A double seal has two seals with a barrier or buffer fluid between them, so the pumped liquid is kept away from the atmosphere."),
  ("Is a cartridge seal better than a component seal?", "It is easier to install correctly, because it arrives preset as one unit. It will not fix dry running, a failed flush or a pump operating away from its best efficiency point."),
  ("When should packing be replaced with a mechanical seal?", "When leakage, shaft sleeve wear or the time spent adjusting packing costs more than the seal. Liquids that must not leak need a seal."),
 ],
 services=["mechanical-seal-repair", "pump-repair"],
 brands=["john-crane", "ppc", "us-seal", "safematic"],
),
dict(
 slug="seal-pot",
 h1="What is a seal pot, and when does a pump need one?",
 title="Seal Pots: What They Do and When a Pump Needs One",
 meta="A seal pot is the reservoir that feeds buffer or barrier fluid to a double mechanical seal. How Plan 52 and Plan 53 pots work, and what the level tells you.",
 query="seal pot",
 nav="Seal pots",
 short="A seal pot is a small pressure vessel mounted beside a pump that holds the fluid for a double mechanical seal. It keeps the space between the two seals full, lets heat escape, and shows through its level and pressure whether either seal has started to leak. An unpressurized pot holds buffer fluid (API Plan 52). A pressurized pot holds barrier fluid (API Plan 53).",
 table=("Buffer and barrier seal pots compared", ["", "Unpressurized pot (Plan 52)", "Pressurized pot (Plan 53)"], [
  ["Fluid in the pot", "Buffer fluid, below the pressure in the pump", "Barrier fluid, above the pressure in the pump"],
  ["If the inner seal leaks", "Process liquid enters the pot and is contained", "Barrier fluid enters the process"],
  ["What reaches the atmosphere", "Buffer fluid only, in normal running", "Barrier fluid only"],
  ["Typical use", "Liquids that must be contained but can be allowed into the buffer fluid", "Toxic or dirty liquids, and liquids that must not reach the outer seal at all"],
  ["What to watch", "Rising level or pressure", "Falling level"],
 ]),
 sections=[
  ("What a seal pot does", [
   "A double seal needs clean fluid between its two sets of faces. The seal pot is where that fluid lives. Two lines connect the pot to the seal, and the fluid circulates between them, driven by a small pumping ring inside the seal or by natural convection as warm fluid rises. The pot gives the fluid volume, lets it cool, sometimes through a cooling coil, and carries the gauges that show what the seal is doing.",
  ]),
  ("Buffer fluid or barrier fluid", [
   "In a Plan 52 arrangement the pot is not pressurized and is normally vented to a safe place. The inner seal does the main sealing work. Whatever passes it is caught in the buffer fluid instead of reaching the air.",
   "In a Plan 53 arrangement the pot is pressurized, commonly with nitrogen, to a pressure above that in the seal chamber. Any leakage across the inner seal is clean barrier fluid going into the process, so the pumped liquid never reaches the seal faces from outside. That suits liquids that are hazardous, abrasive or likely to solidify. The barrier fluid has to be compatible with the process, because some of it will end up there.",
  ]),
  ("What the level is telling you", [
   ["Plan 52, level or pressure rising: the inner seal is passing process liquid into the pot.", "Plan 52, level falling: the outer seal is leaking buffer fluid.", "Plan 53, level falling slowly: normal. Barrier fluid is consumed across both seals and the pot needs topping up.", "Plan 53, level falling quickly: one of the seals is failing. Find out which before refilling.", "Either plan, fluid running hot: circulation has stopped, the cooling has failed or the faces are in trouble."],
   "A level switch or pressure switch on the pot can raise an alarm before the seal fails completely. Record how often each pot is topped up. A change in that rate is the earliest warning.",
  ]),
  ("Getting the installation right", [
   ["Mount the pot close to the pump and above the seal, as the seal maker specifies, so the fluid can circulate.", "Run the lines with a steady upward slope and no high points that trap gas.", "Use gentle bends. Tight elbows and long runs slow the circulation.", "Fill and vent the system fully before starting the pump.", "Use the buffer or barrier fluid the seal maker recommends, and keep it clean."],
  ]),
  ("When a pump needs one", [
   "A pump needs a seal pot when it has a double seal, and it has a double seal when a single seal cannot do the job safely or reliably. See [[problems/types-of-mechanical-seals/|types of mechanical seal]] for how to choose. If a single seal on a difficult liquid fails again and again, a double seal with a pot is one of the fixes worth pricing. See [[problems/mechanical-seal-keeps-failing/|why mechanical seals keep failing]] first, because the cause may be elsewhere.",
  ]),
 ],
 faq=[
  ("What is a seal pot?", "A reservoir that supplies buffer or barrier fluid to a double mechanical seal, with gauges or switches that show the condition of the seal."),
  ("What is the difference between Plan 52 and Plan 53?", "Plan 52 uses an unpressurized pot of buffer fluid that catches leakage from the inner seal. Plan 53 uses a pressurized pot of barrier fluid that keeps the process liquid away from the seal faces."),
  ("What fluid goes in a seal pot?", "A clean liquid that lubricates well and is compatible with both the process and the seal materials. The seal maker's recommendation should be followed, because the wrong fluid shortens seal life."),
  ("Why is my seal pot losing level?", "On a pressurized pot a slow loss is normal. A fast loss, or any loss on an unpressurized pot, means a seal is leaking and should be investigated."),
 ],
 services=["mechanical-seal-repair", "field-service"],
 brands=["john-crane", "ppc", "safematic"],
),
dict(
 slug="mechanical-seal-cross-reference",
 h1="Mechanical seal cross reference: how to identify a replacement seal",
 title="Mechanical Seal Cross Reference: Find the Equivalent Seal",
 meta="Cross reference a mechanical seal three ways: by pump model, by John Crane or U.S. Seal type number, or by measuring the old seal. What to measure and what to send.",
 query="mechanical seal cross reference / us seal cross reference",
 nav="Seal cross reference",
 short="A replacement mechanical seal is identified in one of three ways, in this order: the pump maker's part number or the pump model, the seal type and size (John Crane type numbers are the common language), or measurements taken from the old seal and the pump. Type alone is not enough. The shaft size, the face and elastomer materials, and the seat style also have to match the pump and the liquid.",
 table=("Three ways to cross reference a seal", ["Start from", "What you need", "How reliable it is"], [
  ["The pump", "Pump make, model and size, or the pump maker's seal part number", "Best. The seal is matched to the pump as built, provided the pump has not been modified."],
  ["The seal type", "Maker and type number, such as John Crane Type 1, 2 or 21, plus the shaft size", "Good. Other makers build seals to the same dimensions and list them against these type numbers."],
  ["Measurements", "Shaft diameter, seal working length, seat outside diameter and thickness, and the materials", "Works when nothing can be read. Needs careful measuring and a photograph."],
 ]),
 sections=[
  ("Why John Crane type numbers are used", [
   "Many standard pumps were designed around a small number of John Crane component seals, so those type numbers became shorthand across the industry. Other seal makers publish their own equivalents. [[manufacturers/us-seal/|U.S. Seal Mfg.]], for example, lists its Type E against the John Crane Type 1 and its Type D against the Type 2. An equivalent seal fits the same shaft and seal chamber. Its materials still have to be chosen for the liquid.",
   ["Type 1: elastomer bellows seal, a long-standing general-duty design", "Type 2: a shorter elastomer bellows seal for pumps with less room", "Type 21: a compact elastomer bellows seal, common on smaller pumps"],
  ]),
  ("What to read and measure", [
   ("ol", ["Read the pump nameplate: make, model, size and serial number.", "Look for a part number on the old seal or in the pump's parts list.", "Measure the shaft or sleeve diameter where the seal sits.", "Note the seat (stationary ring) style: a cup-mounted seat, an O-ring seat or a clamped seat.", "Measure the seat's outside diameter and thickness, and the seal's working length.", "Photograph the old seal, both faces and the seat."]),
  ]),
  ("Materials matter as much as the type", [
   "Two seals of the same type and size can be built from different materials. A material code describes the faces, the elastomer and the metal parts. Carbon against ceramic with a general-purpose elastomer suits clean water. Silicon carbide faces and a chemical-resistant elastomer suit abrasive or aggressive liquids. A seal that fits but is made of the wrong materials is a common cause of [[problems/mechanical-seal-keeps-failing/|repeat seal failures]].",
  ]),
  ("When a like-for-like replacement is the wrong answer", [
   "If the seal being replaced failed early, replacing it with the same thing repeats the failure. That is the moment to look at a different seal: a cartridge seal in place of a component seal, a different face material, or a double seal. See [[problems/types-of-mechanical-seals/|types of mechanical seal]].",
  ]),
  ("What to send us", [
   ["Pump make, model and size, and the service it is in", "Any part number from the seal or the pump's parts list", "Shaft or sleeve diameter", "The liquid, its temperature and pressure", "A photograph of the old seal and seat", "How long the last seal ran"],
   "Southern Design supplies seals from the manufacturers on its line card and offers [[services/mechanical-seal-repair/|seal repair and exchange programs]].",
  ]),
 ],
 faq=[
  ("How do I cross reference a mechanical seal?", "Start with the pump make and model or the pump maker's part number. If that is not available, use the seal maker's type number and the shaft size. If nothing can be read, measure the shaft, the seal working length and the seat."),
  ("Can I replace a John Crane seal with another make?", "Often, yes. Other makers build seals to the same dimensions as common John Crane types. The size and the materials must match the pump and the liquid."),
  ("What do the letters in a seal material code mean?", "They describe the face materials, the elastomer and the metal parts. Each maker has its own code, so read it against that maker's catalog."),
  ("Is the shaft size enough to order a seal?", "No. Seals of the same shaft size differ in type, working length, seat style and materials."),
 ],
 services=["mechanical-seal-repair", "pump-repair"],
 brands=["us-seal", "john-crane", "ppc"],
),
dict(
 slug="mag-drive-vs-mechanical-seal-pump",
 h1="Mag-drive vs mechanical seal pump: which to choose",
 title="Mag-Drive vs Mechanical Seal Pump: Which to Choose",
 meta="Mag-drive (sealless) pumps compared with mechanically sealed pumps: leakage, dry running, solids, efficiency, cost and upkeep, and which suits which liquid.",
 query="mag drive vs mechanical seal pump / sealless vs sealed pump",
 nav="Mag-drive vs sealed pump",
 short="A mag-drive pump has no shaft seal, so it cannot leak along the shaft. That makes it the usual choice for liquids that must not escape: toxic, corrosive, flammable or costly ones. A mechanically sealed pump tolerates solids, upset conditions and short dry runs better, is more efficient and costs less to buy. Choose mag-drive when the cost of a leak is high and the liquid is clean. Choose a sealed pump when the liquid carries solids or the pump may run dry.",
 table=("Mag-drive and sealed pumps compared", ["", "Mag-drive (sealless) pump", "Mechanically sealed pump"], [
  ["Leakage", "None along the shaft. The liquid is held inside a containment shell.", "A working seal passes a trace of vapor. A failed seal leaks liquid."],
  ["Dry running", "Poor. Internal bearings are cooled by the liquid and can fail in seconds to minutes.", "Poor for a single seal, better with a double seal and barrier fluid."],
  ["Solids", "Limited. Solids wear the internal bearings and can block the cooling path.", "Better, with the right seal faces and flush."],
  ["Efficiency", "A few points lower, from magnetic coupling and internal circulation losses.", "Higher."],
  ["Purchase cost", "Higher.", "Lower for a single seal. A double seal with a seal pot narrows the gap."],
  ["Routine upkeep", "No seal to maintain. Bearings and shell are inspected at overhaul.", "Seal replacement, and upkeep of flush or barrier fluid systems."],
  ["Protection it needs", "A power monitor or flow check to stop it running dry.", "Flush flow, and level and pressure checks on a seal pot."],
 ]),
 sections=[
  ("How each one keeps the liquid in", [
   "In a sealed pump the shaft passes through the casing, and a [[problems/types-of-mechanical-seals/|mechanical seal]] closes the gap. In a [[products/pumps/mag-drive-pumps/|mag-drive pump]] the shaft stops outside the casing. A ring of magnets on the motor side turns a ring of magnets on the impeller through a sealed containment shell, so nothing passes through the wall.",
  ]),
  ("When mag-drive is the better choice", [
   ["The liquid is toxic, corrosive, flammable or regulated, and a leak means a clean-up, a report or a hazard", "The liquid is expensive, and losses matter", "The liquid crystallizes or hardens in air, which ruins seal faces", "Seals on the duty fail repeatedly and the cause is the liquid itself", "The plant wants to remove seal flush water or barrier fluid systems"],
   "Lined mag-drive pumps from [[manufacturers/finish-thompson/|Finish Thompson]] and [[manufacturers/richter/|Richter]] are built to ANSI dimensions, so they can replace a sealed ANSI pump on the same baseplate and piping.",
  ]),
  ("When a sealed pump is the better choice", [
   ["The liquid carries solids or abrasives", "The pump may run dry, run against a closed valve or lose suction", "The liquid is hot enough, or viscous enough, to cause trouble in the magnetic coupling", "The duty is large, where the efficiency difference costs real money", "The liquid is harmless, such as water, where a small leak has no consequence"],
   "For hazardous liquids that also carry solids, a sealed pump with a double seal and a [[problems/seal-pot/|seal pot]] is the usual answer.",
  ]),
  ("The failure to plan for", [
   "Most mag-drive failures are dry running or running at very low flow. The fix is cheap: a [[manufacturers/load-controls/|power monitor]] that stops the motor when the load drops. See [[problems/mag-drive-pump-failure/|why mag-drive pumps fail]]. Most seal failures trace back to flush, materials or the pump running away from its best efficiency point. See [[problems/mechanical-seal-keeps-failing/|why mechanical seals keep failing]].",
  ]),
  ("What to send for a recommendation", [
   ["The liquid, its concentration, temperature and any solids", "Flow and pressure, and how the pump is controlled", "Whether the pump can run dry or be shut in", "What is installed now and how it has failed"],
  ]),
 ],
 faq=[
  ("Is a mag-drive pump better than a sealed pump?", "For clean liquids that must not leak, usually yes. For liquids with solids, or duties where the pump may run dry, a sealed pump is usually the safer choice."),
  ("Do mag-drive pumps ever leak?", "Not along the shaft, because there is no shaft seal. A leak is possible only if the containment shell or a gasket fails."),
  ("Are mag-drive pumps less efficient?", "Slightly. Some power is lost in the magnetic coupling and in the liquid circulated to cool the internal bearings."),
  ("Can a mag-drive pump replace my ANSI pump?", "Yes, if it is built to ANSI dimensions. It fits the same baseplate and piping."),
 ],
 services=["pump-repair", "hydraulic-system-analysis"],
 brands=["finish-thompson", "richter", "liquiflo", "load-controls"],
),
dict(
 slug="ansi-vs-api-610-pumps",
 h1="ANSI vs API 610 pumps: what the difference is and when it matters",
 title="ANSI vs API 610 Pumps: The Difference Explained",
 meta="ANSI (ASME B73.1) and API 610 pumps compared: construction, pressure and temperature limits, cost and lead time, and which duties call for each.",
 query="ansi vs api pump / api 610 vs ansi",
 nav="ANSI vs API pumps",
 short="ANSI pumps, built to ASME B73.1, are the standard pump of chemical and general process plants: interchangeable in their dimensions, quick to obtain and economical. API 610 pumps are built for refineries and other heavy hydrocarbon service: thicker casings, mounting at the shaft centerline to cope with heat, heavier shafts and bearings, and a longer design life. Use an ANSI pump unless the liquid is flammable or hazardous at high temperature or pressure, or the site's own standards require API.",
 table=("ANSI and API 610 pumps compared", ["", "ANSI (ASME B73.1)", "API 610"], [
  ["Written for", "Chemical and general process service", "Petroleum, petrochemical and natural gas service"],
  ["Dimensions", "Fixed by the standard, so one maker's pump replaces another's", "Not interchangeable between makers"],
  ["Casing mounting", "Feet under the casing", "Supports at the shaft centerline, so the pump stays aligned as it heats up"],
  ["Pressure and temperature", "Moderate. Typically flanges rated Class 150 or 300.", "High. Heavier casings and flanges, with allowance for corrosion."],
  ["Shaft, bearings and seal chamber", "Sized for general duty", "Heavier, with seal chambers built for API 682 seals"],
  ["Cost and lead time", "Lower and shorter. Parts are widely stocked.", "Several times the cost, with longer lead times"],
 ]),
 sections=[
  ("What ANSI means", [
   "ASME B73.1 fixes the outside dimensions of horizontal end suction pumps: the baseplate, the flange positions and the shaft height for each size. A plant can replace one maker's pump with another's without changing the piping. See [[products/pumps/ansi-process-pumps/|ANSI process pumps]]. The same standard is why [[products/pumps/goulds-3196-ansi-pump-parts/|replacement parts for installed ANSI pumps]] are widely available.",
  ]),
  ("What API 610 adds", [
   "API 610 is a specification for reliability in hazardous service. It asks for a pump that will run for years between overhauls with flammable liquids at high temperature. The visible difference is the centerline-mounted casing: the pump grows evenly up and down as it heats, and the shaft stays in line with the driver. Less visible are the thicker casing walls, stiffer shaft, heavier bearings and stricter testing.",
  ]),
  ("How to decide", [
   ["Flammable or toxic hydrocarbons at high temperature or pressure: API 610.", "A refinery or a site whose engineering standards name API 610: API 610.", "Acids, caustics, water, and most chemical transfer at moderate conditions: ANSI.", "Corrosive liquids that must not leak: an ANSI dimensional [[products/pumps/mag-drive-pumps/|mag-drive pump]].", "Unsure: send the liquid, temperature and pressures, and the site standard if there is one."],
   "Older editions of API 610 gave guide limits above which a full API pump was expected, commonly quoted as about 300 F (150 C) and 275 psi discharge pressure for flammable or hazardous liquids. The project specification and the site's own standards decide, not those figures alone.",
  ]),
  ("The cost of choosing wrongly", [
   "An ANSI pump in a duty that needs API risks casing distortion, seal leaks and a fire hazard. An API pump in a duty that needs only ANSI costs several times as much and takes far longer to arrive, with no benefit. Either way, a pump running away from its best efficiency point will be unreliable. See [[problems/pump-running-off-curve/|running off the curve]].",
  ]),
 ],
 faq=[
  ("What is the difference between ANSI and API pumps?", "ANSI pumps follow ASME B73.1 and are dimensionally interchangeable pumps for chemical and general service. API 610 pumps are heavier, centerline-mounted pumps built for hazardous hydrocarbon service at higher temperatures and pressures."),
  ("Is an API pump better than an ANSI pump?", "It is built for harder duty, not better for every duty. In moderate service an ANSI pump does the job at a fraction of the cost."),
  ("Can an ANSI pump be used in a refinery?", "On utilities and non-hazardous services, often yes. On flammable or hazardous process streams, the site standard usually requires API 610."),
  ("Why are API pumps centerline mounted?", "So that thermal growth is equal above and below the shaft, which keeps the pump aligned with its driver when handling hot liquids."),
 ],
 services=["hydraulic-system-analysis", "pump-repair"],
 brands=["hisco", "sulzer", "finish-thompson"],
),
]
