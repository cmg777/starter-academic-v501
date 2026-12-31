---
# No book_format yet: the filter knows "Published book" and "Open online book", and a forthcoming book is neither.
# date gives the year 2027 in the year filter. The day is only a placeholder.
authors:
- admin
date: "2027-01-01T00:00:00Z"
publishDate: "2026-12-31T00:00:00Z"
book_updated: "2026-12-31T15:18:25+09:00"
external_link: ""
image:
  caption: ""
  focal_point: Smart
summary: "Forthcoming in 2027. Discover the key models of macroeconomics through intuitive stories, impactful data visualizations, and interactive models that you can enjoy playing with. The 16 chapters begin on a small imaginary island and then travel to real countries. You do not need to know economics or Python. The companion website already offers free class slides, notebooks, and mind maps."
tags:
- python
- macroeconomics
- data-science
title: "Introductory Macroeconomics"
subtitle: "An Interactive Python Approach"
links:
  - name: "Website"
    url: "https://quarcs-lab.github.io/macro101-hub/"
    icon_pack: ai
    icon: open-data
  - name: "Python Library"
    url: "https://quarcs-lab.github.io/pymacro101/"
    icon_pack: fab
    icon: python
  - name: "First Notebook (Colab)"
    url: "https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/start-here.ipynb"
    icon_pack: fab
    icon: google
  - name: "GitHub"
    url: "https://github.com/quarcs-lab/pymacro101"
    icon_pack: fab
    icon: github
---

Why are some countries rich? Why do economies stop growing for a while? Why do prices rise? And how are countries connected? **Introductory Macroeconomics** answers these four big questions for students in their first year of macroeconomics.

