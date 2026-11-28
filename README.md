# Gobadan Head Study Generator

Original artwork and Gobadan character design by **Maufus**. The generic heads and forensic studies were developed with AI assistance from the source drawings.

| Three-quarter study | Near-frontal study |
| --- | --- |
| ![Gobadan with swept ears and a projecting brow](generic-heads/gobadan-2.png) | ![Gobadan with heavy eyelids and folded cheeks](generic-heads/gobadan-1.png) |

The forensic studies record source coordinates, observations, and uncertainties. A progressive JSON description collects shared features and variants for composing new Gobadan heads.

## Start here

1. On this GitHub page, select **Code → Download ZIP**.
2. Upload the ZIP as-is to an LLM chat that can read ZIP attachments.
3. Paste this prompt:

> Open the attached Gobadan Head Study Generator archive. Read the README and progressive Gobadan description, then look at the two reference illustrations if you can view them. Ask me which head angle, expression, and drawing style I want. Use my answers to create a new Gobadan head if you can generate images. Otherwise, give me a ready-to-paste image-generation prompt. Use Maufus’s original Gobadan designs as the source reference. Keep details the studies leave unresolved open unless I choose them. Tell me if you cannot open the archive or view its images.

4. Answer the questions and review the result. To refine it, ask for one change at a time, such as “keep the head angle and brow, but make the mouth less open.”

If your chat cannot open ZIPs, unzip it and upload the README, `continuation/generic_gobadan_progressive.json`, and the two PNGs from `generic-heads/`.

## Technical reference

### Compose a new head

1. Pick the three-quarter or near-frontal illustration above as a pose reference.
2. Open the [progressive Gobadan description](continuation/generic_gobadan_progressive.json). Use stages 1–2 for silhouette and facial structure, stage 3 for expression and equipment, and stage 4 for rendering. Stage 5 adds variants and comparators.
3. Follow the evidence IDs into the [initial studies](initial/README.md) or [continuation](continuation/README.md). Treat unresolved features such as rear anatomy and default skin color as open design choices.
4. Sketch the head or use the constraints as a brief in an image-generation tool. Example brief: “Draw a near-frontal Gobadan with lateral pointed ears, a projecting brow, narrow eyes, and an irregular jaw. Render it in monochrome ink with cross-hatching.”

### Restore a study image

Choose **Code → Download ZIP**, extract it, and open a terminal in the extracted folder. With Python 3 installed, run:

```sh
python3 initial/restore.py initial/forensic/enraged.json head enraged-head.png
```

Open `enraged-head.png` to see the head crop. Replace `head enraged-head.png` with `jpeg enraged.jpg` for the sanitized full drawing, or `rgb enraged.rgb` for raw pixels. The JSON records the raw raster dimensions and interleaving. The decoder checks payload length and SHA-256 before writing. The text-bearing scan has notes and coordinates only.

## Study files

- [Initial studies](initial/README.md) and [continuation](continuation/README.md)
- [Progressive Gobadan description](continuation/generic_gobadan_progressive.json)
- [Sanitization audit](AUDIT.txt). One scan with faint unrelated page text is represented by notes and coordinates.
