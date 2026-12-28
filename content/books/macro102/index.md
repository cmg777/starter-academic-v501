---
book_format: online
authors:
- admin
# Catalog addition date; the source gives copyright 2026, not a publication day.
date: "2026-10-17T00:00:00Z"
book_updated: "2026-12-29T06:36:37+09:00"
external_link: ""
image:
  caption: ""
  focal_point: Smart
summary: "Investigate economic growth, differences in prosperity, and business cycles with this Python companion to intermediate macroeconomics. Its 21 chapters and nine appendices combine real data, interactive models, computational notebooks, and lecture slides. Every chapter also has a video overview, an AI podcast, and a quiz. Change parameters, explore shocks, and compare model predictions with evidence to connect economic reasoning with hands-on analysis."
tags:
- python
- macroeconomics
- data-science
title: "Data Science and Macroeconomic Models"
subtitle: "An AI-powered Python companion to intermediate macroeconomics"
links:
  - name: "Website"
    url: "https://quarcs-lab.github.io/macro102-hub"
    icon_pack: ai
    icon: open-data
  - name: "Book"
    url: "https://quarcs-lab.github.io/macro102-site/"
    icon_pack: fas
    icon: book
  - name: "AI Videos"
    url: "https://quarcs-lab.github.io/macro102-hub/videos.html"
    icon_pack: fas
    icon: video
  - name: "AI Podcasts"
    url: "https://quarcs-lab.github.io/macro102-hub/podcasts"
    icon_pack: fas
    icon: headphones
  - name: "AI Gemini Notebook"
    url: "https://quarcs-lab.github.io/macro102-hub/tutors.html"
    icon_pack: fas
    icon: comments
  - name: "For AI"
    url: "https://quarcs-lab.github.io/macro102-hub/for-ai.html"
    icon_pack: fas
    icon: robot
  - name: "Macro Digest"
    url: "https://quarcs-lab.github.io/macro102-hub/digest.html"
    icon_pack: fas
    icon: newspaper
  - name: "Macro Tracker"
    url: "https://quarcs-lab.github.io/macro102-hub/tracker.html"
    icon_pack: fas
    icon: chart-line
  - name: "Data Apps"
    url: "https://quarcs-lab.github.io/macro102-hub/data-apps.html"
    icon_pack: fas
    icon: chart-bar
  - name: "PWT Snapshots"
    url: "https://quarcs-lab.github.io/macro102-site/apps/pwt-snapshots.html"
    icon_pack: fas
    icon: camera
  - name: "WEO Snapshots"
    url: "https://quarcs-lab.github.io/macro102-site/apps/weo-snapshots.html"
    icon_pack: fas
    icon: camera
  - name: "GMD Snapshots"
    url: "https://quarcs-lab.github.io/macro102-site/apps/gmd-snapshots.html"
    icon_pack: fas
    icon: camera
  - name: "Figure Apps"
    url: "https://quarcs-lab.github.io/macro102-hub/figure-apps.html"
    icon_pack: fas
    icon: sliders-h
  - name: "Python Library"
    url: "https://quarcs-lab.github.io/pymacro102/"
    icon_pack: fab
    icon: python
  - name: "Spotify Show"
    url: "https://open.spotify.com/show/5MpdN8gos8te393uEr4ooK"
    icon_pack: fab
    icon: spotify
---

Why have living standards risen so much, and why are some countries still much richer than others? What happens to output, unemployment and inflation when an economy enters a downturn? **Data Science and Macroeconomic Models** approaches these questions by putting real data and working models in readers’ hands.

Written by **Carlos Mendez**, this open online book is subtitled *An AI-powered Python companion to intermediate macroeconomics*. It accompanies Charles I. Jones’s *Macroeconomics* (2024). Its **21 chapters** follow the textbook’s titles and order, while **nine appendices** progress from practical tools to economic growth and advanced model estimation. Read the economic reasoning in Jones, then use the matching notebook to investigate the evidence and operate the model yourself. The book is an independent companion, with its own code and figures, and is not affiliated with or endorsed by the textbook’s author or publisher.

