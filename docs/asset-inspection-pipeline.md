# Asset Inspection Pipeline

The mascot asset repository now includes a reproducible, non-destructive contact-sheet generator.

## Run

The GitHub Actions workflow `.github/workflows/mascot-asset-sheets.yml` runs on changes to source assets or the generator, and can also be run manually with `workflow_dispatch`.

It:
1. Installs Pillow in a disposable GitHub-hosted runner.
2. Reads every PNG in `mascot-assets/` without modifying it.
3. Creates a labelled contact sheet with a checkerboard transparency preview.
4. Writes original pixel dimensions to a Markdown manifest.
5. Commits only generated inspection files under `derived-assets/contact-sheets/`.

## Outputs

- `derived-assets/contact-sheets/all-parts-contact-sheet.jpg`
- `derived-assets/contact-sheets/source-dimensions.md`

These outputs are for visual inspection and asset identification only. They are not a character composite and do not contain inferred rig transforms. The source PNGs and full-body reference remain unchanged.

## Next step

Use the generated sheet and source dimensions to identify matching component families, then create a measured assembly manifest. Do not invent pixel positions or claim that the character is assembled until a rendered overlay has been inspected against the reference.
