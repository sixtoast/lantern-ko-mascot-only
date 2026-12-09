# Lantern-ko — Provisional Rig Blueprint

**Status:** Structural plan only. No source artwork has been modified and no pivot coordinates are approved yet.

This blueprint converts the inspected asset inventory into a practical 2D puppet structure. It deliberately separates confirmed layer relationships from placement hypotheses.

## 1. Confirmed construction constraints

- Preserve all source PNGs in `mascot-assets/` unchanged.
- Keep derived rotations, clean-ups, composites and rig exports in a separate derived-assets directory.
- Cape/dress order is fixed by creator clarification: **back/inside cape (`IMG_2242.png`) → dress (`IMG_2250.png`) → top cape panels (`IMG_2243.png`)**.
- `IMG_2259.png` is the hand gripping the lantern handle. The lantern prop itself is not yet available.
- `IMG_2239.png` is the top-hair curl; its sideways export orientation must be corrected only in a derived copy.
- Bow ribbons are separate: left `IMG_2246.png`, right `IMG_2247.png`. The bow centre/main bow artwork is `IMG_2245.png`.

## 2. Provisional node hierarchy

The following is a recommended rig hierarchy, not a claim that every listed source file is already a clean skeletal segment.

```text
Lantern-ko
├── Root
│   ├── Body
│   │   ├── BackCape
│   │   ├── Dress
│   │   ├── TopCape_Left
│   │   ├── TopCape_Right
│   │   ├── Collar
│   │   └── Bow
│   ├── HeadPivot
│   │   ├── BackHair
│   │   ├── FaceBase
│   │   │   ├── Eyes
│   │   │   ├── EyeLineDetails
│   │   │   ├── Mouth
│   │   │   └── Blush
│   │   ├── FrontHair
│   │   ├── SideLocks
│   │   ├── TopCurl
│   │   ├── CatHood
│   │   └── HoodEars
│   ├── NearArm
│   │   ├── UpperSleeve
│   │   ├── ForearmOrPosePiece
│   │   └── HandPose
│   ├── FarArm
│   │   ├── UpperSleeve
│   │   ├── ForearmOrPosePiece
│   │   └── HandPose
│   ├── NearLeg
│   │   ├── LegSection
│   │   ├── RearBoot
│   │   └── BootFront
│   └── FarLeg
│       ├── LegSection
│       ├── RearBoot
│       └── BootFront
└── LanternProp (pending assets)
```

The names Near/Far are intentional placeholders. Do not convert them to left/right until the neutral front-facing composite confirms screen-side assignment.

## 3. Pivot placement rules

Use these as placement targets when the artwork is aligned. They are not pixel coordinates.

| Pivot | Target location | Validation requirement |
|---|---|---|
| Root | Ground/contact centre between feet | Character stays planted during body motion |
| Body | Upper torso / chest centre | Torso rotation does not expose gaps at neck or waist |
| Head | Neck centre, just above collar | Head turns without separating from collar |
| Shoulder | Sleeve cap / shoulder seam | Arm rotation does not reveal an empty shoulder |
| Elbow | Natural bend in the arm pose | Bent and extended pose variants meet cleanly |
| Wrist | Cuff opening | Hand swaps do not expose skin gaps |
| Hip | Leg attachment hidden behind skirt | Leg swing does not reveal missing torso pixels |
| Knee | Only if the source leg is genuinely segmented there | Do not invent a knee cut if the artwork is a single pose piece |
| Ankle | Boot opening / leg-to-boot join | Boot remains attached through leg movement |

## 4. Occlusion and deformation tests

Every candidate pose must pass these checks before it is marked rig-ready:

1. **Neutral overlap:** no transparent gaps at shoulder, wrist, waist, hip or ankle.
2. **Small rotation:** rotate each limb a few degrees in both directions; check for exposed cut edges.
3. **Extreme pose:** test the intended maximum movement, not just the neutral pose.
4. **Silhouette:** preserve the original outline and avoid stretching decorative details.
5. **Depth:** far-side limbs sit behind the torso; near-side limbs sit in front, once side assignment is confirmed.
6. **Cape clearance:** cape panels should not cut through the skirt or legs during a small body turn.

If a part fails, prefer a hidden overlap patch or a better cut boundary in a derived asset. Do not stretch the artwork excessively to conceal a structural gap.

## 5. Current blockers to a validated neutral composite

- No complete assembled character reference has been identified in the repository. `IMG_2198.jpeg` is an eye reference, not a full-body guide.
- The six leg/boot triplets are visually plausible groupings, but their pairing into the two legs is not confirmed.
- Arm and sleeve files appear to be alternate pose cut-outs; exact side and joint assignments remain unconfirmed.
- The lantern prop body and light/glass pieces are absent.

## 6. Next production step

Create a neutral assembly sheet from the source artwork using a known full-character reference or creator-approved placement. Record each part's transform (position, scale, rotation), depth index and pivot in a manifest. Once the neutral assembly is approved, derive animation poses and export the rig.

**Do not call the puppet production-ready until the neutral composite and overlap tests have been visually approved.**
