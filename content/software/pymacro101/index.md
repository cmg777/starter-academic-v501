---
date: "2026-12-27T00:00:00Z"
external_link: ""
image:
  caption: ""
  focal_point: Smart
summary: "What happens to an economy when people save more, or when the central bank raises its interest rate? pymacro101 lets students move an economy and watch the answer, with interactive graphs, short lessons, and real data in Python."
tags:
- python
- macroeconomics
title: "pymacro101"

links:
  - name: "Website"
    url: "https://quarcs-lab.github.io/pymacro101/"
    icon_pack: ai
    icon: open-data
  - name: "Quick Start (Colab)"
    url: "https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/start-here.ipynb"
    icon_pack: fab
    icon: google
  - name: "Lessons"
    url: "https://quarcs-lab.github.io/pymacro101/lessons/"
    icon_pack: fas
    icon: graduation-cap
  - name: "Models"
    url: "https://quarcs-lab.github.io/pymacro101/models/"
    icon_pack: fas
    icon: layer-group
  - name: "Real Data"
    url: "https://quarcs-lab.github.io/pymacro101/facts/gallery.html"
    icon_pack: fas
    icon: chart-line
  - name: "For Teachers"
    url: "https://quarcs-lab.github.io/pymacro101/teachers.html"
    icon_pack: fas
    icon: chalkboard-teacher
  - name: "API Reference"
    url: "https://quarcs-lab.github.io/pymacro101/reference/"
    icon_pack: fas
    icon: book
  - name: "For AI / LLMs"
    url: "https://quarcs-lab.github.io/pymacro101/use-with-llms.html"
    icon_pack: fas
    icon: robot
  - name: "GitHub"
    url: "https://github.com/quarcs-lab/pymacro101"
    icon_pack: fab
    icon: github

# Update with each new version of pymacro101 (also in content/es and content/ja):
#   1. the numbers of models, lessons, and data functions, in the first paragraph and in "Real data"
#   2. the version and the commit, in "Installation"
#   3. the PyPI button and "pip install pymacro101", once the library is on PyPI

url_pdf: ""
url_slides: ""
url_video: ""
---

**Macroeconomic models that you can move, in Python.**

`pymacro101` is a Python library for a first course in macroeconomics. Every graph has a slider for each number of the model, so students move an economy and watch what happens. The library brings together **20 models**, **20 lessons**, and **49 functions with data from real countries**. All lessons open in Google Colab. Students need only a browser, and no experience with Python.

## Discover the economics first

Each lesson begins with a question or a small story, not with an equation. Students first **predict** what will happen. Then they **try** it, with a slider or with one line of code. At the end, they **compare** the answer with their prediction. In this way, they can discover the economics before they study the equations.

## See each step of a change

Most models can also explain a change [step by step](https://quarcs-lab.github.io/pymacro101/graphs-and-tables.html#steps). Students move one slider, press **Step by step**, and then press **Next**. The graph shows one step at a time, such as a line shift, a movement along a line, and the new equilibrium. When a model has years, the steps continue year by year. So students see the result, and they also see how the economy arrives there.

## Two ways to work

Each model comes in two forms. Both give the same numbers and the same graphs.

**Learn**: students type the equations in [normal mathematics](https://quarcs-lab.github.io/pymacro101/equations.html), and they see each step of the calculation.

**Simulate**: students get the same results in one line, with just a few numbers.

## What is inside

**[First steps](https://quarcs-lab.github.io/pymacro101/lessons/start-here.html)**: four big questions about the economy, and what a country produces in one year.

**[Growth in the long run](https://quarcs-lab.github.io/pymacro101/lessons/try-the-production-model.html)**: production, saving, and ideas. Why are some countries rich, and can the others catch up? A [story in four linked graphs](https://quarcs-lab.github.io/pymacro101/lessons/boats-or-ideas.html) asks which gift lasts longer, boats or ideas.

**[Jobs, money, and prices](https://quarcs-lab.github.io/pymacro101/lessons/try-the-model-of-jobs.html)**: unemployment, wages, loans, and inflation.

**[Good and bad years](https://quarcs-lab.github.io/pymacro101/lessons/good-and-bad-years.html)**: interest rates, spending, shocks, and the work of a central bank.

**[Government](https://quarcs-lab.github.io/pymacro101/lessons/can-a-government-borrow-forever.html)**: public debt, and who pays for it.

**[Trade and currencies](https://quarcs-lab.github.io/pymacro101/lessons/what-can-an-island-sell.html)**: what countries sell to each other, and what their money is worth.

**[The whole economy](https://quarcs-lab.github.io/pymacro101/lessons/run-the-whole-economy.html)**: all parts together, with a game. The student is the central bank for 20 years, and news arrives each year.

**[Real data](https://quarcs-lab.github.io/pymacro101/facts/)**: one function for each topic, from inflation to currency crises. Students choose the countries and the years. A [gallery](https://quarcs-lab.github.io/pymacro101/facts/gallery.html) shows all 49 graphs. The data come from [public sources](https://quarcs-lab.github.io/pymacro101/data.html), such as the Penn World Table, the Maddison Project Database, and the World Development Indicators.

## At a glance

Draw a model in one line, and then move its sliders:

```python
import pymacro101 as pm

pm.saving(k=1).plot()   # saving, wear, and the way to the resting point
```

Change one number, and let the graph explain what follows:

```python
pm.saving(k=1).change(s=0.3).plot(steps=True)   # people save more: what happens next?
```

Write the same model yourself, and see each step:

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

Look at real countries, or become the central bank:

```python
# inflation in three countries
pm.facts.inflation(["Bolivia", "Peru", "Japan"], since=1992).plot()

# 20 years as the central bank
pm.economy(surprises=7).plot("game")
```

Each function has a page in the [reference](https://quarcs-lab.github.io/pymacro101/reference/), with a small Colab notebook of its own.

## Installation

In Google Colab, there is nothing to install on your computer. The first cell of each lesson loads the library. On your own computer, you need Python 3.11 or newer:

```bash
pip install git+https://github.com/quarcs-lab/pymacro101@f24b053172c3ce775870bf95934194e3548098d5
```

This command installs version 0.26.0, the same version that all lessons load. So the graphs of a course keep their numbers. For the newest version, leave out the `@` and everything after it.

## In the classroom

Teachers can use one graph for five minutes, or a full lesson for one class. The [page for teachers](https://quarcs-lab.github.io/pymacro101/teachers.html) suggests an order for the lessons and explains the game for the whole class. It also shows how to save a graph for slides, handouts, and exams.

## A companion to two books

The library belongs to **Introductory Macroeconomics: An Interactive Data Science Approach**, a book that is in preparation. It also draws [some model graphs](https://quarcs-lab.github.io/pymacro101/macro102.html) of [Data Science and Macroeconomic Models](/books/macro102/) with sliders. That book is the next step, for a course in intermediate macroeconomics.

## Acknowledgement

`pymacro101` is developed at the [QuaRCS Lab](https://quarcs-lab.org). Its graphs use [Plotly](https://plotly.com/python/), and its tables use [Great Tables](https://posit-dev.github.io/great-tables/). The code has the MIT license, and the data keep [their own licenses](https://quarcs-lab.github.io/pymacro101/data.html). If you use the library in your work, please [cite it](https://github.com/quarcs-lab/pymacro101/blob/main/CITATION.cff).

This is an early version, so names can still change. The [changelog](https://quarcs-lab.github.io/pymacro101/changelog.html) lists what is new. Ideas and corrections are welcome [on GitHub](https://github.com/quarcs-lab/pymacro101/issues).
