---
data_type: repository
region: bolivia
date: "2026-12-07T00:00:00Z"
external_link: ""
image:
  caption: ""
  focal_point: Center
summary: Luces nocturnas de los 343 municipios de Bolivia en tres escalas de tiempo, anual (1992–2024) y mensual (desde abril de 1992) en seis conjuntos de datos y diaria (desde 2012) en una aplicación de Google Earth Engine, con un tablero interactivo, un diccionario de datos y una guía sobre qué medida conviene para cada pregunta.
tags:
- spatial
- regional
- python
title: "NTL4Bolivia: Atlas Subnacional de Luces Nocturnas de Bolivia"
doi: "10.5281/zenodo.24919719"
links:
  - name: "Sitio web"
    url: "https://quarcs-lab.github.io/ntl4bolivia/es/"
    icon_pack: ai
    icon: open-data
  - name: "Diccionario"
    url: "https://quarcs-lab.github.io/ntl4bolivia/es/dictionary/"
    icon_pack: fas
    icon: book
  - name: "Apps GEE"
    url: "https://quarcs-lab.github.io/ntl4bolivia/es/gee-apps/"
    icon_pack: fas
    icon: globe-americas
  - name: "App diaria (GEE)"
    url: "https://carlos-mendez.projects.earthengine.app/view/ntl4bolivia-black-marble-daily#lang=es"
    icon_pack: fas
    icon: moon
  - name: "Inicio rápido (Colab)"
    url: "https://colab.research.google.com/github/quarcs-lab/ntl4bolivia/blob/main/notebooks/01_quickstart_python.ipynb"
    icon_pack: fab
    icon: google
url_code: "https://github.com/quarcs-lab/ntl4bolivia"
url_pdf: ""
url_slides: ""
url_video: ""
---

**NTL4Bolivia**, el Atlas Subnacional de Luces Nocturnas de Bolivia, pone las luces nocturnas de los 343 municipios y territorios indígenas de Bolivia al alcance de investigadores y analistas, en tres escalas de tiempo:

