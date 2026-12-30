# A first flight for Nullbreak

**Proposal · 31 December 2026.** The long-term target here is one person reaching more than 100 km above mean sea level and a safe return. Record the altitude datum and uncertainty. Require the lower end of the measured altitude interval to exceed 100 km. An orbital mission additionally requires a sustained orbit and controlled return. No crewed vehicle or flight contract exists in this proposal.

## What changes between these missions?

Start at rest on a spherical, nonrotating Earth. Use [Earth's radius and gravitational parameter](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html) rounded to R = 6,371 km and μ = 398,600 km³/s². At radius r = R + h the increase in mechanical energy per delivered kilogram is

$$
\Delta e = \mu(1/R-1/r)+v^2/2.
$$

With km and seconds the result is in MJ/kg. Compare a vertical trajectory momentarily at rest at its peak with a [circular orbit](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/flight-to-orbit/) at speed $v=\sqrt{\mu/r}$.

| Endpoint | Speed at endpoint | Height term | Motion term | Total |
|---|---:|---:|---:|---:|
| 100 km peak | 0 km/s | 0.967 MJ/kg | 0 | 0.967 MJ/kg |
| 400 km circular orbit | 7.673 km/s | 3.696 MJ/kg | 29.434 MJ/kg | 33.130 MJ/kg |

For one tonne delivered, that is about 269 kWh versus 9,203 kWh. About 89% of the orbital energy comes from motion. Merely reaching 400 km leaves the vehicle falling back. These ideal endpoint differences exclude the launch vehicle, propellant, drag and losses. They cannot price a flight, size a vehicle or establish a safe return.

## Choose a flight partner by the evidence

- **Suborbital capsule.** A high-thrust rocket can lift a capsule, which coasts through apogee and returns. Ask for the operator's measured altitude history, abort coverage, recovery evidence and flight availability. [New Shepard](https://www.blueorigin.com/news/new-shepard-to-pause-flights) announced a pause of at least two years in January 2026.
- **Air-launched rocket plane.** [SpaceShipOne](https://www.smithsonianmag.com/smithsonian-institution/october-4-2004-spaceshipone-wins-10-million-x-prize-1294605/) demonstrated private piloted suborbital flight. The carrier aircraft supplies the first climb. The rocket plane still needs powered ascent and a safe glide home. Check individual results. [Galactic 07](https://www.virgingalactic.com/news/virgin-galactic-completes-12th-successful-spaceflight) reported 54.4 miles, about 87.5 km.
- **Orbital capsule.** Work through an established crew transportation provider and mission integrator. [NASA and Axiom](https://www.nasa.gov/news-release/nasa-selects-axiom-space-for-fifth-private-mission-to-space-station/) illustrate the partnership model. Require evidence for orbital insertion, life support, deorbit, thermal protection and recovery. A satellite rideshare slot provides none of those crew guarantees.

A balloon can test instrumentation in the stratosphere. [Electric propulsion](https://www.nasa.gov/humans-in-space/the-propulsion-were-supplying-its-electrifying/) trades low thrust for sustained acceleration in space. Neither independently launches a person from Earth to this target. The [local stress review](../docs/local-stress-review.md) gives no mechanism for an isolated Casimir assembly to accelerate its center of mass.

## The first 90 days

Build an offline tool that tells an experiment team **which intervals of a recovered log contain two timely measurements**. The first customer to interview is a university payload team that has had to reconstruct missing or late data after flight. The hardware can stay on a bench until a real use case and a host exist.

| Time | Deliverable | Decision |
|---|---|---|
| Days 1–14 | Obtain a sample log, clock definitions and an independently annotated fault from a payload team. Agree on a maximum age in ticks and how clock resets are recorded. | If the clocks cannot be related, mark those intervals unknown. Do not compare receipt time to acquisition time. |
| Days 15–45 | Record two independent ambient pressure channels and temperature on the bench. Preserve raw frames, channel IDs, sequence numbers, acquisition and receipt times, clock epoch and calibration metadata. | Inject dropped frames, duplicates, delays, future ticks and resets. A late duplicate must never refresh an old acquisition. |
| Days 46–75 | Freeze the rules. Replay an unseen log with known fault intervals and compare to the team's existing analysis. | Require zero invalid pairs accepted on that set. Report the total tested, rejected valid pairs and uncovered intervals. Reject an implementation that simply discards all valid data. |
| Days 76–90 | Give the host the raw recording, deterministic replay, discrepancy report and a read-only interface spec. | Seek an uncrewed hosted flight only after independent review. Stop if the tool adds no diagnostic value over the existing process. |

A possible first host is a student sounding rocket or balloon experiment. [REXUS 35 carried a Slovak experiment to 75.5 km](https://www.esa.int/Education/Rexus_Bexus/Student_experiments_launched_on_sounding_rockets). That would test the instrument below the target altitude. A later uncrewed flight above 100 km could validate the recorder in the target environment. Neither qualifies a crew vehicle.

### Executable part of the proposal

Run `lean formal/Telemetry.lean` with Lean 4.19.0. No Mathlib dependency is needed for this file. The [model](../formal/Telemetry.lean) only decides whether two timestamps are eligible for comparison. At tick 10 with a two-tick limit, ticks 8 and 10 qualify. At tick 11 that same pair has expired. A future tick can pass a naive natural-number age test because 10 minus 11 saturates to zero. The explicit ordering check rejects it.

Lean proves a skew bound and that an expired first sample stays rejected as time advances. The model assumes a common monotonic time scale and correct epoch assignment. It cannot detect a stuck sensor with fresh timestamps, shared clock errors or false data. Frame decoding, duplicate handling, clock synchronization, sensor validation and hardware tests remain open. No control output is proposed.

## Where a crew program starts

The independent crew program needs qualified operators, authorization in the relevant jurisdiction, independent safety review and evidence from uncrewed tests. Review failure tolerance, abort and escape throughout flight, loads, pressure, oxygen, carbon dioxide, temperature, return heating, landing, medical support and rescue. [NASA's human-rating overview](https://www.nasa.gov/general/human-rating-and-nasa-std-3001/) is a reference for that discussion. The operator owns the safety case. Neither the Lean checks nor a successful payload flight authorizes a person to fly.
