<h1 align="center">Idea to 3D</h1>

<p align="center"><strong>Turn a sketch, photo or short description into an editable 3D model with Codex.</strong></p>

<p align="center">
  Explore moving parts, open a cutaway or pull an assembly apart in an interactive viewer.
  Export STEP files for CAD or a GLB model for the web.
</p>

<p align="center">
  <a href="https://github.com/Pabitra-M/Idea-to-3d/releases/latest/download/camera-rail-demo.zip"><img src="badges/download.svg" width="174" height="28" alt="Download the 3D demo"></a>
  <a href="#install-in-codex"><img src="badges/install.svg" width="144" height="28" alt="Install in Codex"></a>
  <a href="skills/idea-to-3d/assets/starter/model.py"><img src="badges/source.svg" width="168" height="28" alt="View Python source"></a>
  <a href="LICENSE"><img src="badges/license.svg" width="144" height="28" alt="MIT license"></a>
</p>

---

## Try it before installing

[Download the camera rail demo](https://github.com/Pabitra-M/Idea-to-3d/releases/latest/download/camera-rail-demo.zip), unzip it and open **viewer.html** in a WebGL 2 browser. The viewer runs offline with no Python, Node.js or CAD installation.

Press **Play** to move the camera. Pause halfway and select **Carriage** to see 80 mm of travel. Select **Spindle** to see 10 turns in the drive direction. The example uses an 8 mm lead and 160 mm of travel.

## Install in Codex

Paste this into Codex to install from GitHub.

```text
$skill-installer Install the skill from https://github.com/Pabitra-M/Idea-to-3d/tree/main/skills/idea-to-3d
```

If the skill does not appear in the skills menu, restart Codex.

<details>
<summary>Manual installation on Windows, macOS or Linux</summary>

1. Download [idea-to-3d.zip](https://github.com/Pabitra-M/Idea-to-3d/releases/latest/download/idea-to-3d.zip) and extract it.
2. Copy the **idea-to-3d** folder into the user skills directory below. Create the directory if needed.
3. Check that the path ends in `idea-to-3d/SKILL.md`, with only one `idea-to-3d` folder.

| Platform | User skills directory |
| --- | --- |
| Windows | `%USERPROFILE%\.agents\skills\` |
| macOS and Linux | `~/.agents/skills/` |

For a single project, copy the skill into `.agents/skills/` at the project root. See the [Codex skills guide](https://developers.openai.com/codex/skills/) for discovery and installation details.

</details>

## Give it an idea

Start with a description, attach a reference if you have one, and include any dimensions that must be accurate. These are examples of requests you can make in Codex.

**A first product model**

```text
$idea-to-3d Design a folding phone stand for an 80 mm wide phone.
Keep the charging port accessible. Show it folded and open.
Give me the editable model, a GLB and a preview.
```

**A moving machine**

```text
$idea-to-3d Build a belt conveyor with two rollers, a motor and a guard.
Show the return path, rotate the rollers and let me hide the cover.
Check the clearances and give me an offline viewer and a parts list.
```

**Improve an existing design**

```text
$idea-to-3d Review the attached assembly. Preserve its footprint.
Find disconnected parts, test the moving joints and correct visible collisions.
Show the result and explain any checks you could not complete.
```

## What you get

Codex adapts the work to the request. The skill includes a [mechanical design guide](skills/idea-to-3d/references/mechanisms.md), a [ten-point review](skills/idea-to-3d/references/review.md) and a runnable [CadQuery and Three.js starter](skills/idea-to-3d/references/starter.md).

| Output | What it is for |
| --- | --- |
| Editable Python model | Change dimensions, part positions and motion parameters |
| STEP assembly and individual STEP parts | Inspect geometry in a CAD application |
| GLB model | Use named meshes in a 3D application or browser |
| Offline HTML viewer | Orbit, zoom, select parts, animate, hide covers and separate components |
| CSV and JSON | Inspect part dimensions and the results of selected clearance checks |

The starter demonstrates one reversible motion. More complex sequences need their own motion logic. **9/10 is a review target**, never a guaranteed result. The review covers the digital model. Physical loads, safety, tolerances and fabrication readiness require separate verification.

## Build the example from source

The example was tested with Python 3.11, CadQuery 2.8.0, trimesh 5.2.2 and Node.js 24 with npm. Run the following from a local clone of this repository, using a Python virtual environment for the dependencies.

```sh
python skills/idea-to-3d/scripts/new_project.py rail-demo
cd rail-demo
python -m pip install cadquery==2.8.0 trimesh==5.2.2 numpy
npm ci --no-audit --no-fund
python model.py
npm run viewer
```

Open **rail-demo/output/viewer.html**. Edit `rail-demo/model.py` and repeat the last two commands to see your changes. The starter creates a new folder and stops if that folder already exists.

The exporter reopens the STEP and GLB files and checks part names and dimensions in the GLB. The example samples four specified pairs for clearance. A successful run does not rule out collisions elsewhere or between samples.

## License

[MIT](LICENSE) © 2026 Pabitra-M. Keep the copyright and license notice when sharing copies or substantial portions. Third-party dependencies retain their own licenses.
