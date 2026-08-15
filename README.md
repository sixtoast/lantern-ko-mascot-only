# Lantern-ko — mascot only

3D chibi companion from **[animenexus-lan15](https://github.com/sixtoast/animenexus-lan15)**.

> **Important:** Full source is still maintained in `animenexus-lan15` under:
> - `lib/mascot/`
> - `components/mascot/`
>
> This repo is the handoff / extract. If a folder is incomplete, copy from the main repo (see `COPY_FROM_MAIN.md`).

## Peer dependencies (required)

```bash
npm i three @react-three/fiber @react-three/drei zustand next react react-dom
```

These are **not** the taste/oracle/radar app — that is a different surface. Mascot code never lives next to `AnimeGrid` / `OracleClient` unless you mount both in one layout.

## Where the mascot is (main repo)

| Path | Role |
|------|------|
| `lib/mascot/store.ts` | Zustand brain |
| `lib/mascot/director.ts` | Intention AI |
| `components/mascot/LanternKoMeshV2.tsx` | Procedural mesh |
| `components/mascot/GltfCompanion.tsx` | Optional GLB |
| `components/mascot/LiveTerrain.tsx` | On-page stage |
| `components/mascot/Actor.tsx` | Live character host |
| `components/mascot/MascotHost.tsx` | **App entry** |

## Mount

```tsx
import { MascotHost } from "@/components/mascot/MascotHost";

// root layout
<>
  {children}
  <MascotHost />
</>
```

## Optional GLB

`public/mascot/companion.glb` with nodes `Head` + `Tip`.
