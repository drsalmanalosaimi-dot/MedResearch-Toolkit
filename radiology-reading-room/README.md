# Reading Room Radiology

An interactive radiology course built on real patient images.

**Live artifact:** https://claude.ai/artifact/PyFAto53FxL9hHwrgy2SRT (private; share it from the page's Share menu)

## Learning path
1. **Foundations**: X-ray densities and the silhouette sign, CT Hounsfield units and windows, MRI sequences (T1/T2/FLAIR/DWI), ultrasound language, systematic chest X-ray reading, CT head.
2. **Anatomy atlas**: hover over any structure on a real chest X-ray, brain MRI (axial + sagittal) or CT abdomen to see what it does, its blood supply, and how disease there presents. Includes an ACA/MCA/PCA vascular-territory layer and "identify the highlight" drills.
3. **Divisions**: what each radiology subspecialty covers, plus a "best first imaging test" drill.
4. **Real cases**: 24 common conditions (chest, neuro, abdomen/GU, MSK). Each case has 3 MCQs; the abnormality is outlined in amber after the first answer.

Everything is multiple choice. Keys: 1–5 pick, Enter submit/next, 0 = I don't know, B = bookmark, H = highlight, L = outlines, T = territories. Wrong answers collect in **Missed**.

## Layout
3 columns from 1600 px, 4 columns (nav | viewer | teaching card | quiz) from 2300 px for ultrawide monitors, single column on phones.

## Sources
- Normal anatomy images: Wikimedia Commons (CC0 / free licences).
- Case images: open-access case reports via NIH Open-i; each case links to its PMC article (`annotations/sources.json`).
Images are used for non-commercial teaching with attribution.

## Rebuild
`build/*.py` hold the teaching content; `annotations/*.json` hold region coordinates (percent of image width/height). Run `build/build.py` from a working folder containing `ann/`, `w/src.json` and `site/img/` to regenerate `site/content.json`.