## The cycle of the book

The preface starts from a simple principle: economic explanations should be accountable to the facts. A broad pattern that persists across countries or over time becomes a **stylized fact**—something a useful model should help explain. Those patterns remain open to revision as new data arrive or the sample changes.

Each chapter moves through the same learning cycle: **data → exploration → stylized facts → model → comparison with data → revision**. The first three steps develop the data-science skills needed to find a pattern. The next three ask whether a model can account for it. A mismatch leads back to the data with a sharper question or to the model with a better explanation.

<figure style="width:min(1130px,calc(100vw - 40px));max-width:none;position:relative;left:50%;transform:translateX(-50%);">
  <a href="learning-cycle.svg">
    <img src="learning-cycle.svg" alt="Learning cycle: Data → Explore → Stylized facts → Model → Compare with data → Revise. Revision returns to Data with a sharper question or to Model with a better idea." width="1130" height="176" loading="lazy" decoding="async" style="width:100%;height:auto;">
  </a>
  <figcaption>Original learning-cycle figure from the preface: blue denotes data science and green denotes macroeconomic modeling. <a href="learning-cycle.svg">Open the full-size figure</a>. <a href="https://quarcs-lab.github.io/macro102-site/#the-cycle-of-the-book">Source: book preface</a> · CC BY-NC 4.0.</figcaption>
</figure>

The point is to learn from both a model’s successes and its limits. The Solow model, for example, helps explain differences in prosperity, while the economics of ideas takes up the question of sustained growth. In Appendix H, comparison becomes estimation: readers use data to choose parameters and assess how well a model fits.

## What you can do

