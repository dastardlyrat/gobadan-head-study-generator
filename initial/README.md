# Gobadan forensic head studies

**Original artwork and Gobadan character design by Maufus.** The forensic records and generic head studies were developed with AI assistance from Maufus's drawings.

Each forensic JSON includes the metadata-stripped JPEG bytes where included, the full decoded RGB raster, and a lossless head crop with source coordinates, approximate landmarks, observations, and uncertainties. Crops retain drawing marks and white paper. The half-orc is a comparator. The progressive JSON accumulates constraints across the Gobadan drawings and links each feature to its evidence.

Run `python3 restore.py forensic/enraged.json jpeg restored.jpg` to recover the sanitized JPEG. Use `head head.png` or `rgb raster.rgb` in place of `jpeg restored.jpg` for the head PNG or the raw raster. The JSON records raster dimensions and interleaving.

The original_jpeg field name is retained for decoder compatibility. See the top-level audit for the text-bearing scan.
