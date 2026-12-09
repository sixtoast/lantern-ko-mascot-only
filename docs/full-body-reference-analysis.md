# Lantern-ko — Full-Body Reference Analysis

**Reference:** `mascot-assets/FFD5239D-A706-4290-B3AC-A0350D98BBE2.jpeg`  
**Branch reviewed:** `main`  
**Purpose:** Use the supplied finished-character image as a visual guide for proportions, silhouette, costume placement and accessory relationships while assembling the separated artwork.

## 1. What the reference establishes

The image is a complete, front-facing chibi character illustration. It provides a clear overall design target for:

- The large head-to-body proportion and compact body silhouette.
- The dark-plum cat hood, two prominent ears and white bob framing the face.
- The amber eyes, small nose/mouth and warm facial expression.
- The bow and paw-print centre at the neck.
- The cream dress, dark collar and layered cape.
- The asymmetrical arm arrangement: the character's right hand (viewer-left) holds the lantern; the character's left arm (viewer-right) extends outwards.
- The paired dark-plum boots and their decorative cream/gold details.
- The lantern's scale and its position relative to the body.

This is now the primary full-character appearance reference for assembly checks. It supersedes the earlier situation in which the part map had no supplied full-body reference.

## 2. Important pose distinction

This illustration is **not a neutral rigging pose**. The arms are deliberately asymmetrical, one hand grips a lantern, the other arm extends outwards, and the cape spreads broadly to either side. The feet are close together and mostly forward-facing.

Use the reference for design proportions and the final silhouette. Do not force every separated limb into this pose and then label it a neutral bind pose. The rig still needs a separate, mechanically useful resting pose with relaxed limbs and enough joint overlap for animation.

## 3. Assembly landmarks

Use these visible landmarks when aligning the source pieces:

1. **Head centre:** align the face base beneath the hood; the face sits within the hood opening and is framed by the white bob.
2. **Hood and ears:** the hood forms the outer head silhouette. The ears rise above it and angle outward; preserve their individual shapes rather than making them symmetrical by force.
3. **Hair silhouette:** the back bob sits behind the head; side locks frame the cheeks; the main front section overlaps the forehead. The small top curl sits above the hood opening/top hair area in its intended upright orientation.
4. **Neck/bow junction:** the ruffled neckpiece, bow centre and separate ribbon tails cluster directly below the chin. Keep the bow centre above the tails.
5. **Torso and cape:** the dress is the central body garment. The rear/inside cape panel remains behind it; the top cape section remains above it. The cape's visible spread is broad and should not be mistaken for the dress hem.
6. **Arms:** the lantern-gripping arm bends down on the character's right (viewer-left). The opposite arm reaches down and out on the character's left (viewer-right). Confirm which supplied arm pieces match each side by silhouette and joint direction.
7. **Legs and boots:** the legs emerge below the dress hem, with the two boots close together. Match boot fronts and rear pieces by their trim and contours, not filename order.

These are visual alignment anchors, not pixel coordinates. Exact pivots and source-to-reference transforms remain unmeasured.

## 4. Lantern status

The reference confirms the intended lantern's overall appearance and placement: a warm glowing, cat-themed lantern hanging from the hand on the character's right side (viewer-left). The separate lantern body and internal components are still absent from the supplied rig-part inventory. Do not recreate or substitute lantern artwork as though it were an uploaded source part. Keep a placeholder attachment point at the grip until those components are supplied or separately commissioned.

## 5. What can now be resolved, and what cannot

**Now grounded by the reference:**
- Overall character silhouette and proportions.
- Which side holds the lantern and which arm extends outwards.
- Approximate costume, bow, hood, hair and boot placement relationships.
- The final visual target for a later composite review.

**Still requires source-piece alignment:**
- Exact left/right arm and leg asset assignments.
- Which candidate leg/boot sets form the pair visible in the reference.
- Exact shoulder, elbow, wrist, hip, knee and ankle pivots.
- Cape panel pivot locations and hidden overlap.
- Whether any source pieces require trimming, rotation or additional hidden joint coverage.

Do not infer exact source-piece pairings solely from this finished illustration. Confirm them by overlaying the transparent PNGs and checking contours, scale, and overlap.

## 6. Next production step

Create a **reference-aligned assembly preview** as a derived, non-destructive file. Start with the head, hood, hair, neckpiece, bow, dress and cape, then add the arm and leg candidates. Keep the supplied JPEG visible as a comparison layer. Record uncertain placements as provisional. Do not modify original artwork or call the result rig-ready until the overlaps and pivots have been checked.

## 7. Source preservation

- Keep the reference JPEG and all original transparent PNGs unchanged.
- Store composites, rotated variants and rig-prepared exports in a clearly separate derived-assets location.
- Preserve source filenames in the assembly notes so every placed part can be traced back to its original.
