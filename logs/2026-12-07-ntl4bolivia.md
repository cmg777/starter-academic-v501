# NTL4Bolivia — new Data entry (local, not committed)

Added a Data repository entry at `/data/ntl4bolivia/` with full Spanish and Japanese counterparts
(`content/{,es/,ja/}data/ntl4bolivia/`). `data_type: repository`, `region: bolivia`; both filter values already
exist, so no `_index.md` changed. No layout, config, CV or homepage change.

The post introduces NTL4Bolivia 2.2 (six night-light datasets for Bolivia's 343 municipalities: four annual,
1992–2024, and two monthly, April 1992–December 2024): the homepage dashboard, the six datasets (table linking each
dataset page), the evaluation's recommendation (levels and within-era growth: plain mean of the original datasets;
growth across the seam: none recommended), how to start (data page, Colab notebooks, learning pages, llms.txt / API /
MCP) and the project citation (APA + BibTeX, concept DOI 10.5281/zenodo.24919719), as on the project's home page.
Front matter: `doi:` (DOI button), `url_code` (GitHub) and links Website, Dictionary, GEE Apps, Quick Start (Colab).
The Spanish post links the project's Spanish site (`/ntl4bolivia/es/...`); the AI page and llms.txt exist in English
only and are marked "(en inglés)". Japanese uses 自治体 for municipality, as in the GDO-Bolivia post.

Thumbnail (revised the same day, on the owner's request for a designed thumbnail with a title, like the other Data
cards): a 2560×1440 WebP (q90, ~200 KB) composed in three layers.
- Data layer, real: the VIIRS-like 2024 raster of the project (`rasters/viirs-like/ntl_viirslike_bolivia_2024.tif`),
  log scale 0.06–5 nW/cm²/sr (stretched on 2026-12-08 from 0.12–30, on the owner's request for a brighter map) on an
  ember-to-white ramp kept gold for the mid values (colour t^1.4, opacity t^0.26) with a doubled bloom, masked to the 343 units, with the
  municipal, departmental and national boundaries from `datasets/_shared/boundaries/bolivia343.geojson`; x squeezed
  by cos(mid-latitude). City labels at their real coordinates (La Paz, Cochabamba, Santa Cruz, Sucre, Tarija,
  Trinidad).
- Background, AI: "flowing contours" (abstract teal topographic lines over navy, warmed by an amber glow at the lower
  right; replaced the "twilight limb" on 2026-12-08 at the owner's request for a more modern look), one of three
  candidates generated with the Codex CLI (`codex exec`, `image_generation` feature, ChatGPT login), 1672×941,
  upscaled; no text, map, stars or lights in it. The map carries a soft teal and amber halo (CSS drop-shadow). The
  post's credit line says the background is AI-made and holds no data.
- Text, HTML (Inter, the NTL4Bolivia site's font; headless Chrome at 1920×1080 × 4/3): eyebrow "OPEN DATA · EVERY
  MUNICIPALITY · CC BY 4.0", "NTL4Bolivia" with the amber 4 of the site logo, the project's name "The Subnational
  Nighttime Lights Atlas of Bolivia" ("Nighttime Lights" in the site's turquoise-to-gold gradient), "Yearly ·
  Monthly · Daily", and the map's source credit. No counts or date range (owner, 2026-12-08: the atlas will grow and
  the numbers would go stale). EN and JA share it; ES reads "DATOS ABIERTOS · CADA MUNICIPIO · CC BY 4.0", "Atlas
  Subnacional de Luces Nocturnas de Bolivia" and "Anual · Mensual · Diaria".

Name (2026-12-08, the owner's choice among suggested names): "NTL4Bolivia: The Subnational Nighttime Lights Atlas of
Bolivia". Post titles: EN that name; ES "NTL4Bolivia: Atlas Subnacional de Luces Nocturnas de Bolivia"; JA
"NTL4Bolivia：ボリビアのサブナショナル夜間光アトラス" (サブナショナル and アトラス as elsewhere on the site). The first
sentence of each post names the atlas; the APA and BibTeX citations carry the new title, as the NTL4Bolivia
repository does from the same day (its README, CITATION.cff, .zenodo.json, the six datasets' documents and the site's
citation). The Zenodo v2.2 record keeps the old title until it is edited on zenodo.org or a new release is made.

Validation (repeated after the rename: build, parity, titles in the three languages): Hugo 0.111.3 production build passed (existing `.Path` warning only); `scripts/i18n-parity.sh` 0
missing/stale/asset warnings (data 5/5); `scripts/audit-site.py` reports the same six legacy broken references under
`/post/python_dynamic_panel/referenceMaterials/`, none in the new entry, 0 broken anchors or language links.
53 unique external URLs: 52 return HTTP 200; doi.org/10.1093/ej/ueaf134 returns 403 to scripts (publisher bot
block; the DOI resolves in a browser). The list card and the page were checked at 1440 and 390 CSS px in EN/ES/JA:
new images load, no horizontal overflow.

Committed and pushed on 2026-12-08 with the rename.

Same day, second round (owner's request): the three posts present the atlas at three time scales (yearly: four
datasets 1992–2024; monthly: two datasets April 1992 – December 2024; daily: every night since 19 January 2012 in the
Black Marble Google Earth Engine app, a viewer and not one of the datasets) in the summary and the first paragraph,
with a new "Daily App (GEE)" button (ES "App diaria (GEE)" opening the app in Spanish; JA "日次アプリ（GEE）"). The CV
lists NTL4Bolivia first under Databases (`content/cv/main.tex`, recompiled to `static/media/CV.pdf`, 11 pages).

DS4Bolivia retired the same day (owner: the GeoDevelopment Observatory of Bolivia is its successor): its Data entry
removed in EN/ES/JA; `/data/ds4bolivia/` and `/projects/ds4bolivia/` (and the `/es/`, `/ja/` forms) redirect to
`/data/gdo-bolivia/` through aliases on the GDO-Bolivia entry; the GeoExplorer Bolivia web-app card links GDO-Bolivia
instead; its CV line removed (CV.pdf rebuilt). The python_ml_random_forest tutorial still reads its data from the
DS4Bolivia GitHub repository (code, not a link to the entry) and was left as is.
The CV then gained a line for the GeoDevelopment Observatory of Bolivia under Databases, after NTL4Bolivia (owner's
approval, 2026-12-08), so the successor is listed where DS4Bolivia was.

Thumbnail background, third round (2026-12-08): the owner disliked the contour "waves" and asked for constellations
or tessellations. Compared three AI backgrounds from Codex (constellation network, crystal tessellation, geodesic
star map) with four drawn by a script (low-poly tessellation, hexagons, constellations, and a tessellation with
constellations traced along its edges). Chosen: the last, drawn as SVG (Delaunay mesh of navy and indigo facets lit
toward the map, faint edges, a cool-white starfield, nine constellations of 3-6 edges kept clear of the title), so it
is sharp at 2560x1440 with no upscaling. Stars are cool white and blue, never amber, so none reads as a city light;
the map keeps its soft teal halo. Credit lines now say the background was drawn by a script and holds no data.

Owner's choice, the same day: Codex's "constellation network" (cool teal and white stars joined by thin lines over a
faint nebula, 1672x941; Lanczos-upscaled to 2560x1440 with a mild unsharp mask; no warm or amber pixels in it, so no
star reads as a city light). It replaced the script-drawn tessellation; the map keeps its soft halo. Credit lines say
the background was generated with AI and holds no data.

