# Mechanical and process design

## One model for every view

Keep dimensions in a single parameter set. Establish a world datum, units and a stable identifier per component and repeated instance. Make separate nodes for each moving link, fixed housing and independently removable part. Build the load path from foundation to actuator, coupling, transmission, support, tool and payload. Model the mechanism behind a cover when the user asks to learn how it works. A transparent block alone cannot show a working transmission.

Before detailing, mark work envelope, operator access, supply and return paths, inlet, discharge, service clearance and maintenance removal paths. Check every station and the transitions between them. Include fastener access, shafts through bearings, wall thickness, hose slack and support points as the brief demands.

## Derive motion

Use one reversible state function of time or commanded position. Evaluate it for animation, close-ups, control readouts and numerical tests. Store bind transforms and rotate about actual joint axes. Parent the payload and moving limit targets to the right links. Keep housings, sensor bodies on fixed rails and motor windings still. Avoid accumulating frame deltas on a prior pose.

- Screw displacement equals signed shaft revolutions times **lead**. Thread pitch equals lead only for a single start. Show the anti-rotation guide, axial bearings, coupling, translating nut and rotating screw. One-turn jog is a useful check.
- For external gears, signed output turns equal negative input turns times driver teeth divided by driven teeth. Match centre distance to pitch radii and phase teeth at contact. Label generic internals as illustrative when supplier geometry is unavailable.
- Belt motion follows pitch radius times shaft angle in radians under a no-slip assumption. Include wraps, return path, tensioning and support. Tie cleat travel to belt travel. A carried object leaving the belt needs a plausible continuous receiving path. Label any imposed product trajectories. A prescribed trajectory cannot validate breakage or jam resistance.
- Cylinder stroke moves the piston and rod. Show the mechanical linkage, end stops and feedback. Distinguish the cylinder reaching a limit from proof that the attached part moved.
- For sequential processes, map each phase to inputs, outputs, permissives and an observable stop condition. Test blocked discharge, missing feedback and interrupted cycles. Keep part counts, fluid mass, surface level and status consistent. Only claim a fluid, force or heat simulation if those quantities were actually modeled.

For requested teaching views, pair the assembly with a synchronized cutaway. Use step, play, pause, scrub, direction, speed and virtual cover controls as useful. Offer simple part labels, movement arrows, position and turn readouts. Avoid visual aliasing by slowing the entire demonstration or adding a jog mode. Clearly identify scaled time. A virtual cutaway is a viewing aid.

## Evidence for making a machine

- Maintain a part register keyed by identifier. Include quantity, purpose, envelope, material or finish proposal, mating parts, drive or sensor interface and source status as needed. Use a separate sensor list with tag, location, signal type, input, controller decision and downstream action. Distinguish actual modeled devices, built-in encoders, inferred states and additional protection still to specify.
- When hardware is requested, check current manufacturer drawings, ratings and requested regional sourcing. Record source URLs and range limits, mounting, environment, interface and compatibility assumptions. Distinguish a candidate or supplier listing from confirmed stock. Cross-check declared loads, gear ratios, accelerations, timing, torque, brake and thermal duty with the design.
- Use fresh technical and regulatory sources when the intended use requires them. For food equipment, review contact materials, drainability, cleanability, pooling, drip paths, segregation and water quality. Keep recovery routes isolated until their intended use is validated. Refer actual protective controls and qualified commissioning to the appropriate engineering review.
- For drawings, preserve assembly datums. Display units, projection directions, scale and measured spans. Include silhouettes of curved surfaces and visible edges. Overall spans from a bounding box are layout information. Production drawings also require interfaces, fits, tolerances, materials, welds, surface treatments and an engineering release.
- Tests should include the moving envelope at station endpoints, intermediate positions and events such as a gate opening. Use broad-phase bounds to narrow the search, then solid interference or distance queries for close pairs. Separate intended contact from interference. Record what was excluded. Sampled poses cannot rule out between-frame contact.
