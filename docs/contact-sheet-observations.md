# Lantern-ko visual inspection findings

This document records observations from the generated, labelled contact sheets. It distinguishes visible evidence from assembly assumptions.

## Head and expression assets

- `IMG_2227.png` is the blank face/head base.
- `IMG_2233.png` is the dark-plum cat hood; `IMG_2234.png` and `IMG_2235.png` are the separate hood ears.
- `IMG_2236.png` is the main front bob section; `IMG_2237.png` and `IMG_2238.png` are separate side locks; `IMG_2240.png` is the rear bob section.
- `IMG_2239.png` is the loose curled hair accent. Its source artwork is sideways in the export. Any orientation test must be a derived preview; do not alter the source file.
- Eye artwork is not a single uniform set: the sheet shows open eye variants, narrow/closed eye variants and separate fine line details. The exact pairings and which assets are intended as left/right counterparts are not yet confirmed.
- Mouth artwork includes several small line-mouth and open-mouth variants. Do not assign expression names or pairings until the assets are overlaid at native scale.
- `IMG_2229.png`–`IMG_2232.png` are blush/cheek overlays.

## Clothing and accessory layers

The previously confirmed cape/dress stack remains:
1. `IMG_2242.png`: inner/back cape, behind the dress.
2. `IMG_2250.png`: dress.
3. `IMG_2243.png`: top/outer cape, above the dress.

Other visible pieces:
- `IMG_2244.png`: dark-plum ruffled collar/neckpiece.
- `IMG_2245.png`: bow with paw-print centre.
- `IMG_2246.png` and `IMG_2247.png`: separate left and right bow ribbons.

## Hands and arms

- `IMG_2259.png` is the confirmed hand gripping the lantern handle.
- `IMG_2260.png` and `IMG_2263.png` are open/splayed hand poses; `IMG_2261.png` is a pointing pose; `IMG_2262.png` is a closed fist pose. The contact sheet does not establish which side each belongs to.
- `IMG_2283.png`, `IMG_2285.png`, `IMG_2287.png`, `IMG_2289.png`, `IMG_2291.png` and `IMG_2293.png` are pale hand/arm-shaped components with dark-plum end sections. Their exact joint role and side remain unconfirmed.
- `IMG_2284.png`, `IMG_2288.png`, `IMG_2292.png` and `IMG_2294.png` show a dark-plum cuff with coral ruffle and a short exposed skin end.
- `IMG_2286.png` and `IMG_2290.png` are bent/angled forearm-like components with the same cuff and ruffle treatment.
- These families look like pose or limb variants, not a proven set of independent upper-arm/forearm/hand joints. A rig hierarchy must not be inferred from filenames alone.

## Legs and boots

All inspected leg/boot PNGs use 208 × 208 source canvases. The contact sheet reveals repeated visual families:
- `2264–2266`: upright skin/trim section, dark rear boot section, decorated upright boot.
- `2267–2268` with `2270`: angled skin/trim section, dark rear boot section, angled decorated boot.
- `2271–2273`: upright skin/trim section, dark rear boot section, side-view decorated boot.
- `2274–2276`: second upright family.
- `2277–2279`: second angled family.
- `2280–2282`: further upright/side-view family.

These are candidate triplets based on matching visible silhouettes and styling. They are not yet verified as exact left/right pairs or as parts that can be layered without adjustment. In particular, the full-body reference's close-set boots should guide selection, not force a pairing.

## Geometry data and limitations

The pipeline now exports `asset-geometry.csv`, containing each PNG's original canvas dimensions and visible-alpha bounding box (alpha threshold greater than 8). This helps distinguish transparent padding from actual artwork and supports measured placement.

A common 208 × 208 canvas is useful evidence of a shared export template, but it does not prove that all components share the same pivot, scale, or alignment. Do not resize, crop, rotate or overwrite source artwork. Any transform trial belongs in a separate derived preview and must be checked against the full-body reference.