- **Investigate the data.** Hover over observations, zoom into a period, compare countries and change variables. Public data sources include FRED, the World Bank, the IMF, the OECD and the Penn World Table; Appendix B explains how to retrieve data yourself.
- **Look up any economy.** The [PWT Snapshots](https://quarcs-lab.github.io/macro102-site/apps/pwt-snapshots.html), [WEO Snapshots](https://quarcs-lab.github.io/macro102-site/apps/weo-snapshots.html) and [GMD Snapshots](https://quarcs-lab.github.io/macro102-site/apps/gmd-snapshots.html) chart the long run, the short run and the recorded history of almost any country. [Bolivia in the Data](https://quarcs-lab.github.io/macro102-site/apps/bolivia-data.html) opens the data charts of the book with one developing economy already drawn.
- **Follow the economy as it changes.** The weekly [Macro Digest](https://quarcs-lab.github.io/macro102-hub/digest.html) reads recent news through the models of the book. The [Macro Tracker](https://quarcs-lab.github.io/macro102-hub/tracker.html) charts recent indicators for the United States, the euro area, Japan, China, Bolivia and Chile.
- **Operate the models.** Move sliders to change parameters, introduce a shock or edit an equation in Python. Explore production and growth, the labor market and inflation, monetary policy, financial crises, and the links between domestic and international economies. The Python library [pymacro102](https://quarcs-lab.github.io/pymacro102/) offers the main models of the book as ready-made functions: one line of code draws an interactive graph, and you can also type the equations yourself.
- **See the reasoning and the code together.** Chapters build a model from assumptions to predictions, then walk through figures with a purpose, the code that produces them and guidance on what to notice. “Your turn” exercises invite you to change the data or model and interpret the result.
- **Use AI critically.** An assistant can help explain or modify code, but a program that runs can still answer the wrong economic question. The preface asks readers to check the output and judge the evidence themselves.

## Learning materials for every chapter

The text and the code are only the beginning. Each of the 21 chapters now comes in several forms, so you can read, watch, listen, practice and test yourself. Buttons at the top of each chapter open most of them.

- **[Video overviews](https://quarcs-lab.github.io/macro102-hub/videos.html).** An AI voice presents the lecture slides in about 15 minutes, while the charts build and the sliders move. The video pauses to let you predict what comes next.
- **[AI podcasts](https://quarcs-lab.github.io/macro102-hub/podcasts.html).** A host and an economist talk through the chapter in about 20 minutes, with a transcript to read along. The episodes are also in [Japanese](https://quarcs-lab.github.io/macro102-hub/podcasts-ja.html), each with a study page.
- **Lecture slides and interactive slides.** Every chapter and appendix has a lecture deck with live charts. Every chapter also has a version with polls and other activities to answer from a phone or a computer.
- **Quizzes.** The practice set explains each answer at once. The exam set has new questions, and a score of 80 percent earns a certificate.
- **[Data Apps](https://quarcs-lab.github.io/macro102-hub/data-apps.html) and [Figure Apps](https://quarcs-lab.github.io/macro102-hub/figure-apps.html).** These pages hold the interactive charts of the chapters without any code. Every chapter has a Data App, and 17 chapters have a Figure App for their models.
- **[AI Gemini Notebook](https://quarcs-lab.github.io/macro102-hub/tutors.html).** This shared notebook has the 21 chapters as its sources. It answers your questions from them, with citations to check. You need a Google account to use it.
- **[For AI](https://quarcs-lab.github.io/macro102-hub/for-ai.html).** This page connects ChatGPT, Claude and other assistants to the book, so they answer through its chapters and models first.

The [companion website](https://quarcs-lab.github.io/macro102-hub/) gathers these materials in one place. Its home page is also in Spanish and Japanese. AI tools helped to make many of the materials, and the preface explains which tools and how they were used.

## How to work through a chapter

1. Read the corresponding chapter in Jones for the economic argument, then open the book’s chapter below for its model overview and interactive figures. For a first look, watch the **video** or listen to the **podcast**.
2. Follow the **notebook** link to Google Colab and choose **Runtime → Run all**. Run the code, change parameters and try the exercises. The main chapters require no local installation.
3. Use the chapter’s **slides** for a lecture or a structured review of the same material. The links below open the actual chapter decks.
4. Compare the model’s predictions with the data and explain what changed.
5. Take the **quiz**: first the practice set, then the exam set.

If you are new to Python, begin with Appendix A; use Appendix C when you need a mathematics refresher.

## Chapters and their materials

The resources below are organized in the same progression as the book. **Chapter titles open the readable online chapters; Colab opens the executable computational notebooks; Video, Podcast and Quiz open those of the chapter; Slides opens the lecture decks.** The linked materials are in English.

### Foundations: Chapters 1–2

Begin with the questions macroeconomics asks and the tools used to measure the economy.

| Chapter | Notebook | Slides | Video, podcast, quiz |
| --- | --- | --- | --- |
| 1. [Introduction to Macroeconomics](https://quarcs-lab.github.io/macro102-site/notebooks/ch01-introduction-to-macroeconomics.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch01-introduction-to-macroeconomics.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch01/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-1) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-1) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch01.html) |
| 2. [Measuring the Macroeconomy](https://quarcs-lab.github.io/macro102-site/notebooks/ch02-measuring-the-macroeconomy.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch02-measuring-the-macroeconomy.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch02/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-2) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-2) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch02.html) |


### The long run: Chapters 3–8

Study production, capital accumulation, ideas, labor markets and inflation to understand long-run prosperity.

| Chapter | Notebook | Slides | Video, podcast, quiz |
| --- | --- | --- | --- |
| 3. [An Overview of Long-Run Economic Growth](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch03-an-overview-of-long-run-economic-growth.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch03/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-3) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-3) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch03.html) |
| 4. [A Model of Production](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch04-a-model-of-production.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch04/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-4) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-4) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch04.html) |
| 5. [The Solow Growth Model](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch05-the-solow-growth-model.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch05/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-5) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-5) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch05.html) |
| 6. [Growth and Ideas](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch06-growth-and-ideas.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch06/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-6) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-6) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch06.html) |
| 7. [The Labor Market, Wages, and Unemployment](https://quarcs-lab.github.io/macro102-site/notebooks/ch07-the-labor-market-wages-and-unemployment.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch07-the-labor-market-wages-and-unemployment.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch07/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-7) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-7) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch07.html) |
| 8. [Inflation](https://quarcs-lab.github.io/macro102-site/notebooks/ch08-inflation.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch08-inflation.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch08/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-8) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-8) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch08.html) |


### The short run: Chapters 9–15

Explore fluctuations, crises and stabilization policy, from the IS curve to dynamic stochastic general equilibrium models.

| Chapter | Notebook | Slides | Video, podcast, quiz |
| --- | --- | --- | --- |
| 9. [An Introduction to the Short Run](https://quarcs-lab.github.io/macro102-site/notebooks/ch09-an-introduction-to-the-short-run.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch09-an-introduction-to-the-short-run.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch09/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-9) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-9) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch09.html) |
| 10. [The Great Recession and the Covid-19 Pandemic: A First Look](https://quarcs-lab.github.io/macro102-site/notebooks/ch10-the-great-recession-and-the-covid-19-pandemic-a-first-look.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch10-the-great-recession-and-the-covid-19-pandemic-a-first-look.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch10/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-10) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-10) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch10.html) |
| 11. [The IS Curve](https://quarcs-lab.github.io/macro102-site/notebooks/ch11-the-is-curve.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch11-the-is-curve.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch11/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-11) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-11) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch11.html) |
| 12. [Monetary Policy and the Phillips Curve](https://quarcs-lab.github.io/macro102-site/notebooks/ch12-monetary-policy-and-the-phillips-curve.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch12-monetary-policy-and-the-phillips-curve.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch12/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-12) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-12) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch12.html) |
| 13. [Stabilization Policy and the AS/AD Framework](https://quarcs-lab.github.io/macro102-site/notebooks/ch13-stabilization-policy-and-the-as-ad-framework.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch13-stabilization-policy-and-the-as-ad-framework.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch13/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-13) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-13) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch13.html) |
| 14. [Financial Crises and the Short-Run Model](https://quarcs-lab.github.io/macro102-site/notebooks/ch14-financial-crises-and-the-short-run-model.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch14-financial-crises-and-the-short-run-model.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch14/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-14) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-14) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch14.html) |
| 15. [DSGE Models: The Frontier of Business Cycle Research](https://quarcs-lab.github.io/macro102-site/notebooks/ch15-dsge-models-the-frontier-of-business-cycle-research.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch15-dsge-models-the-frontier-of-business-cycle-research.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch15/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-15) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-15) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch15.html) |


### Applications and microfoundations: Chapters 16–20

Connect the models to household and firm decisions, government policy, trade and international finance.

| Chapter | Notebook | Slides | Video, podcast, quiz |
| --- | --- | --- | --- |
| 16. [Consumption](https://quarcs-lab.github.io/macro102-site/notebooks/ch16-consumption.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch16-consumption.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch16/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-16) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-16) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch16.html) |
| 17. [Investment](https://quarcs-lab.github.io/macro102-site/notebooks/ch17-investment.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch17-investment.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch17/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-17) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-17) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch17.html) |
| 18. [The Government and the Macroeconomy](https://quarcs-lab.github.io/macro102-site/notebooks/ch18-the-government-and-the-macroeconomy.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch18-the-government-and-the-macroeconomy.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch18/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-18) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-18) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch18.html) |
| 19. [International Trade](https://quarcs-lab.github.io/macro102-site/notebooks/ch19-international-trade.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch19-international-trade.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch19/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-19) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-19) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch19.html) |
| 20. [Exchange Rates and International Finance](https://quarcs-lab.github.io/macro102-site/notebooks/ch20-exchange-rates-and-international-finance.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch20-exchange-rates-and-international-finance.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch20/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-20) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-20) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch20.html) |


### Looking ahead: Chapter 21

Consider what macroeconomics has learned and the questions that remain open.

| Chapter | Notebook | Slides | Video, podcast, quiz |
| --- | --- | --- | --- |
| 21. [Parting Thoughts](https://quarcs-lab.github.io/macro102-site/notebooks/ch21-parting-thoughts.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch21-parting-thoughts.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/ch21/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-21) · [Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-21) · [Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch21.html) |


## Nine appendices: tools, economic growth and DSGE models

The appendices now follow three complementary learning paths:

- **Tools (A–C).** Begin with Colab, Python and the AI assistant built into Colab; learn to retrieve macroeconomic data; and review the mathematics with Python calculations.
- **Economic growth (D–G).** Use the Penn World Table to separate GDP growth and income gaps into contributions from capital, labor and productivity. Explore whether poorer countries catch up through measures of convergence, then add human capital to the Solow model and replicate the cross-country analysis of Mankiw, Romer and Weil (1992). Appendix G asks where the productivity gaps come from and studies the role of institutions.
- **DSGE models (H–I).** Write, solve and estimate macroeconomic models with Snowdrop. Appendix H includes maximum-likelihood and Bayesian estimation of Ireland’s (2004) New Keynesian model on U.S. data. Appendix I solves the estimated Smets–Wouters model and recomputes the impulse responses presented in Chapter 15.

Appendix B installs its additional data libraries in the first code cell; H and I install Snowdrop there. **All nine appendices have computational notebooks and lecture slides.**

| Chapter | Notebook | Slides |
| --- | --- | --- |
| A. [Google Colab and AI-powered Python](https://quarcs-lab.github.io/macro102-site/notebooks/appA-google-colab-and-ai-powered-python.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appA-google-colab-and-ai-powered-python.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/appA/) |
| B. [Accessing Macroeconomic Data with Python](https://quarcs-lab.github.io/macro102-site/notebooks/appB-accessing-macroeconomic-data-with-python.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appB-accessing-macroeconomic-data-with-python.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/appB/) |
| C. [Math Review for Macroeconomics](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appC-math-review-for-macroeconomics.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/appC/) |
| D. [Growth and Development Accounting](https://quarcs-lab.github.io/macro102-site/notebooks/appD-growth-and-development-accounting.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appD-growth-and-development-accounting.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/appD/) |
| E. [Growth and Convergence Across Countries](https://quarcs-lab.github.io/macro102-site/notebooks/appE-growth-and-convergence-across-countries.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appE-growth-and-convergence-across-countries.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/appE/) |
| F. [Augmented Solow Growth Model](https://quarcs-lab.github.io/macro102-site/notebooks/appF-augmented-solow-growth-model.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appF-augmented-solow-growth-model.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/appF/) |
| G. [Growth and Institutions](https://quarcs-lab.github.io/macro102-site/notebooks/appG-growth-and-institutions.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appG-growth-and-institutions.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/appG/) |
| H. [DSGE Modeling with Python](https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appH-dsge-modeling-with-python.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/appH/) |
| I. [The DSGE Model of Smets and Wouters](https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appI-the-dsge-model-of-smets-and-wouters.ipynb) | [Slides](https://quarcs-lab.github.io/macro102-site/slides/appI/) |


## Who the book is for

The book welcomes undergraduate and master’s students, self-learners, data-science learners looking for economic applications, and economists who want practical Python experience. **No prior programming experience is assumed.** Readers interested in economic growth can explore Appendices D–G, while H–I connect macroeconomic models with solution and estimation.

Start with the [preface](https://quarcs-lab.github.io/macro102-site/), choose a chapter above, or begin with Appendix A if you are new to computational notebooks.
