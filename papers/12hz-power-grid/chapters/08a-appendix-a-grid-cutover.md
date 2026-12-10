# {{c:id02025}} — Grid Cutover Plan: The River Diversion Method

## {{s:id02026}} — Scope and Applicability

As established in {{s:id06054}} of {{p:id00600}}, **primary deployment of 12 / 12.5 Hz grids is new-build electrification, parallel industrial/data-center spurs, defence microgrids, and post-disaster reconstruction**, never forced wholesale replacement of a healthy, intact 50/60 Hz residential grid (which would impose prohibitive legacy-load replacement costs). Where a utility *does* elect to convert an existing transmission corridor (for example, to quadruple AC transfer capacity on a congested long-distance line, extend a submarine cable link, or modernize an aging corridor after severe damage) the **River Diversion Method** below converts the corridor section by section with outages measured in hours rather than days. References to "12 Hz" in this appendix apply identically to **12.5 Hz** in 50 Hz host regions.

## {{s:id02027}} — Conductors Are Frequency-Agnostic

The transmission and distribution conductors, aluminium ACSR (aluminium conductor, steel-reinforced) strung on steel or wooden structures, carry 12 Hz current exactly as well as 50 Hz. Skin effect is actually lower at 12 Hz (skin depth approximately 19 mm vs. 8.5 mm at 60 Hz in copper, proportionally better in aluminium), so conductor performance improves slightly at the lower frequency. Towers, insulators, and right-of-way are entirely frequency-independent. Only the transformers at each end of a corridor section are frequency-specific: a 50 Hz transformer core saturates catastrophically at 12 Hz, and a 12 Hz transformer is oversized and inefficient at 50 Hz. The cutover is therefore primarily a transformer replacement operation. The conductors, towers, and right-of-way are retained in place.

## {{s:id02028}} — The River Diversion Method

When engineers build a dam on an active river, they do not stop the flow. They construct a temporary diversion (a tunnel, a cofferdam, a channel) that routes the river around the construction site. The river continues flowing, the dam is built in the dry, and when the dam is complete the diversion is closed. One set of diversion equipment serves multiple dam projects, moving from site to site as each is completed.

The same principle converts a grid:

*Step 1: Pre-stage (weeks, no outage):* Install new 12 Hz transformers at both substations flanking the corridor section to be converted. The new transformers sit de-energized alongside the existing 50 Hz units. No outage required for installation.

*Step 2: Temporary bypass (days, no outage):* For critical corridors where even a brief outage is unacceptable, string a temporary conductor on the existing towers using spare cross-arm positions. Many transmission lines are designed for double-circuit configuration but carry only one circuit; the spare positions are available for the bypass. Where both circuits are in use, one circuit serves as the temporary 12 Hz path while the other continues 50 Hz service. Connect the temporary conductor to the pre-staged 12 Hz transformers. Energize and verify under test load.

*Step 3: Load transfer (hours):* Transfer loads from the 50 Hz path to the 12 Hz path. For non-critical corridors: a planned 4–8 hour outage; disconnect existing conductors from the 50 Hz transformers, reconnect to the 12 Hz transformers, energize. For critical corridors served by the temporary bypass: seamless transfer with zero outage, as the bypass carries the load while the permanent path is reconnected.

*Step 4: Recovery (days, no outage):* De-energize and remove 50 Hz transformers. Recover temporary bypass conductors for reuse. Move the temporary conductor stock and recovered transformer materials (copper, steel) to the next corridor section.

*Step 5: Repeat:* The temporary conductor stock moves section by section across the national grid. One set of temporary conductors serves the entire conversion, exactly as one set of diversion equipment serves multiple dam projects.

## {{s:id02029}} — The Bus-Tie Rotary Converter

During conversion, substations at the boundary between converted (12 Hz) and unconverted (50 Hz) sections require power flow between both frequency domains. A rotary frequency converter installed as a bus-tie between the 12 Hz and 50 Hz sections of the substation provides this power transfer. The inherent flywheel effect ({{s:id02011}}) delivers power smoothing and frequency stability at the interface between the two grid domains.

As corridors radiating from a substation are converted one at a time, the 50/60 Hz domain at that substation shrinks and the low-frequency domain grows. When all corridors are converted, the bus-tie rotary converter is either repurposed as a grid-forming flywheel at that location, moved to the next substation undergoing conversion, or relocated to an international interconnector as a permanent cross-frequency interface (50/12.5 Hz, 60/12 Hz, or 12/12.5 Hz between adjacent low-frequency grids of differing host families). The bus-tie converter fleet, like the temporary conductor stock, is reusable capital equipment that moves through the grid during conversion and finds permanent homes when conversion is complete.

## {{s:id02030}} — Section Sequencing

Conversion proceeds outward from the first energized 12 Hz generation source:

1. Convert the corridor connecting the generation source to the nearest major substation.
2. Install a bus-tie rotary converter at that substation between the new 12 Hz bus and the existing 50 Hz bus.
3. Convert corridors radiating from the substation, one at a time, using the river diversion method.
4. As each section converts, its loads transfer to 12 Hz supply. The 50 Hz domain contracts; the 12 Hz domain expands.
5. Move bus-tie converters and temporary conductor stock progressively outward as the conversion front advances.

The conversion front moves through the network like a wave, with a clear boundary between the converted and unconverted domains at each stage. At no point does the entire grid undergo simultaneous disruption. Each converted section begins delivering the benefits of the 12 Hz architecture immediately upon energization.

## {{s:id02031}} — Outage Budget

| Corridor type | Bypass method | Outage per section |
|:---|:---|:---|
| Non-critical, single circuit | Direct switchover | 4–8 hours |
| Critical, double-circuit towers | One circuit as bypass | Zero |
| Critical, single circuit | Temporary bypass conductor | Zero |
| Distribution (sub-transmission) | Direct switchover at substation | 2–4 hours |
| Consumer service (new 600V tier) | New installation, not conversion | Zero |

The consumer service tier (600V-class) is typically a new installation rather than a conversion of existing low-voltage circuits. New 600V-class transformers and conductors serve areas that previously had unreliable or no service. Existing consumers continue receiving 50 Hz through a local frequency converter at the distribution substation until their service is upgraded, providing backward compatibility during the transition.

## {{s:id02032}} — Temporary Conductor Accounting

The temporary conductor stock is a capital asset, not a consumable cost. Aluminium ACSR conductor is pulled down, respooled, transported, and restrung at the next section. A single set sufficient for the longest corridor section in the network serves the entire national conversion over the multi-year program, then becomes permanent inventory for emergency restoration, network extension, or export to the next country that adopts 12 Hz.

Decommissioned 50 Hz transformers yield recoverable copper and steel. Copper from windings is remelted and drawn into wire for new 12 Hz transformers or sold as commodity metal. Core steel from conventional GOES-core transformers is recycled as structural material. This material recovery partially offsets the cost of new 12 Hz equipment and ensures nothing is wasted in the conversion process.
