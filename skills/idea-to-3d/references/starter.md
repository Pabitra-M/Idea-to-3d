# Optional local CAD and viewer starter

Use this for a new rigid mechanism or dimensioned product. It is an example pipeline, not a dependency of the skill. Existing projects may already have better exporters or renderers. Resolve the skill directory from the loaded SKILL.md. Run in the working project and choose a new destination.

```sh
python "<skill-dir>/scripts/new_project.py" product-study
cd product-study
```

The Python example uses CadQuery 2.8, NumPy and trimesh. The optional web build uses Node, Three.js and esbuild. Check imports first, then install missing dependencies in the project's environment if appropriate. These are the versions exercised by the starter. No API key is needed. Do not bundle runtime environments, credentials, caches or machine-specific paths in deliveries.

```sh
python -m pip install cadquery==2.8.0 trimesh==5.2.2 numpy
npm ci --no-audit --no-fund
python model.py
npm run viewer
```

The included model is a macro camera rail. For a new task replace its geometry, title, display caption, motion, camera, tests and any subject-specific UI. Use the reference unchanged only to smoke-test the workflow. Build in the copy, leaving the installed skill reusable. Use a fresh output folder for a new revision or package only files listed in the current manifest. Older generated components can otherwise leak into the delivery.

## Geometry interface

`Design.add(key, shape, name, job, color, ...)` accepts one CadQuery solid, compound or workplane per stable ASCII identifier. A single entry can be a multi-solid layout component. Use a unique ID for every separately selectable or moving item. The geometry is already placed in the assembly frame. Optional arguments:

| Argument | Meaning |
|---|---|
| material | Visual cue such as steel, rubber, paint. Record verified material grades separately. |
| cover | Hide with the cutaway control. A virtual cutaway is not a real maintenance sequence. |
| delta | Translation in millimetres at the end of one stroke. |
| pivot, axis, turns | World-space pivot, rotation axis and signed revolutions over one stroke. Rotation precedes translation. |
| explode | Additional world translation for exploded viewing only. |

Use millimetres with Z up in CAD. The viewer maps a point (x,y,z) to (x,z,-y)/1000. Angles use the right-hand convention. Verify the sign of a screw against the actual helix. Shapes for moving parts must share compatible pivots and axes. `pose(key,u)` and the browser use the same model fields for 0 to 1 stroke progress. For multiple timed or nested joints, extend both evaluators consistently. The starter intentionally uses one reversible motion channel.

Call `design.clearance("Slider","Base",minimum=1.5,samples=15)` on carefully chosen disjoint pairs before `design.export()`. Use actual engineering or stated trial clearances. Add analytic checks for extrema, or more suitable collision methods, when coarse sampling could miss contact. An axis-aligned bounding box does not measure a hole, bearing fit or wall thickness.

## Verify the result

- In output, confirm assembly.step, parts, model.glb, model.json, parts.csv and checks.json match the intended revision. The exporter reopens the full STEP and checks the GLB names and spans. Check any individual parts or additional delivery files separately.
- Run the viewer build after CAD changes. Open output/viewer.html in a WebGL 2 browser from disk. Model and runtime are embedded. Test Fit, Cutaway, Explode, selection, list search, play and scrub. Inspect small screens and screenshots. Replace the opening angle, add lighting or specialized cutaways and optimize geometry where necessary.
- For the supplied example, 160 mm of travel with 8 mm lead gives 20 turns. At midpoint expect 80 mm of carriage movement and 10 turns in magnitude. Change this expectation for a new design.
- For a sharing archive include the project source, dependency lock, tested output and requested documentation. Give a direct local link or file for immediate inspection. Do not present the sample's numeric results as evidence for a different model.
