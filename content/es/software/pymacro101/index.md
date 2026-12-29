---
date: "2026-12-27T00:00:00Z"
external_link: ""
image:
  caption: ""
  focal_point: Smart
summary: "¿Qué le ocurre a una economía cuando las personas ahorran más, o cuando el banco central sube su tasa de interés? pymacro101 permite mover una economía y observar la respuesta, con gráficos interactivos, lecciones breves y datos reales en Python."
tags:
- python
- macroeconomics
title: "pymacro101"

links:
  - name: "Sitio web"
    url: "https://quarcs-lab.github.io/pymacro101/"
    icon_pack: ai
    icon: open-data
  - name: "Inicio rápido (Colab)"
    url: "https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/start-here.ipynb"
    icon_pack: fab
    icon: google
  - name: "Lecciones"
    url: "https://quarcs-lab.github.io/pymacro101/lessons/"
    icon_pack: fas
    icon: graduation-cap
  - name: "Modelos"
    url: "https://quarcs-lab.github.io/pymacro101/models/"
    icon_pack: fas
    icon: layer-group
  - name: "Datos reales"
    url: "https://quarcs-lab.github.io/pymacro101/facts/gallery.html"
    icon_pack: fas
    icon: chart-line
  - name: "Para docentes"
    url: "https://quarcs-lab.github.io/pymacro101/teachers.html"
    icon_pack: fas
    icon: chalkboard-teacher
  - name: "Referencia de la API"
    url: "https://quarcs-lab.github.io/pymacro101/reference/"
    icon_pack: fas
    icon: book
  - name: "Para IA / LLM"
    url: "https://quarcs-lab.github.io/pymacro101/use-with-llms.html"
    icon_pack: fas
    icon: robot
  - name: "GitHub"
    url: "https://github.com/quarcs-lab/pymacro101"
    icon_pack: fab
    icon: github

# Update with each new version of pymacro101 (the same lines as in content/software/pymacro101):
#   1. the numbers of models, lessons, and data functions, in the first paragraph and in "Real data"
#   2. the version and the commit, in "Installation"
#   3. the PyPI button and "pip install pymacro101", once the library is on PyPI

url_pdf: ""
url_slides: ""
url_video: ""
---

**Modelos macroeconómicos que usted puede mover, en Python.**

`pymacro101` es una biblioteca de Python para un primer curso de macroeconomía. Cada gráfico tiene un control deslizante para cada número del modelo, de modo que los estudiantes mueven una economía y observan lo que ocurre. La biblioteca reúne **20 modelos**, **20 lecciones** y **49 funciones con datos de países reales**. Todas las lecciones se abren en Google Colab. Los estudiantes solo necesitan un navegador, y ninguna experiencia con Python. Las lecciones y el sitio web están en inglés.

## Primero, descubrir la economía

Cada lección comienza con una pregunta o una pequeña historia, no con una ecuación. Los estudiantes primero **predicen** lo que ocurrirá. Luego lo **prueban**, con un control deslizante o con una línea de código. Al final, **comparan** la respuesta con su predicción. De este modo, pueden descubrir la economía antes de estudiar las ecuaciones.

## Ver cada paso de un cambio

