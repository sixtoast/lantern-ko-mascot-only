# Copy full mascot from animenexus-lan15

If this extract is missing files, run on a machine with repo access:

```bash
git clone https://github.com/sixtoast/animenexus-lan15.git
cd animenexus-lan15

# Pure mascot folders only — not taste/oracle tools
cp -a lib/mascot ../lantern-ko-mascot-only/lib/
cp -a components/mascot ../lantern-ko-mascot-only/components/
mkdir -p ../lantern-ko-mascot-only/docs ../lantern-ko-mascot-only/public/mascot
cp docs/CHARACTER_DESIGN.md docs/INTEGRATION.md ../lantern-ko-mascot-only/docs/ 2>/dev/null || true

cd ../lantern-ko-mascot-only
# verify
ls lib/mascot | head
ls components/mascot | head
grep -E 'three|@react-three' package.json || echo 'add peer deps from package.json'
```

## What is NOT the mascot

These belong to the recommendation / tools app, not Lantern-ko:

- `AnimeGrid`, `TasteClient`, `OracleClient`, `WatchlistClient`
- `SessionTools`, `RadarClient`, fusion/compare/challenge/fanzone

If you only see those, you opened the wrong tree or a partial deploy of the site without `lib/mascot` + `components/mascot`.

## Expected peer deps

```json
{
  "three": ">=0.160",
  "@react-three/fiber": ">=8",
  "@react-three/drei": ">=9",
  "zustand": ">=4"
}
```
