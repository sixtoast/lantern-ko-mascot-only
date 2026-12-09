# Lantern-ko — Reference Alignment Findings

**Reference:** `mascot-assets/FFD5239D-A706-4290-B3AC-A0350D98BBE2.jpeg`  
**Reviewed source parts:** head, hair, hood, cape, dress, lantern grip, arm/hand variants and all six candidate leg/boot groups.  
**Status:** Visual inspection only. No source artwork has been moved, edited or overwritten.

## 1. Head and clothing landmarks verified against the reference

The source shapes are consistent with the reference's overall design:

- `IMG_2227.png` is the blank face base and should sit inside the hood opening.
- `IMG_2233.png` is the outer hood shell; its large open lower area frames the face/hair.
- `IMG_2240.png` is the rear bob and belongs behind the head.
- `IMG_2242.png` is the broad inner/back cape panel. Its cream surface and paw motifs correspond to the interior cape visible behind the character.
- `IMG_2243.png` contains two separate dark-plum outer cape panels. These sit above the dress and create the side drape.
- `IMG_2250.png` is the central dress body.
- `IMG_2259.png` is the lantern-handle grip, matching the character's right hand (viewer-left) in the reference.

The confirmed cape order remains: back/inside cape (`2242`) → dress (`2250`) → top/outer cape (`2243`).

## 2. Leg/boot candidates

Comparing the six candidate groups with the reference's two close-set, forward-facing boots:

| Candidate | Parts | Visual construction | Reference suitability |
|---|---|---|---|
| A | `2264 + 2265 + 2266` | Upright skin/trim section, rear boot section, front-facing decorated boot | Strong neutral-pair candidate |
| B | `2267 + 2270 + 2268` | Angled leg and side-view boot | More likely alternate/turned pose |
| C | `2271 + 2272 + 2273` | Upright leg and side-view boot | Possible alternate angle |
| D | `2274 + 2275 + 2276` | Upright skin/trim section, rear boot section, front-facing decorated boot | Strong neutral-pair candidate |
| E | `2277 + 2278 + 2279` | Angled leg and side-view boot | More likely alternate/turned pose |
| F | `2280 + 2281 + 2282` | Upright leg and side-view boot | Possible alternate angle |

**Provisional conclusion:** A and D are the strongest candidate pair for the reference's front-facing standing boots. This is not yet a confirmed left/right assignment. Their relative scale, mirrored orientation and hidden overlaps must be checked in a composite before locking them into the rig.

## 3. Arm and hand observations

- `IMG_2259.png` is the dedicated lantern-grip hand. The reference places it on the character's right side (viewer-left).
- `IMG_2260.png` and `IMG_2263.png` are open-hand variants and are the most plausible candidates for the outward-facing hand on the character's left side (viewer-right).
- `IMG_2261.png` is a pointing-hand pose.
- `IMG_2262.png` is a closed/fist-like hand pose.
- `IMG_2284.png`, `IMG_2288.png`, `IMG_2292.png` and `IMG_2294.png` visibly include the dark-plum cuff with coral scalloped trim and a pale sleeve/arm section. Treat these as cuffed sleeve/arm variants pending exact assembly.
- `IMG_2286.png` and `IMG_2290.png` are bent/angled cuffed sleeve/arm variants.
- `IMG_2283.png`, `IMG_2285.png`, `IMG_2287.png`, `IMG_2289.png`, `IMG_2291.png` and `IMG_2293.png` are pale hand/arm-shaped pieces with dark-plum material at one end. Their exact joint role and pairing remain unresolved.

The full-body reference shows one bent lantern arm and one extended arm. It does not show the joints clearly enough to prove which separated arm pieces form each complete limb. Keep the arm assembly provisional.

## 4. What this inspection does not prove

This visual pass does not establish:
- exact x/y placement, scale or rotation of any source PNG;
- left/right assignment of candidate leg groups A and D;
- exact hand variant for the extended arm;
- exact shoulder/elbow/wrist pivots or hidden overlap;
- whether the reference was drawn at exactly the same scale and proportions as every separated export.

No source image has been altered. Do not treat the provisional findings as final rig metadata.

## 5. Next action

Build a derived assembly sheet with:
1. a reference image layer;
2. a front-facing body assembly using candidate leg groups A and D;
3. the head, hood, hair, neckpiece, bow, dress and confirmed cape stack;
4. two arm alternatives, including the lantern grip on viewer-left and open-hand options on viewer-right;
5. labelled pivot markers and provisional/confirmed status.

The assembly sheet should preserve each original PNG as an independent layer and record any transforms. If the exact transparent source files cannot be assembled programmatically in the current environment, do not fake a composite; continue with documented alignment findings until the source files can be processed.