The book is written by **Carlos Mendez**, and its subtitle is *An Interactive Python Approach*. It is **forthcoming in 2027**. The [companion website](https://quarcs-lab.github.io/macro101-hub/) is already open, with free class slides, notebooks, and mind maps for all 16 chapters. So you can begin to learn today, before the book is published.

## Three ideas that work together

This book starts from a simple belief. We can understand macroeconomics better through **intuitive stories, impactful data visualizations, and interactive models that students can enjoy playing with**. Each of them helps on its own, but they help more when they work together.

- **Intuitive stories.** Each chapter begins with a story and two questions. A storm breaks most of the tools of an island. A baker wipes away a price and writes a higher one. A ship full of shoes arrives from a rich neighbor.
- **Interactive models.** You change one number, you see how the graph moves, and you begin to understand why. The key equations are also here. In most chapters, however, you move a graph and calculate a case by hand before you see the main equation.
- **Impactful data visualizations.** A model has to agree with the evidence. A picture of real countries shows at a glance where a model works and where it fails.

So the story gives a question, the model gives a possible answer, and the data tell us how far we can trust it.

## One small island and many real countries

Most of the stories take place on **Islandia**, an imaginary island. In the first chapter, it has 100 people and 800 tools, such as boats, nets, and workshops. The numbers are small, so you can check them by hand. As the book goes on, the island gains researchers, a central bank, a public debt, and ships from a rich neighbor.

An invented island is not enough, so each chapter also turns to real countries. The first page compares Bolivia with Japan. Later pages visit Egypt, Ghana, Viet Nam, Norway, and many other places, and some graphs show more than 140 countries at once.

<figure style="width:min(1130px,calc(100vw - 40px));max-width:none;position:relative;left:50%;transform:translateX(-50%);">
  <a href="mind-map-chapter-4.webp">
    <img src="mind-map-chapter-4.webp" alt="Mind map of Chapter 4, Building Capital and Catching Up. It asks whether building more tools can make Islandia grow forever. Three branches: how tools are built and lost; the resting point with 8 tools and an income of 4; and saving and catching up, where more saving raises income from 4 to 4.9 and then growth stops." width="1671" height="941" loading="lazy" decoding="async" style="width:100%;height:auto;">
  </a>
  <figcaption>The mind map of Chapter 4, Building Capital and Catching Up. Each chapter has a map like this one on the <a href="https://quarcs-lab.github.io/macro101-hub/">companion website</a>. <a href="mind-map-chapter-4.webp">Open the full-size map</a>.</figcaption>
</figure>

## Predict, move, and explain

The most important habit in this book has three steps.

1. **Predict.** Write down what you expect.
2. **Move.** Move one slider and look at the graph.
3. **Explain.** Say in your own words what happened.

A wrong prediction is not a failure, because it shows you exactly where you can learn something.

The graphs with sliders come from [pymacro101](https://quarcs-lab.github.io/pymacro101/), a free Python library that was made for this book. One short line of Python opens most of them. From Chapter 2 on, you also type models yourself, and you write their equations almost as you would write them on paper. In this way, you learn some Python while you think about economics.

## What is inside the book

The book has **16 chapters** in **five parts**, with **196 figures**. Every chapter has exercises at its end, and the last one in Chapter 16 is a project about a real country.

In the tables below, **the title opens the page of the chapter on the companion website, Colab opens its notebook, and Slides opens the slides for class**. All these materials are free and in English.

### Preliminaries: Chapters 1 and 2

This part asks the four big questions and shows how to describe a whole economy with numbers.

| Chapter | Notebook | Slides |
| --- | --- | --- |
| 1. [The Big Questions](https://quarcs-lab.github.io/macro101-hub/#chapter-1) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/start-here.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-1) |
| 2. [From Numbers to Models](https://quarcs-lab.github.io/macro101-hub/#chapter-2) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/count-an-economy.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-2) |

### The long run: Chapters 3 to 7

This part explains how tools and new ideas raise income, how jobs and pay are decided, and why money loses value.

| Chapter | Notebook | Slides |
| --- | --- | --- |
| 3. [Why Some Countries Produce More](https://quarcs-lab.github.io/macro101-hub/#chapter-3) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-production-model.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-3) |
| 4. [Building Capital and Catching Up](https://quarcs-lab.github.io/macro101-hub/#chapter-4) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-model-of-saving.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-4) |
| 5. [How New Ideas Keep Growth Alive](https://quarcs-lab.github.io/macro101-hub/#chapter-5) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-model-of-ideas.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-5) |
| 6. [Jobs and Pay](https://quarcs-lab.github.io/macro101-hub/#chapter-6) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-model-of-jobs.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-6) |
| 7. [When Money Loses Value](https://quarcs-lab.github.io/macro101-hub/#chapter-7) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-model-of-money.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-7) |

### The short run: Chapters 8 to 13

This part follows good and bad years, and it shows what central banks and governments can do about them.

| Chapter | Notebook | Slides |
| --- | --- | --- |
| 8. [Good Times and Bad Times](https://quarcs-lab.github.io/macro101-hub/#chapter-8) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/good-and-bad-years.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-8) |
| 9. [How Interest Rates Move Spending](https://quarcs-lab.github.io/macro101-hub/#chapter-9) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/interest-rates-and-spending.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-9) |
| 10. [How Central Banks Steer the Economy](https://quarcs-lab.github.io/macro101-hub/#chapter-10) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/run-the-central-bank.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-10) |
| 11. [Why Prices Speed Up and Slow Down](https://quarcs-lab.github.io/macro101-hub/#chapter-11) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/when-prices-speed-up.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-11) |
| 12. [Shocks and Recoveries](https://quarcs-lab.github.io/macro101-hub/#chapter-12) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/when-a-shock-hits.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-12) |
| 13. [When Governments Borrow](https://quarcs-lab.github.io/macro101-hub/#chapter-13) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/can-a-government-borrow-forever.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-13) |

### The international economy: Chapters 14 and 15

This part looks at trade and at the value of a currency.

| Chapter | Notebook | Slides |
| --- | --- | --- |
| 14. [Why Countries Trade](https://quarcs-lab.github.io/macro101-hub/#chapter-14) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/what-can-an-island-sell.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-14) |
| 15. [What a Currency Is Worth](https://quarcs-lab.github.io/macro101-hub/#chapter-15) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/what-is-a-coin-worth.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-15) |

### Synthesis: Chapter 16

The last part joins the models, and then you govern Islandia for 20 years.

| Chapter | Notebook | Slides |
| --- | --- | --- |
| 16. [Running the Whole Economy](https://quarcs-lab.github.io/macro101-hub/#chapter-16) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/run-the-whole-economy.ipynb) | [Slides](https://quarcs-lab.github.io/macro101-hub/#slides-16) |

## What you can use today for free

The book comes in 2027, but you do not have to wait for these materials.

- **[Companion website](https://quarcs-lab.github.io/macro101-hub/).** It has one page for each chapter, with a short summary, a mind map, and a model that moves. You can also read a preliminary version of Chapter 4 there in full.
- **Slides for class.** Each chapter has one deck for a class of 90 minutes. The graphs in the slides also move.
- **Notebooks.** Each chapter has a public notebook, which is a web page where you can run the programs. You need a web browser and a Google account, and there is nothing to install.
- **[pymacro101](https://quarcs-lab.github.io/pymacro101/).** This Python library holds the models and the data of the book. Its code is open on [GitHub](https://github.com/quarcs-lab/pymacro101).

## Who the book is for

This book is for **students in their first year of macroeconomics**. You need no knowledge of economics, and you do not need to know Python. Basic algebra is enough for the equations, and there is no calculus. If you study alone, you are welcome too, because the book explains each step from the beginning.

The book also supports **instructors**. Each chapter begins with a story and two questions, so it can also begin a class. The chapters build on each other, and the ideal pace is one chapter per week.

## A first step, and the next one

This book is a first step. The next one is [Intermediate Macroeconomics: An Interactive Python Approach](/books/macro102/), which uses the same island and studies the same models in more depth. The new book keeps the essentials and tells them in a more intuitive way.

Artificial intelligence was useful to create the code, to draft the chapters, and to make the drawings of the new book. The author revises all the content and is responsible for it.

Now it is your turn. Open the [companion website](https://quarcs-lab.github.io/macro101-hub/), choose a question, and make your first prediction.
