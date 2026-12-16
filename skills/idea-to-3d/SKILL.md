---
name: idea-to-3d
description: Turn a rough idea, sketch, photo, dimensions or existing model into a detailed editable 3D design. Use for product concepts, CAD assemblies, machines, factory layouts, mechanical cutaways, exploded views, interactive Three.js demonstrations, or improving and rating an existing model. Especially useful when the user wants to see how parts move and connect.
---

# Idea to 3D

Deliver a usable visual artifact early. Default to concise text, direct links and one strong preview. Target at least 9/10 on the visual and functional model review in [review.md](references/review.md). Keep physical qualification separate.

## Interpret the brief

- Extract the purpose, user's named parts, dimensions, materials, movement, environment, audience and preferred format. Inspect supplied references, existing assets and launch scripts before starting a replacement.
- Preserve explicit constraints across revisions. For marked-up images map each mark to a location and an action. Use one known dimension to scale a calibrated view. A perspective photo alone does not determine depth or tolerances.
- For a vague idea, choose a coherent concept and plausible proportions. Record editable assumptions next to parameters. Ask only for an ambiguity that would materially change the deliverable and cannot be inferred. A missing dimension can stay provisional for concept work.
- If design freedom matters, compare alternatives briefly by fit, access, appearance, motion and complexity. Implement the strongest solution. Respect the requested number of alternatives if specified.

## Build for the actual use

- For machines, dimensioned products and moving assemblies, read [mechanisms.md](references/mechanisms.md). Use editable parametric solids where fits or STEP matter. The optional [starter](references/starter.md) provides reusable CAD export, a local Three.js viewer, part isolation, exploded views, motion and checks. Reuse the user's stack when it already works.
- For sculptural forms or visual scenes, use native meshes, Blender or the project's modeling tools. Build silhouette and topology first, then bevels, thickness, seams, hardware, materials and secondary detail at believable scale. Keep mesh, material and transform names meaningful. Preserve editability. Do not route a dimensioned CAD task through a mesh-only workflow.
- For rooms and factories, establish footprint, openings, walls, equipment axes, floor contacts, clear routes and operator sightlines before adding context. Inspect top-down and from the operator position. Support a cutaway if the interior would be hidden.
- Preserve one authoritative geometry source and one motion state. Derive renders, views, labels, dimensions and exports from it. Pick neutral lighting, visible edge contrast, consistent materials and a readable default camera. Expose the requested work directly without an unrelated landing page.
- Choose the smallest useful deliverable set. A plain model may need source, GLB and preview only. A working machine explanation benefits from selectable parts, labeled cover removal, a timed cycle and a synchronized close-up of what moves inside. Add parts schedules, dimensions or control diagrams when relevant. Carry requested formats through to the actual files.

## Prove and deliver

Read [review.md](references/review.md) before sign-off. Open the exported result, inspect real screenshots and test motion, navigation and failures that matter. Fix correctable deficiencies and rerun affected checks. Score evidence honestly. Do not invent test results, inflate the score or imply a real machine is approved.

Put detailed findings, dependencies, assumptions and unresolved build issues in the project. Lead the chat response with the actual artifact or verified link. If useful, include a portable archive containing the editable source and the tested entry point. State any important limitations briefly. Keep user files and private assets in the requested workspace.
