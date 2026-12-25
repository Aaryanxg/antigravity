# Autonomous Resource Hunt — Round 3 (Maps, Archival Footage, Design Automation & Resolve Scripting)

> **Purpose:** Free, open-source stack to replace expensive documentary map plugins (GEOlayers 3), design/thumbnail tools (Figma/Photoshop templates), and stock archive subscriptions — **all 10 GitHub repos live-verified via `api.github.com` on 2026-12-26.**

---

## 1. Documentary Map Animation Stack (Johnny Harris / Vox / Dhruv Rathee Style)

| Repository | Stars | License | Last Push | Role in Map Pipeline |
| :--- | :---: | :---: | :---: | :--- |
| [`CesiumGS/cesium`](https://github.com/CesiumGS/cesium) | 16,126 | Apache-2.0 | 2026-12-25 | 3D globe flythroughs, real terrain elevation, macro space→country zoom |
| [`maplibre/maplibre-gl-js`](https://github.com/maplibre/maplibre-gl-js) | 12,413 | Custom (BSD) | 2026-12-25 | Keyless hardware-accelerated vector map panning (no proprietary Mapbox bill!) |
| [`remotion-dev/skills`](https://github.com/remotion-dev/skills) | 10,240 | Unspecified | 2026-12-21 | Official Remotion agent skills incl. `remotion-maps` blueprints |
| [`topojson/topojson`](https://github.com/topojson/topojson) | 4,906 | Custom (ISC) | 2024-09-20 | Compact topology encoding for borders & land polygons |
| [`nvkelso/natural-earth-vector`](https://github.com/nvkelso/natural-earth-vector) | 2,328 | Public Domain | 2024-04-22 | Global public-domain vector borders, coastlines & bathymetry (3 scales) |
| [`d3/d3-geo`](https://github.com/d3/d3-geo) | 1,135 | Custom (BSD) | 2026-12-25 | Crisp SVG projections (`geoNaturalEarth1`, `geoOrthographic`) without Web Mercator distortion |

### Pipeline Flow
`Natural Earth` (data) → `TopoJSON` (compact borders) → `d3-geo` (projection) or `MapLibre` / `CesiumJS` (camera) → `Remotion` / `HyperFrames` (paper texture, dashed `strokeDashoffset` route lines, callouts) → `FFmpeg` (final mux + `-14 LUFS`).

---

## 2. Public Domain & Open-Access Archival Footage Vault (Documentaries)

| Archive | What's Inside | Rights / Caveat |
| :--- | :--- | :--- |
| **Internet Archive / Prelinger Archives** (`archive.org`) | 20th-century ephemeral ads, educational films, home movies, radio, historical texts | Check individual item Rights metadata (privacy/trademark) |
| **NASA Image & Video Library** (`images.nasa.gov`) | Rocket launches, Moon landings, Earth-from-space, astrophysics renders | Generally Public Domain — **don't imply NASA endorsement** |
| **Library of Congress** (`loc.gov`) | Primary source letters, maps, manuscripts, photos, early cinema | Verify per-item copyright for 20th-century photos & audio |
| **Smithsonian Open Access** (`si.edu`) | Millions of 2D/3D museum artifacts, science, tech & fine art | **CC0** — download/remix commercially without permission |

*Documentary discipline:* Always credit the originating archive cleanly (e.g., *"Footage courtesy of Prelinger Archives / Internet Archive"*) even when legally public domain.

---

## 3. Open-Source Graphic Design & Automated Thumbnail Pipeline

| Repository | Stars | License | Last Push | Best Role |
| :--- | :---: | :---: | :---: | :--- |
| [`penpot/penpot`](https://github.com/penpot/penpot) | 63,764 | MPL-2.0 | 2026-12-25 | Collaborative web design platform (Figma alternative) built on native SVG/CSS/HTML |
| [`lovell/sharp`](https://github.com/lovell/sharp) | 32,962 | Apache-2.0 | 2026-12-22 | Ultra-fast Node.js rasterizer/resizer (`libvips`) for SVG → PNG/WebP/AVIF |
| [`ImageMagick/ImageMagick`](https://github.com/ImageMagick/ImageMagick) | 18,155 | Apache-like | 2026-12-25 | Headless CLI image batching, compositing, resizing & format conversion |
| [`vercel/satori`](https://github.com/vercel/satori) | 14,327 | MPL-2.0 | 2026-12-18 | Converts HTML/CSS/JSX templates directly into crisp SVG thumbnails/social cards |

**Automated thumbnail stack:** Write 1 reusable template in **`Satori`** (dynamic title + badge + font) → rasterize to `1280×720` PNG/WebP via **`Sharp`** → verify against Module 7 rules (`168×94` squint test, grayscale luminance, bottom-right dead zone!).

---

## 4. DaVinci Resolve Scripting & Fusion Ecosystem (Quick Facts)
- **Resolve Python/Lua API:** Requires **DaVinci Resolve Studio** for external headless scripting (`RESOLVE_SCRIPT_API`, `RESOLVE_SCRIPT_LIB`, `PYTHONPATH` pointing to `fusionscript.dll`).
- **Reactor (Fusion):** Community package manager for Fusion macros, Fuses, scripts, and hotkeys (installed via Lua script in Fusion Console).

---

## Sources & Verification
- All 10 GitHub repositories verified live via `api.github.com` on 2026-12-26.
- Archival sources cross-checked via live web search (`archive.org`, `images.nasa.gov`, `loc.gov`, `si.edu`).
