# Limb contact-sheet review: second pass

This review is based on the generated hand/arm and leg/boot contact sheets, not filenames alone. It refines the earlier provisional notes without asserting unverified joint pairings.

## Hand and arm components

### Clearly identifiable standalone hand poses
- `IMG_2259.png`: gripping hand wrapped around a lantern handle. This is confirmed by the user's clarification and is the lantern-side hand.
- `IMG_2260.png`: open hand with fingers spread.
- `IMG_2261.png`: raised index-finger/pointing hand.
- `IMG_2262.png`: closed fist.
- `IMG_2263.png`: second open hand with fingers spread; differs visibly from `IMG_2260.png`.

These five are hand-pose assets. They should not be treated as arm segments.

### Separate cuff/forearm/hand-end pieces
- `IMG_2283.png`, `IMG_2285.png`, `IMG_2287.png`, `IMG_2289.png`, `IMG_2291.png`, `IMG_2293.png` show pale rounded forms with a dark-plum triangular or angled end. The sheet suggests a family of hand/arm-end or sleeve-connection pieces, but does not prove which end attaches to a forearm or whether these are alternate hand shapes.
- `IMG_2284.png`, `IMG_2288.png`, `IMG_2292.png`, `IMG_2294.png` show a dark-plum cuff with coral scalloped trim and a pale rounded segment extending from it.
- `IMG_2286.png` and `IMG_2290.png` show longer bent/angled pale segments with the same cuff and coral trim.

The repeated cuff/ruffle design is clear. The precise arm hierarchy, side, and matching pairs are not. Do not construct a shoulder-elbow-wrist chain from these images without testing the contact edges and checking the reference pose.

## Leg and boot components

All of the leg/boot pieces shown in this sheet are 208 × 208 source canvases, but their visible silhouettes differ.

| Candidate family | Skin/trim | Dark-plum piece | Boot artwork | What is visible |
|---|---|---|---|---|
| A | `2264` | `2265` | `2266` | Upright skin/trim, narrow dark piece, front-facing decorated boot |
| B | `2267` | `2270` | `2268` | Angled skin/trim, tapered dark piece, angled decorated boot |
| C | `2271` | `2272` | `2273` | Upright skin/trim, narrow dark piece, side-view decorated boot |
| D | `2274` | `2275` | `2276` | Second upright skin/trim and dark piece, front-facing decorated boot |
| E | `2277` | `2278` | `2279` | Angled skin/trim, tapered dark piece, angled decorated boot |
| F | `2280` | `2281` | `2282` | Upright skin/trim, shaped dark piece, side-view decorated boot |

The skin/trim artwork visibly has a gold band at the transition to the dark-plum section. The dark-plum pieces look like separate rear/inner boot or leg overlays, while the third asset in each family is a complete decorated boot illustration. The contact sheet alone cannot prove that the three images are intended to be stacked in the listed order, or that A+D are a left/right pair.

The full-body reference has two close-set boots viewed from the front. Families A and D remain candidates for testing, not a confirmed pair. Use the reference's silhouette and scale to decide after a transparent overlay test.

## IMG_2239 orientation

The generated comparison displays:
- source export (horizontal),
- 90° clockwise (curl at top, tapered end toward bottom),
- 90° counter-clockwise (tapered end toward top, curl at bottom).

Both rotations preserve the source artwork. The full-body reference resolves the broad orientation: the curl rises above the crown, with the curled loop at the top and the tapered strand descending towards the hair. This matches the 90° clockwise preview. Treat clockwise as the selected orientation for a derived assembly copy; keep the source export unchanged. The precise attachment point still needs pixel-alignment testing. Never overwrite `mascot-assets/IMG_2239.png`.

## Safe next operation

The next useful deliverable is a transparent head/clothing assembly test using source canvases and explicit, documented offsets. Until the full-body reference and each component can be compared in one coordinate system, no exact pixel offsets or final limb pairings should be claimed.
