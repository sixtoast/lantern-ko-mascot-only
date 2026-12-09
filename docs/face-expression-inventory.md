# Lantern-ko — Face and Expression Asset Inventory

**Status:** Visual inventory only. This document does not assign a complete expression set or alter the source artwork.

## 1. Face base and hair assembly

| Asset | Observed role | Confidence |
|---|---|---|
| `IMG_2227.png` | Blank face/head base with ears | High |
| `IMG_2240.png` | Rear white bob mass | High |
| `IMG_2236.png` | Main front white bob section | High |
| `IMG_2237.png`, `IMG_2238.png` | Separate side hair locks | High |
| `IMG_2239.png` | Long curled top-hair detail; source export is rotated sideways | High; orientation correction belongs in a derived copy |
| `IMG_2233.png` | Dark-plum cat hood with cat-face motif | High |
| `IMG_2234.png`, `IMG_2235.png` | Separate hood ears with coral inner-ear artwork | High |

A sensible initial depth test is rear hair behind the face, face details above the face base, front hair and side locks above the face where they overlap, and hood/ears at the depth established by the actual neutral reference. Do not lock the hood's exact depth or the hair/hood overlap without checking the original assembled design.

## 2. Eye artwork

The following eye assets were visually inspected:

- `IMG_2200.png`, `IMG_2203.png`, `IMG_2223.png`: closely matching open-eye artwork.
- `IMG_2205.png`, `IMG_2225.png`, `IMG_2226.png`: another matching eye artwork variant, with a different orientation/shape.
- `IMG_2216.png`, `IMG_2218.png`: open-eye variants with visible small line detail above the eye.
- `IMG_2201.png`, `IMG_2219.png`, `IMG_2221.png`: narrowed/closed-looking eye artwork with upper lid detail.

These are visually similar groups, not yet confirmed as exact left/right pairs or a named expression atlas. Some files may be duplicates or alternate crops. Keep them separate until dimensions, alpha bounds and placement are compared.

## 3. Mouth artwork

- `IMG_2199.png`, `IMG_2204.png`, `IMG_2224.png`: thin curved mouth line.
- `IMG_2202.png`, `IMG_2222.png`: small filled/open curved mouth shape.

No complete mouth-to-eye expression combinations have been confirmed. Avoid naming these happy, sad, surprised, etc. without the creator's expression reference.

## 4. Fine facial line details

- `IMG_2206.png`–`IMG_2214.png` contain narrow line/eyelid/brow-like details.
- `IMG_2207.png`–`IMG_2209.png` were visually inspected as small curved horizontal details.
- Exact anatomical placement, side assignment and which eye state each line belongs to remain unresolved.

## 5. Cheek and small facial overlays

- `IMG_2229.png`–`IMG_2232.png` are blush/cheek shading overlays according to the initial visual inventory.
- `IMG_2215.png`, `IMG_2217.png`, `IMG_2220.png` are small pink facial overlays, but their exact role and pairings are not confirmed.

## 6. Expression-atlas validation

Before building named expression presets:

1. Compare each candidate eye asset's canvas dimensions and non-transparent bounds.
2. Group exact duplicates and near-duplicates without deleting source files.
3. Establish left/right eye placement using the neutral face reference.
4. Test each eye with each mouth candidate on a temporary face composite.
5. Identify whether fine line details are separate eyelids, brows or highlights.
6. Ask the creator to confirm any ambiguous expression meanings.

The resulting atlas should show each expression as a complete face preview and list its exact source file combination. Do not infer emotional labels from isolated eye or mouth crops alone.
