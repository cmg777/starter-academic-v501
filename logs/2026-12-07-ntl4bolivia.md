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
- Background, AI: "twilight limb" (dark Earth disk with a teal rim and a gold dawn tint), one of three candidates
  generated with the Codex CLI (`codex exec`, `image_generation` feature, ChatGPT login), 1672×941, upscaled; no
  text, map or lights in it. The post's credit line says the background is AI-made and holds no data.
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
