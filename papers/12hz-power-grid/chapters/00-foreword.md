# {{d:id00001}}

Every good engineering story starts with a malfunction. Something breaks, the bill comes due in the real world, and someone has to figure out how to keep the lights on and the water running with what is actually on hand.

This book started with five of those malfunctions.

The bottom line comes first. Fixing them this way saves America **$659 billion over thirty years and $1.64 trillion over sixty**, more than today's whole transformer fleet costs to buy and power (131% and 163% of it), counting the expected cost of fires, sabotage, data-center queues and an import blockade ({{c:id02040}}).

The first is the steel queue. A large power transformer fails, and the region it feeds goes dark. You call the factory for a replacement, and the factory tells you to wait three years. Every conventional 50 or 60 Hz transformer core requires grain-oriented electrical steel (GOES), a specialty alloy rolled at about a dozen mills across roughly ten countries, with zero mills anywhere in Africa and a single producer in the United States. You can build ten new transformer factories tomorrow and they will all stand in line behind the same dozen mills.

The second is a rifle round. In the early hours of 16 April 2013, gunmen fired for about nineteen minutes from outside the fence of the Metcalf substation near San Jose, California. Seventeen transformers were damaged and some 52,000 US gallons (200,000 litres) of oil drained out. Nothing burned, and the operator rerouted power around the damaged yards, so no customer lost service; but the repair took about four weeks and cost US$15.4 million. A congressman said afterwards that under slightly different conditions there could have been serious power outages or worse: a hot afternoon, a plant down for maintenance, and there would have been no slack to reroute into. In December 2022, gunfire at two substations in Moore County, North Carolina, did cut power, to about 45,000 customers, and it was more than four days before Duke Energy had every one of them back on.

The third is a January blizzard at fifty below. Power dies at an Arctic base or a northern mine. Lithium batteries lose their nerve in deep cold. Natural-ester transformer oil threatens to gel solid, and below minus forty-two Celsius even a propane tank stops boiling and drops to zero pressure. Every winter, remote northern operations haul millions of litres of heating diesel over shrinking ice roads just to keep pipes from splitting and equipment from freezing solid.

The fourth is a dry lake and a burning road junction. Between 2023 and 2026, drought dropped Lake Kariba to within metres of turbine shutdown across Zambia and Zimbabwe. Meanwhile, in Uganda, lightning and overloads blow road-junction distribution transformers every few months. Put semiconductor solid-state transformers at those junctions and a generation crisis turns into a permanent foreign-currency crisis: the failed module sits twelve months out on a shipping manifest while expatriate engineers commute from Kabira Country Club in Kampala to maintain national infrastructure no local crew is allowed to touch.

The fifth is a deceptively cheap diode bridge. Wire a five-dollar single-phase bridge onto a 335 V line-to-neutral tap of the new 12 Hz grid, and every modern laptop charger, LED driver, and inverter in the building charges straight to 474 V peak and blows its 400 V input stage.

The first four are happening now. The fifth is the one the new grid is built to get right, and it is why power reaches the building the way it does. Each has a first-principles fix built from materials and physics that already exist.

Drop transmission frequency by four or five times: to **12 Hz** for 60 Hz regions, or **12.5 Hz** for 50 Hz regions. We chose those two rather than the railways' 16.7 Hz for three reasons: they divide today's frequencies by exactly five and four, which keeps every converter and every tie a clean whole-number ratio; their eddy-current losses are lower again than at 16.7 Hz, by a factor of 1.8 at 12.5 Hz and 1.9 at 12 Hz, since loss falls as the square of the frequency; and that margin is what lets plain commodity steel do the work of the specialty alloy. Europe's 16.7 Hz railway power grid has run low-frequency transmission, switchgear, tap changers, protection, and frequency converters in service for 114 years. Stepping down to 12 or 12.5 Hz cuts the eddy-current loss in a given thickness of core steel by sixteen times from 50 Hz and twenty-five times from 60 Hz. Suddenly you don't need those dozen GOES mills at all. In peacetime you can use widely traded motor-grade non-oriented steel (NOES) for minimum core loss; in a domestic surge or blockade you drop seamlessly, on the exact same frequency and switchgear, to **commodity cold-rolled Interstitial-Free (IF) sheet steel (`EN 10130 DC06` / `ASTM A1008 EDDS`)** [22], the sheet steel stamped into car body panels and washing machines at ordinary mills worldwide. The price is weight: a core that runs at a fifth of the frequency needs more steel and copper for the same power, 3.3 to 3.9 times the active core-and-copper mass (about 3.2 times installed mass) of a grain-oriented unit, which {{p:id00300}} meets by building and shipping the unit in modules.

Fill those tanks with hermetically sealed canola or rapeseed natural ester, add mechanical float switches and isolation valves on every radiator bank, and a rifle round costs you a radiator bank, not a transformer. You close two valves, weld the fin, top up the fluid, and put the unit back on line in days, where Metcalf took weeks.

Wrap Arctic units in insulated cabinets fed by Arctic diesel hydronic loops, liquid-withdrawal vaporizers, or passive zero-power geothermal thermosiphons (the same buoyancy-driven subterranean loop physics proven in Alberta by Calgary's Eavor Technologies), and the transformer stays warm even through a weeks-long blackout with zero pump power.

Connect drought-struck hydro basins to distributed solar and East Africa's volcanic geothermal baseload in Nakuru County, Kenya (Olkaria and the Menengai caldera) through locally wound transformers built by trade-skilled local crews trained in months. Deliver power into buildings through a shared **compound 12-pulse dual-secondary transformer** and twelve passive stud diodes: rock-steady, isolated **380 V DC** (369.5 to 382.5 V DC, flicker-free at 144 or 150 Hz) with no active control chips in the rectifier path.

The six Parts of this volume walk that entire stack from executive motive to wrench-in-hand field practice:

| Audience | Start With | Then Read |
|---|---|---|
| **Ministers, executives, & energy planners** | {{p:id00100}} | {{p:id00400}}, {{c:id02040}}, & {{d:id00900}} |
| **Grid & utility system engineers** | {{p:id00200}} | {{p:id00600}}, {{p:id00300}}, & {{c:id02025}} |
| **Developing-nation & microgrid planners** | {{p:id00600}} | {{p:id00200}} & {{p:id00500}} |
| **Transformer OEMs & substation designers** | {{p:id00300}} | {{p:id00200}}, {{c:id02040}}, & {{d:id00950}} |
| **Defence & procurement staff (CAF / NATO)** | {{p:id00400}} | {{p:id00300}} & {{p:id00100}} |
| **Licensed electricians & field technicians** | {{p:id00500}} | {{p:id00200}} ({{s:id02013}}) |

Every Part stands on its own for its primary audience, while cross-references tie the entire specification into one consistent engineering whole. Keep the lights on and the water running: when the supply chains fail, our power won't.