La mayoría de los modelos también puede explicar un cambio [paso a paso](https://quarcs-lab.github.io/pymacro101/graphs-and-tables.html#steps). Los estudiantes mueven un control deslizante, pulsan **Step by step** y luego **Next**. El gráfico muestra un paso a la vez, como el desplazamiento de una curva, el movimiento a lo largo de una curva y el nuevo equilibrio. Cuando un modelo tiene años, los pasos continúan año tras año. Así, los estudiantes ven el resultado, y también ven cómo llega la economía hasta allí.

## Dos formas de trabajar

Cada modelo se presenta en dos formas. Ambas dan los mismos números y los mismos gráficos.

**Aprender**: los estudiantes escriben las ecuaciones en [notación matemática normal](https://quarcs-lab.github.io/pymacro101/equations.html) y ven cada paso del cálculo.

**Simular**: los estudiantes obtienen los mismos resultados en una línea, con unos pocos números.

## Qué incluye

**[Primeros pasos](https://quarcs-lab.github.io/pymacro101/lessons/start-here.html)**: cuatro grandes preguntas sobre la economía, y lo que un país produce en un año.

**[Crecimiento a largo plazo](https://quarcs-lab.github.io/pymacro101/lessons/try-the-production-model.html)**: producción, ahorro e ideas. ¿Por qué algunos países son ricos, y pueden alcanzarlos los demás? Una [historia en cuatro gráficos conectados](https://quarcs-lab.github.io/pymacro101/lessons/boats-or-ideas.html) pregunta qué regalo dura más, los barcos o las ideas.

**[Empleo, dinero y precios](https://quarcs-lab.github.io/pymacro101/lessons/try-the-model-of-jobs.html)**: desempleo, salarios, préstamos e inflación.

**[Años buenos y años malos](https://quarcs-lab.github.io/pymacro101/lessons/good-and-bad-years.html)**: tasas de interés, gasto, choques y el trabajo de un banco central.

**[Gobierno](https://quarcs-lab.github.io/pymacro101/lessons/can-a-government-borrow-forever.html)**: la deuda pública, y quién la paga.

**[Comercio y monedas](https://quarcs-lab.github.io/pymacro101/lessons/what-can-an-island-sell.html)**: lo que los países se venden entre sí, y cuánto vale su dinero.

**[La economía completa](https://quarcs-lab.github.io/pymacro101/lessons/run-the-whole-economy.html)**: todas las partes juntas, con un juego. El estudiante es el banco central durante 20 años, y cada año llegan noticias.

**[Datos reales](https://quarcs-lab.github.io/pymacro101/facts/)**: una función para cada tema, desde la inflación hasta las crisis cambiarias. Los estudiantes eligen los países y los años. Una [galería](https://quarcs-lab.github.io/pymacro101/facts/gallery.html) muestra los 49 gráficos. Los datos provienen de [fuentes públicas](https://quarcs-lab.github.io/pymacro101/data.html), como la Penn World Table, la base de datos del Proyecto Maddison y los Indicadores del Desarrollo Mundial.

## De un vistazo

Dibuje un modelo en una línea y luego mueva sus controles deslizantes:

```python
import pymacro101 as pm

pm.saving(k=1).plot()   # saving, wear, and the way to the resting point
```

Cambie un número y deje que el gráfico explique lo que sigue:

```python
pm.saving(k=1).change(s=0.3).plot(steps=True)   # people save more: what happens next?
```

Escriba usted mismo el modelo y vea cada paso:

```python
islandia = pm.learn.saving("""
    A = 2                 # productivity
    s = 0.2               # saving rate
    d = 0.1               # depreciation rate
    k = 1                 # tools per person
    y = A k^(1/3)         # income per person
    Δk = s y - d k        # change in tools
""")

islandia.steps()
```

Observe países reales, o conviértase en el banco central:

```python
# inflation in three countries
pm.facts.inflation(["Bolivia", "Peru", "Japan"], since=1992).plot()

# 20 years as the central bank
pm.economy(surprises=7).plot("game")
```

Cada función tiene una página en la [referencia](https://quarcs-lab.github.io/pymacro101/reference/), con su propio cuaderno breve de Colab.

## Instalación

En Google Colab no hay nada que instalar en su computadora. La primera celda de cada lección carga la biblioteca. En su propia computadora necesita Python 3.11 o superior:

```bash
pip install git+https://github.com/quarcs-lab/pymacro101@f24b053172c3ce775870bf95934194e3548098d5
```

Este comando instala la versión 0.26.0, la misma que cargan todas las lecciones. Así, los gráficos de un curso conservan sus números. Para obtener la versión más reciente, omita la `@` y todo lo que sigue.

## En el aula

Los docentes pueden usar un gráfico durante cinco minutos, o una lección completa en una clase. La [página para docentes](https://quarcs-lab.github.io/pymacro101/teachers.html) sugiere un orden para las lecciones y explica el juego para toda la clase. También muestra cómo guardar un gráfico para diapositivas, material impreso y exámenes.

## Un complemento para dos libros

La biblioteca pertenece a **Introductory Macroeconomics: An Interactive Data Science Approach**, un libro en preparación. También dibuja, con controles deslizantes, [algunos gráficos de los modelos](https://quarcs-lab.github.io/pymacro101/macro102.html) de [Ciencia de datos y modelos macroeconómicos](/es/books/macro102/). Ese libro es el siguiente paso, para un curso de macroeconomía intermedia.

## Agradecimiento

`pymacro101` se desarrolla en el [QuaRCS Lab](https://quarcs-lab.org). Sus gráficos usan [Plotly](https://plotly.com/python/) y sus tablas usan [Great Tables](https://posit-dev.github.io/great-tables/). El código tiene la licencia MIT, y los datos conservan [sus propias licencias](https://quarcs-lab.github.io/pymacro101/data.html). Si utiliza la biblioteca en su trabajo, por favor [cítela](https://github.com/quarcs-lab/pymacro101/blob/main/CITATION.cff).

Esta es una versión temprana, por lo que los nombres aún pueden cambiar. El [registro de cambios](https://quarcs-lab.github.io/pymacro101/changelog.html) muestra las novedades. Las ideas y correcciones son bienvenidas [en GitHub](https://github.com/quarcs-lab/pymacro101/issues).
