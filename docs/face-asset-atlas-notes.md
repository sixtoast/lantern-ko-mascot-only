# Lantern-ko face asset atlas notes

This is a visual inventory of the face-detail contact sheet. It deliberately records visible shape families rather than assigning unsupported emotion names or exact left/right pairs.

## Eye artwork

| Assets | Visible form | Confidence |
|---|---|---|
| `IMG_2198.png`, `IMG_2200.png` | Open amber eyes with dark upper lashes; differing shape/scale | High for open-eye family; pairing unconfirmed |
| `IMG_2203.png`, `IMG_2205.png` | Open amber eye artwork with fuller visible iris | High for open-eye family; pairing unconfirmed |
| `IMG_2216.png`, `IMG_2218.png`, `IMG_2223.png`, `IMG_2225.png`, `IMG_2226.png` | Additional open-eye artwork, including variants with different upper-lid/iris treatment | High for open-eye family; exact variants unassigned |
| `IMG_2201.png`, `IMG_2219.png`, `IMG_2221.png` | Narrowed or partially closed eye forms | High for narrowed/closed family; exact state and pairing unconfirmed |

The images are separate source assets, not necessarily a matched left/right pair. Some may be alternate renderings of one eye, and others may be intended for opposite sides. Native-size overlay testing is required before naming them as left or right.

## Mouth artwork

| Assets | Visible form |
|---|---|
| `IMG_2199.png`, `IMG_2204.png`, `IMG_2224.png` | Small thin curved mouth marks |
| `IMG_2202.png`, `IMG_2222.png` | Small open curved mouth marks |
| `IMG_2217.png`, `IMG_2220.png` | Larger open mouth shapes |

The contact sheet supports grouping by shape only. Do not assign exact phoneme, emotion, or expression labels yet.

## Fine facial marks and overlays

- `IMG_2206.png`–`IMG_2214.png`: thin curved line assets, visually consistent with brow/eyelid/facial-line details. Their exact use and pairing remain unconfirmed.
- `IMG_2215.png`: small pink oval overlay. Its precise placement and function have not been confirmed.
- `IMG_2229.png`–`IMG_2232.png`: separate cheek/blush overlays, already inventoried in the broader asset notes.

## Next validation pass

1. Load candidate eye pairs at native pixel size on the face base `IMG_2227.png`.
2. Compare their scale, orientation and baseline against the full-body reference.
3. Test the mouth variants under the same eye arrangement.
4. Only then define named expression presets and left/right pairings.

No source asset has been modified. Any trial composites must be saved under a derived preview path.