- **Anual:** cuatro conjuntos de datos, cada año de 1992 a 2024.
- **Mensual:** dos conjuntos de datos, cada mes de abril de 1992 a diciembre de 2024.
- **Diaria:** cada noche desde el 19 de enero de 2012, en una [aplicación de Google Earth Engine](https://carlos-mendez.projects.earthengine.app/view/ntl4bolivia-black-marble-daily#lang=es). Haga clic en cualquier lugar de Bolivia para ver su luz noche a noche, en anillos de 1, 5 y 10 km, y descargue la serie en un archivo CSV. La aplicación muestra Black Marble de la NASA tal cual: es un visor, no uno de los seis conjuntos de datos.

Los seis conjuntos usan el mapa municipal de 2025 de SDSN Bolivia. Para cada municipio, cada departamento y el país, ofrecen muchos estadísticos de la luz: la media sobre la tierra, la media donde vive la gente (ponderada por población), el total, los percentiles, el píxel más brillante, la proporción de personas en zonas iluminadas y, desde la versión 2.2, indicadores de cuán desigual es la luz dentro de cada municipio. Una evaluación común, con criterios fijados antes de ejecutarla, indica qué estadístico usar para qué.

Las luces nocturnas muestran dónde hay luz eléctrica de noche y cómo se extiende. Son una aproximación de la actividad humana: no sustituyen al PIB, al ingreso ni a la pobreza.

## Explore el tablero

El [sitio web del proyecto](https://quarcs-lab.github.io/ntl4bolivia/es/) se abre con un tablero interactivo. Elija una serie de luz, original o rearmonizada, y un estadístico, y recorra los años de 1992 a 2024. Seis paneles vinculados muestran el mismo conjunto y el mismo año: los píxeles del satélite, los valores municipales calculados a partir de ellos, un municipio en el tiempo frente a su departamento y Bolivia, los municipios según su población, cada municipio por departamento, y los más y menos iluminados. Haga clic en un municipio en cualquier panel para seguirlo.

Desde allí, el [explorador de mapas](https://quarcs-lab.github.io/ntl4bolivia/es/explore/) abarca los cuatro conjuntos anuales, la [página mensual](https://quarcs-lab.github.io/ntl4bolivia/es/monthly/) los meses y las estaciones, y cada municipio tiene su propio perfil (por ejemplo, [La Paz](https://quarcs-lab.github.io/ntl4bolivia/es/municipality/020101/)). La página [Apps GEE](https://quarcs-lab.github.io/ntl4bolivia/es/gee-apps/) reúne las aplicaciones de Google Earth Engine: una por conjunto de datos, donde un clic en cualquier lugar de Bolivia calcula la luz en anillos de 1, 5 y 10 km a su alrededor, año por año o mes a mes, y la aplicación diaria.

## Los seis conjuntos de datos

El proyecto toma las dos series globales de luces nocturnas que cubren este periodo y, para cada una, construye un conjunto original (la fuente tal cual, agregada a los municipios) y uno rearmonizado. Cada serie une dos eras satelitales en una *costura*; los conjuntos rearmonizados enlazan la era anterior con la nueva, municipio por municipio, con un intervalo del 95 % para cada enlace.

| Conjunto de datos | Serie de luz | Cobertura |
|---|---|---|
| [VIIRS-like, original](https://quarcs-lab.github.io/ntl4bolivia/es/data/viirs-like-original/) | VIIRS-like (Cheng et al., 2026), tal como la construyeron sus autores | Cada año, 1992–2024 |
| [VIIRS-like, rearmonizado](https://quarcs-lab.github.io/ntl4bolivia/es/data/viirs-like-reharmonized/) | VIIRS-like, con las eras satelitales enlazadas unidad por unidad | Cada año, 1992–2024 |
| [DMSP-like, original](https://quarcs-lab.github.io/ntl4bolivia/es/data/dmsp-like-original/) | DMSP-like (Chiovelli et al., 2026), tal como la construyeron sus autores | Cada año, 1992–2024 |
| [DMSP-like, rearmonizado](https://quarcs-lab.github.io/ntl4bolivia/es/data/dmsp-like-reharmonized/) | DMSP-like, con las eras satelitales enlazadas unidad por unidad | Cada año, 1992–2024 |
| [VIIRS-like mensual, original](https://quarcs-lab.github.io/ntl4bolivia/es/data/viirs-like-monthly-original/) | VIIRS-like mensual (Cheng et al., 2026), con indicadores de nubes, incendios y meses repetidos | Cada mes, abril de 1992–diciembre de 2024 |
| [VIIRS-like mensual, rearmonizado](https://quarcs-lab.github.io/ntl4bolivia/es/data/viirs-like-monthly-reharmonized/) | VIIRS-like mensual, con las eras satelitales enlazadas unidad por unidad | Cada mes, abril de 1992–diciembre de 2024 |

Cada conjunto se ofrece como panel en formatos CSV y Stata, con agregados para los departamentos y el país, mapas, un libro de códigos y documentos sobre sus métodos, su calidad y sus advertencias. Cada estadístico se calcula de forma exacta sobre los píxeles de cada unidad y se verifica con una implementación independiente. El [diccionario de datos](https://quarcs-lab.github.io/ntl4bolivia/es/dictionary/) explica cada columna en palabras sencillas.

## Qué medida usar para qué

La media simple y la media ponderada por población de los cuatro conjuntos anuales se evaluaron con [diez criterios](https://quarcs-lab.github.io/ntl4bolivia/es/evaluation/) redactados y fijados antes de ejecutar la evaluación: la continuidad en la costura, el acuerdo con el censo y el Atlas ODS, el acuerdo entre las series y la precisión de los enlaces. En resumen:

- **Niveles en un año:** use la media simple de los conjuntos originales (en general, `ntl_mean` del conjunto VIIRS-like original).
- **Crecimiento dentro de una era satelital:** use la media simple del conjunto original de cada serie.
- **Crecimiento a través de la costura (por ejemplo, 1992–2024):** no se recomienda ninguna serie; ninguna pasa la prueba de la costura con la potencia que exigen los criterios.

La [página de hallazgos](https://quarcs-lab.github.io/ntl4bolivia/es/findings/) presenta lo que encontró el proyecto, con cada cifra recalculada por código independiente, y la [sección Aprender](https://quarcs-lab.github.io/ntl4bolivia/es/learn/) explica cómo elegir un [conjunto de datos](https://quarcs-lab.github.io/ntl4bolivia/es/learn/which-dataset/) y una [medida](https://quarcs-lab.github.io/ntl4bolivia/es/learn/which-measure/).

## Comience un análisis

- **Descargue los datos** desde la [página de datos](https://quarcs-lab.github.io/ntl4bolivia/es/data/), con un kit de replicación que reconstruye todo con un solo comando.
- **Ejecute un cuaderno en Google Colab:** el [inicio rápido en Python](https://colab.research.google.com/github/quarcs-lab/ntl4bolivia/blob/main/notebooks/01_quickstart_python.ipynb) carga un panel, elige un estadístico y sigue a un municipio durante 33 años; el [repositorio](https://github.com/quarcs-lab/ntl4bolivia/tree/main/notebooks) tiene cuadernos sobre mapas, la comparación de las series, R, estadísticos zonales y los datos mensuales (en inglés).
- **Aprenda el método** con la historia guiada [Del píxel al panel](https://quarcs-lab.github.io/ntl4bolivia/es/learn/pixel-to-panel/) y la [página de métodos](https://quarcs-lab.github.io/ntl4bolivia/es/methods/).
- **Use herramientas de IA:** el sitio publica [llms.txt](https://quarcs-lab.github.io/ntl4bolivia/llms.txt), una API JSON y un servidor MCP local para que los asistentes de IA lean los hallazgos y consulten los datos ([IA y LLM](https://quarcs-lab.github.io/ntl4bolivia/ai/), en inglés).

## Cite los datos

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

Indique también el conjunto de datos y el estadístico que utiliza (por ejemplo, `viirs-like-original`, `ntl_mean`) y cite la serie de luz de la que proviene: [Cheng et al. (2026)](https://doi.org/10.5194/essd-18-3449-2026) para VIIRS-like y [Chiovelli et al. (2026)](https://doi.org/10.1093/ej/ueaf134) para DMSP-like. El DOI abarca todas las versiones, archivadas en [Zenodo](https://doi.org/10.5281/zenodo.24919719), y siempre remite a la más reciente. Los datos, los documentos y el código tienen licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); la [página de citas](https://quarcs-lab.github.io/ntl4bolivia/es/cite/) da la cita de cada conjunto.

*Imagen de portada: las luces nocturnas VIIRS-like reales de 2024 (Cheng et al., 2026) sobre los 343 municipios de Bolivia, dibujadas a partir de los rásteres del proyecto; el fondo (una teselación con constelaciones) se dibujó con un script y no contiene datos.*
