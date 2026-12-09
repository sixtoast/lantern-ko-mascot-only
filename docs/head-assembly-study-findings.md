# Head assembly study: first measured pass

## Output

The GitHub Actions artifact includes:
- `head-assembly-alignment-study.jpg`: original full-body reference beside the provisional head-layer study.
- `head-assembly-provisional.png`: transparent provisional head assembly.
- all existing contact sheets and geometry data.

## What is confirmed

- The selected clockwise-derived `IMG_2239` orientation places the curl loop above the crown and its tapered end towards the hair. The original source PNG is unchanged.
- The main hood, face base, front bob and rear bob can be layered into a coherent head silhouette.
- Candidate open eyes `IMG_2198.png` and `IMG_2200.png`, and mouth `IMG_2202.png`, can be tested on the face base. Their exact expression pairing is not yet confirmed.

## What is not yet production-ready

The provisional study is visibly not a faithful match to the reference:
- the curl currently extends too far down the forehead;
- the fringe and eye overlap differs from the reference;
- the face/eye/mouth vertical spacing still needs correction;
- the hood and hair edge contours are only approximate;
- the separate side locks have been excluded from this pass because their placement is not established.

The target boxes in `scripts/build_head_alignment_study.py` are manual estimates, not extracted rig pivots or final coordinates. Do not use them as production transforms.

## Next refinement

1. Shorten and reposition the derived curl so it stays above the hood's crown.
2. Test facial features beneath the fringe, with eye positions compared directly against the reference.
3. Compare the hood and hair silhouettes at the same scale and adjust only derived copies.
4. Add side locks only after their overlap and attachment are verified.
5. Once the head is stable, proceed to the confirmed cape/dress stack and body assembly.

All source assets remain unchanged. This study is a diagnostic milestone, not a completed mascot composite.
