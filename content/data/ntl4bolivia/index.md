---
data_type: repository
region: bolivia
date: "2026-12-07T00:00:00Z"
external_link: ""
image:
  caption: ""
  focal_point: Center
summary: Night lights for Bolivia's 343 municipalities at three time scales, yearly (1992–2024) and monthly (from April 1992) in six datasets and daily (since 2012) in a Google Earth Engine app, with an interactive dashboard, a data dictionary and a guide to which measure suits which question.
tags:
- spatial
- regional
- python
title: "NTL4Bolivia: The Subnational Nighttime Lights Atlas of Bolivia"
doi: "10.5281/zenodo.24919719"
links:
  - name: "Website"
    url: "https://quarcs-lab.github.io/ntl4bolivia/"
    icon_pack: ai
    icon: open-data
  - name: "Dictionary"
    url: "https://quarcs-lab.github.io/ntl4bolivia/dictionary/"
    icon_pack: fas
    icon: book
  - name: "GEE Apps"
    url: "https://quarcs-lab.github.io/ntl4bolivia/gee-apps/"
    icon_pack: fas
    icon: globe-americas
  - name: "Daily App (GEE)"
    url: "https://carlos-mendez.projects.earthengine.app/view/ntl4bolivia-black-marble-daily"
    icon_pack: fas
    icon: moon
  - name: "Quick Start (Colab)"
    url: "https://colab.research.google.com/github/quarcs-lab/ntl4bolivia/blob/main/notebooks/01_quickstart_python.ipynb"
    icon_pack: fab
    icon: google
url_code: "https://github.com/quarcs-lab/ntl4bolivia"
url_pdf: ""
url_slides: ""
url_video: ""
---

**NTL4Bolivia**, the Subnational Nighttime Lights Atlas of Bolivia, puts the night lights of Bolivia's 343 municipalities and indigenous territories within easy reach of researchers and analysts, at three time scales:

- **Yearly:** four datasets, every year from 1992 to 2024.
- **Monthly:** two datasets, every month from April 1992 to December 2024.
- **Daily:** every night since 19 January 2012, in a [Google Earth Engine app](https://carlos-mendez.projects.earthengine.app/view/ntl4bolivia-black-marble-daily). Click any place in Bolivia to see its light night by night, in rings of 1, 5 and 10 km, and download the series as a CSV file. The app shows NASA's Black Marble as it is: a viewer, not one of the six datasets.

The six datasets use the 2025 municipal map of SDSN Bolivia. For every municipality, every department and the country, they give many statistics of the light: the mean over the land, the mean where people live (population-weighted), the total, the percentiles, the brightest pixel, the share of people in lit areas and, since version 2.2, indicators of how unequal the light is inside each municipality. A common evaluation, with criteria fixed before it was run, says which statistic to use for what.

Night lights show where there is electric light at night and how it spreads. They are a proxy for human activity: they do not stand in for GDP, income or poverty.

## Explore the dashboard

The [project website](https://quarcs-lab.github.io/ntl4bolivia/) opens on an interactive dashboard. Pick a light series, original or reharmonized, and a statistic, and play the years from 1992 to 2024. Six linked panels show the same dataset and year: the satellite pixels, the municipal values computed from them, one municipality over time against its department and Bolivia, the municipalities sized by population, every municipality by department, and the brightest and dimmest. Click a municipality in any panel to follow it.

From there, the [map explorer](https://quarcs-lab.github.io/ntl4bolivia/explore/) covers all four annual datasets, the [monthly page](https://quarcs-lab.github.io/ntl4bolivia/monthly/) the months and seasons, and each municipality has its own profile ([La Paz](https://quarcs-lab.github.io/ntl4bolivia/municipality/020101/), for example). The [GEE Apps](https://quarcs-lab.github.io/ntl4bolivia/gee-apps/) page gathers the Google Earth Engine apps: one per dataset, where a click on any place in Bolivia computes the light in rings of 1, 5 and 10 km around it, year by year or month by month, and the daily app.

## The six datasets

The project takes the two global night-light series that cover this period and, for each, builds an original dataset (the source as it is, aggregated to the municipalities) and a reharmonized one. Each series joins two satellite eras at a *seam*; the reharmonized datasets link the older era to the newer one, municipality by municipality, with a 95% interval for each link.

| Dataset | Light series | Coverage |
|---|---|---|
| [VIIRS-like, original](https://quarcs-lab.github.io/ntl4bolivia/data/viirs-like-original/) | VIIRS-like (Cheng et al., 2026), as its authors built it | Every year, 1992–2024 |
| [VIIRS-like, reharmonized](https://quarcs-lab.github.io/ntl4bolivia/data/viirs-like-reharmonized/) | VIIRS-like, the satellite eras linked unit by unit | Every year, 1992–2024 |
| [DMSP-like, original](https://quarcs-lab.github.io/ntl4bolivia/data/dmsp-like-original/) | DMSP-like (Chiovelli et al., 2026), as its authors built it | Every year, 1992–2024 |
| [DMSP-like, reharmonized](https://quarcs-lab.github.io/ntl4bolivia/data/dmsp-like-reharmonized/) | DMSP-like, the satellite eras linked unit by unit | Every year, 1992–2024 |
| [VIIRS-like monthly, original](https://quarcs-lab.github.io/ntl4bolivia/data/viirs-like-monthly-original/) | Monthly VIIRS-like (Cheng et al., 2026), with flags for clouds, fires and repeated months | Every month, April 1992–December 2024 |
| [VIIRS-like monthly, reharmonized](https://quarcs-lab.github.io/ntl4bolivia/data/viirs-like-monthly-reharmonized/) | Monthly VIIRS-like, the satellite eras linked unit by unit | Every month, April 1992–December 2024 |

Each dataset comes as a panel in CSV and Stata formats, with aggregates for the departments and the country, maps, a codebook and documents on its methods, quality and caveats. Every statistic is computed exactly over each unit's pixels and checked against an independent implementation. The [data dictionary](https://quarcs-lab.github.io/ntl4bolivia/dictionary/) explains every column in plain words.

## Which measure for what

The plain mean and the population-weighted mean of the four annual datasets were evaluated on [ten criteria](https://quarcs-lab.github.io/ntl4bolivia/evaluation/) written and frozen before the evaluation ran: continuity at the seam, agreement with census and SDG Atlas benchmarks, agreement between the series, and the accuracy of the links. In short:

- **Levels in one year:** use the plain mean of the original datasets (overall, `ntl_mean` of the VIIRS-like original dataset).
- **Growth within a satellite era:** use the plain mean of each series' original dataset.
- **Growth across the seam (for example, 1992–2024):** no series is recommended; none passes the seam test with the power the criteria require.

The [findings page](https://quarcs-lab.github.io/ntl4bolivia/findings/) states what the project found, with every number re-derived by independent code, and the [Learn section](https://quarcs-lab.github.io/ntl4bolivia/learn/) explains how to choose a [dataset](https://quarcs-lab.github.io/ntl4bolivia/learn/which-dataset/) and a [measure](https://quarcs-lab.github.io/ntl4bolivia/learn/which-measure/).

## Start an analysis

- **Download the data** from the [data page](https://quarcs-lab.github.io/ntl4bolivia/data/), with a replication kit that rebuilds everything with one command.
- **Run a notebook in Google Colab:** the [Python quick start](https://colab.research.google.com/github/quarcs-lab/ntl4bolivia/blob/main/notebooks/01_quickstart_python.ipynb) loads a panel, picks a statistic and follows one municipality through 33 years; the [repository](https://github.com/quarcs-lab/ntl4bolivia/tree/main/notebooks) has notebooks on maps, comparing the series, R, zonal statistics and the monthly data.
- **Learn the method** with the guided story [From pixel to panel](https://quarcs-lab.github.io/ntl4bolivia/learn/pixel-to-panel/) and the [methods page](https://quarcs-lab.github.io/ntl4bolivia/methods/).
- **Use AI tools:** the website publishes [llms.txt](https://quarcs-lab.github.io/ntl4bolivia/llms.txt), a JSON API and a local MCP server so that AI assistants can read the findings and query the data ([AI & LLMs](https://quarcs-lab.github.io/ntl4bolivia/ai/)).

## Cite the data

> Mendez, C. (2026). *NTL4Bolivia: The Subnational Nighttime Lights Atlas of Bolivia* [data set, version 2.2]. Nagoya University. https://doi.org/10.5281/zenodo.24919719

```bibtex
@misc{mendez2026_ntl4bolivia,
  author = {Mendez, Carlos},
  title = {{NTL4Bolivia}: {The Subnational Nighttime Lights Atlas of Bolivia}},
  year = {2026},
  note = {Data set, version 2.2. License CC BY 4.0},
  howpublished = {Nagoya University},
  doi = {10.5281/zenodo.24919719}
}
```

Also name the dataset and the statistic you use (for example, `viirs-like-original`, `ntl_mean`), and cite the light series it is built from: [Cheng et al. (2026)](https://doi.org/10.5194/essd-18-3449-2026) for VIIRS-like and [Chiovelli et al. (2026)](https://doi.org/10.1093/ej/ueaf134) for DMSP-like. The DOI covers every version, archived on [Zenodo](https://doi.org/10.5281/zenodo.24919719), and always resolves to the latest. The data, documents and code are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the [citation page](https://quarcs-lab.github.io/ntl4bolivia/cite/) gives the citation of each dataset.

*Thumbnail: the real VIIRS-like night lights of 2024 (Cheng et al., 2026) over Bolivia's 343 municipalities, drawn from the project's rasters; the background (a tessellation with constellations) was drawn by a script and contains no data.*
