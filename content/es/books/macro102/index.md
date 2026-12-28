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
summary: "Investigue el crecimiento económico, las diferencias de prosperidad y los ciclos económicos con este recurso en Python que acompaña el estudio de la macroeconomía intermedia. Sus 21 capítulos y nueve apéndices combinan datos reales, modelos interactivos, cuadernos computacionales y diapositivas de clase. Cada capítulo cuenta además con un video de presentación, un pódcast de IA y un cuestionario. Modifique parámetros, explore perturbaciones y compare las predicciones de los modelos con la evidencia para conectar el razonamiento económico con el análisis práctico."
tags:
- python
- macroeconomics
- data-science
title: "Ciencia de datos y modelos macroeconómicos"
subtitle: "Una guía en Python con apoyo de IA para la macroeconomía intermedia"
links:
  - name: "Sitio web"
    url: "https://quarcs-lab.github.io/macro102-hub"
    icon_pack: ai
    icon: open-data
  - name: "Libro"
    url: "https://quarcs-lab.github.io/macro102-site/"
    icon_pack: fas
    icon: book
  - name: "Videos con IA"
    url: "https://quarcs-lab.github.io/macro102-hub/videos.html"
    icon_pack: fas
    icon: video
  - name: "Pódcasts de IA"
    url: "https://quarcs-lab.github.io/macro102-hub/podcasts"
    icon_pack: fas
    icon: headphones
  - name: "Cuaderno de Gemini"
    url: "https://quarcs-lab.github.io/macro102-hub/tutors.html"
    icon_pack: fas
    icon: comments
  - name: "Para IA"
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
  - name: "Apps de datos"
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
  - name: "Apps de figuras"
    url: "https://quarcs-lab.github.io/macro102-hub/figure-apps.html"
    icon_pack: fas
    icon: sliders-h
  - name: "Biblioteca de Python"
    url: "https://quarcs-lab.github.io/pymacro102/"
    icon_pack: fab
    icon: python
  - name: "Programa en Spotify"
    url: "https://open.spotify.com/show/5MpdN8gos8te393uEr4ooK"
    icon_pack: fab
    icon: spotify
---

¿Por qué ha mejorado tanto el nivel de vida y por qué algunos países siguen siendo mucho más ricos que otros? ¿Qué ocurre con la producción, el desempleo y la inflación durante una recesión? **Ciencia de datos y modelos macroeconómicos** aborda estas preguntas poniendo datos reales y modelos operativos al alcance del lector.

Este libro abierto en línea de **Carlos Mendez**, cuyo título original es *Data Science and Macroeconomic Models: An AI-powered Python companion to intermediate macroeconomics*, acompaña con Python a *Macroeconomics* (2024), de Charles I. Jones. Sus **21 capítulos** siguen los títulos y el orden del texto de Jones, mientras que **nueve apéndices** avanzan desde las herramientas prácticas hasta el crecimiento económico y la estimación avanzada de modelos. Puede leer el razonamiento económico en Jones y después utilizar el cuaderno correspondiente para investigar la evidencia y explorar el modelo. Es un complemento independiente, con código y gráficos propios, sin afiliación ni respaldo del autor o de la editorial del texto.

## El ciclo del libro

El prefacio parte de una idea sencilla: las explicaciones económicas deben responder a los hechos. Un patrón general que persiste entre países o a lo largo del tiempo se convierte en un **hecho estilizado**, algo que un modelo útil debe ayudar a explicar. Estos patrones pueden revisarse cuando aparecen nuevos datos o cambia la muestra.

Cada capítulo recorre el mismo ciclo de aprendizaje: **datos → exploración → hechos estilizados → modelo → comparación con los datos → revisión**. Los tres primeros pasos desarrollan las habilidades de ciencia de datos necesarias para encontrar un patrón. Los tres siguientes evalúan si un modelo puede explicarlo. Una discrepancia conduce de nuevo a los datos con una pregunta más precisa o al modelo con una explicación mejor.

<figure style="width:min(1130px,calc(100vw - 40px));max-width:none;position:relative;left:50%;transform:translateX(-50%);">
  <a href="learning-cycle.svg">
    <img src="learning-cycle.svg" alt="Ciclo de aprendizaje: datos → exploración → hechos estilizados → modelo → comparación con datos → revisión. La revisión vuelve a los datos con una pregunta más precisa o al modelo con una idea mejor." width="1130" height="176" loading="lazy" decoding="async" style="width:100%;height:auto;">
  </a>
  <figcaption>Figura original del ciclo de aprendizaje del prefacio: el azul representa la ciencia de datos y el verde la modelización macroeconómica. <a href="learning-cycle.svg">Abra la figura a tamaño completo</a>. <a href="https://quarcs-lab.github.io/macro102-site/#the-cycle-of-the-book">Fuente: prefacio del libro</a> · CC BY-NC 4.0.</figcaption>
</figure>

El objetivo es aprender tanto de los aciertos de un modelo como de sus límites. El modelo de Solow, por ejemplo, ayuda a explicar las diferencias de prosperidad, mientras que la economía de las ideas aborda el crecimiento sostenido. En el apéndice H, la comparación se convierte en estimación: los datos permiten elegir parámetros y evaluar el ajuste del modelo.

## Qué puede hacer

- **Investigar los datos.** Consulte observaciones, amplíe un período, compare países y cambie variables. Las fuentes públicas incluyen FRED, el Banco Mundial, el FMI, la OCDE y la Penn World Table; el apéndice B explica cómo obtener los datos por su cuenta.
- **Consultar cualquier economía.** Las páginas [PWT Snapshots](https://quarcs-lab.github.io/macro102-site/apps/pwt-snapshots.html), [WEO Snapshots](https://quarcs-lab.github.io/macro102-site/apps/weo-snapshots.html) y [GMD Snapshots](https://quarcs-lab.github.io/macro102-site/apps/gmd-snapshots.html) muestran el largo plazo, el corto plazo y la historia registrada de casi cualquier país. [Bolivia in the Data](https://quarcs-lab.github.io/macro102-site/apps/bolivia-data.html) abre los gráficos de datos del libro con una economía en desarrollo ya dibujada.
- **Seguir la economía mientras cambia.** El [Macro Digest](https://quarcs-lab.github.io/macro102-hub/digest.html) semanal lee noticias recientes a través de los modelos del libro. El [Macro Tracker](https://quarcs-lab.github.io/macro102-hub/tracker.html) muestra indicadores recientes de Estados Unidos, la zona del euro, Japón, China, Bolivia y Chile.
- **Explorar los modelos.** Mueva controles deslizantes para cambiar parámetros, introduzca un choque o edite una ecuación en Python. Explore la producción y el crecimiento, el mercado laboral y la inflación, la política monetaria, las crisis financieras y las relaciones entre las economías nacionales e internacionales. La biblioteca de Python [pymacro102](https://quarcs-lab.github.io/pymacro102/) ofrece los principales modelos del libro como funciones listas para usar: una línea de código dibuja un gráfico interactivo, y usted también puede escribir las ecuaciones.
- **Ver juntos el razonamiento y el código.** Los capítulos construyen un modelo desde sus supuestos hasta sus predicciones y después presentan gráficos con un objetivo, el código que los genera y orientaciones para interpretarlos. Los ejercicios «Su turno» invitan a modificar los datos o el modelo e interpretar el resultado.
- **Usar la IA con criterio.** Un asistente puede explicar o modificar código, pero un programa que funciona puede responder a la pregunta económica equivocada. El prefacio invita a comprobar los resultados y evaluar la evidencia personalmente.

## Materiales de aprendizaje para cada capítulo

El texto y el código son solo el comienzo. Cada uno de los 21 capítulos se ofrece ahora en varios formatos, para que pueda leer, ver, escuchar, practicar y evaluarse. Los botones al inicio de cada capítulo abren la mayoría de estos materiales.

- **[Videos de presentación](https://quarcs-lab.github.io/macro102-hub/videos.html).** Una voz de IA presenta las diapositivas de clase en unos 15 minutos, mientras los gráficos se construyen y los controles se mueven. El video hace pausas para que usted prediga lo que sigue.
- **[Pódcasts de IA](https://quarcs-lab.github.io/macro102-hub/podcasts.html).** Un presentador y un economista conversan sobre el capítulo durante unos 20 minutos, con una transcripción para seguir la lectura. Los episodios también están en [japonés](https://quarcs-lab.github.io/macro102-hub/podcasts-ja.html), cada uno con su página de estudio.
- **Diapositivas de clase y diapositivas interactivas.** Cada capítulo y cada apéndice tiene una presentación con gráficos interactivos. Cada capítulo tiene además una versión con encuestas y otras actividades para responder desde un teléfono o una computadora.
- **Cuestionarios.** La serie de práctica explica cada respuesta de inmediato. La serie de examen tiene preguntas nuevas, y un puntaje de 80 por ciento otorga un certificado.
- **[Apps de datos](https://quarcs-lab.github.io/macro102-hub/data-apps.html) y [Apps de figuras](https://quarcs-lab.github.io/macro102-hub/figure-apps.html).** Estas páginas reúnen los gráficos interactivos de los capítulos sin mostrar código. Cada capítulo tiene una app de datos, y 17 capítulos tienen una app de figuras para sus modelos.
- **[Cuaderno de Gemini](https://quarcs-lab.github.io/macro102-hub/tutors.html).** Este cuaderno compartido tiene como fuentes los 21 capítulos. Responde a sus preguntas a partir de ellos, con citas que puede comprobar. Se necesita una cuenta de Google para usarlo.
- **[Para IA](https://quarcs-lab.github.io/macro102-hub/for-ai.html).** Esta página conecta ChatGPT, Claude y otros asistentes con el libro, para que respondan primero a través de sus capítulos y modelos.

El [sitio web complementario](https://quarcs-lab.github.io/macro102-hub/es/) reúne estos materiales en un solo lugar. Su página de inicio está también en inglés y japonés. Las herramientas de IA ayudaron a elaborar muchos de los materiales, y el prefacio explica cuáles y cómo se usaron.

## Cómo estudiar un capítulo

1. Lea el capítulo correspondiente de Jones para conocer el argumento económico y abra después el capítulo del libro que aparece abajo para explorar el modelo y los gráficos interactivos. Para un primer acercamiento, vea el **video** o escuche el **pódcast**.
2. Siga el enlace al **cuaderno** en Google Colab y seleccione **Runtime → Run all**. Ejecute el código, cambie parámetros y realice los ejercicios. Los capítulos principales no requieren instalación local.
3. Utilice las **diapositivas** del capítulo para una clase o un repaso estructurado del mismo material. Los enlaces siguientes abren las presentaciones reales de cada capítulo.
4. Compare las predicciones del modelo con los datos y explique qué cambió.
5. Responda el **cuestionario**: primero la serie de práctica y después la de examen.

Si está comenzando con Python, empiece por el apéndice A; consulte el apéndice C cuando necesite repasar matemáticas.

## Los capítulos y sus materiales

Los recursos siguen la misma progresión que el libro. **El título abre el capítulo para lectura en línea; Colab abre el cuaderno computacional ejecutable; Video, Pódcast y Cuestionario abren los del capítulo; Diapositivas abre la presentación de clase.** Los materiales enlazados están en inglés.

### Fundamentos: capítulos 1–2

Comience por las preguntas de la macroeconomía y las herramientas para medir la economía.

| Capítulo | Cuaderno | Diapositivas | Video, pódcast, cuestionario |
| --- | --- | --- | --- |
| 1. [Introducción a la macroeconomía](https://quarcs-lab.github.io/macro102-site/notebooks/ch01-introduction-to-macroeconomics.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch01-introduction-to-macroeconomics.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch01/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-1) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-1) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch01.html) |
| 2. [Medición de la macroeconomía](https://quarcs-lab.github.io/macro102-site/notebooks/ch02-measuring-the-macroeconomy.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch02-measuring-the-macroeconomy.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch02/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-2) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-2) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch02.html) |


### El largo plazo: capítulos 3–8

Estudie la producción, la acumulación de capital, las ideas, el mercado laboral y la inflación para comprender la prosperidad a largo plazo.

| Capítulo | Cuaderno | Diapositivas | Video, pódcast, cuestionario |
| --- | --- | --- | --- |
| 3. [Panorama del crecimiento económico a largo plazo](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch03-an-overview-of-long-run-economic-growth.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch03/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-3) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-3) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch03.html) |
| 4. [Un modelo de producción](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch04-a-model-of-production.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch04/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-4) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-4) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch04.html) |
| 5. [El modelo de crecimiento de Solow](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch05-the-solow-growth-model.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch05/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-5) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-5) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch05.html) |
| 6. [Crecimiento e ideas](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch06-growth-and-ideas.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch06/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-6) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-6) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch06.html) |
| 7. [El mercado laboral, los salarios y el desempleo](https://quarcs-lab.github.io/macro102-site/notebooks/ch07-the-labor-market-wages-and-unemployment.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch07-the-labor-market-wages-and-unemployment.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch07/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-7) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-7) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch07.html) |
| 8. [Inflación](https://quarcs-lab.github.io/macro102-site/notebooks/ch08-inflation.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch08-inflation.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch08/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-8) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-8) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch08.html) |


### El corto plazo: capítulos 9–15

Explore las fluctuaciones, las crisis y la política de estabilización, desde la curva IS hasta los modelos de equilibrio general dinámico estocástico.

| Capítulo | Cuaderno | Diapositivas | Video, pódcast, cuestionario |
| --- | --- | --- | --- |
| 9. [Introducción al corto plazo](https://quarcs-lab.github.io/macro102-site/notebooks/ch09-an-introduction-to-the-short-run.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch09-an-introduction-to-the-short-run.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch09/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-9) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-9) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch09.html) |
| 10. [La Gran Recesión y la pandemia de COVID-19: una primera mirada](https://quarcs-lab.github.io/macro102-site/notebooks/ch10-the-great-recession-and-the-covid-19-pandemic-a-first-look.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch10-the-great-recession-and-the-covid-19-pandemic-a-first-look.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch10/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-10) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-10) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch10.html) |
| 11. [La curva IS](https://quarcs-lab.github.io/macro102-site/notebooks/ch11-the-is-curve.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch11-the-is-curve.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch11/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-11) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-11) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch11.html) |
| 12. [Política monetaria y curva de Phillips](https://quarcs-lab.github.io/macro102-site/notebooks/ch12-monetary-policy-and-the-phillips-curve.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch12-monetary-policy-and-the-phillips-curve.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch12/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-12) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-12) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch12.html) |
| 13. [Política de estabilización y marco de oferta y demanda agregadas](https://quarcs-lab.github.io/macro102-site/notebooks/ch13-stabilization-policy-and-the-as-ad-framework.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch13-stabilization-policy-and-the-as-ad-framework.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch13/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-13) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-13) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch13.html) |
| 14. [Crisis financieras y modelo de corto plazo](https://quarcs-lab.github.io/macro102-site/notebooks/ch14-financial-crises-and-the-short-run-model.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch14-financial-crises-and-the-short-run-model.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch14/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-14) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-14) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch14.html) |
| 15. [Modelos DSGE: la frontera de la investigación sobre ciclos económicos](https://quarcs-lab.github.io/macro102-site/notebooks/ch15-dsge-models-the-frontier-of-business-cycle-research.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch15-dsge-models-the-frontier-of-business-cycle-research.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch15/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-15) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-15) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch15.html) |


### Aplicaciones y fundamentos microeconómicos: capítulos 16–20

Conecte los modelos con las decisiones de los hogares y las empresas, la política pública, el comercio y las finanzas internacionales.

| Capítulo | Cuaderno | Diapositivas | Video, pódcast, cuestionario |
| --- | --- | --- | --- |
| 16. [Consumo](https://quarcs-lab.github.io/macro102-site/notebooks/ch16-consumption.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch16-consumption.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch16/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-16) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-16) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch16.html) |
| 17. [Inversión](https://quarcs-lab.github.io/macro102-site/notebooks/ch17-investment.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch17-investment.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch17/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-17) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-17) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch17.html) |
| 18. [El gobierno y la macroeconomía](https://quarcs-lab.github.io/macro102-site/notebooks/ch18-the-government-and-the-macroeconomy.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch18-the-government-and-the-macroeconomy.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch18/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-18) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-18) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch18.html) |
| 19. [Comercio internacional](https://quarcs-lab.github.io/macro102-site/notebooks/ch19-international-trade.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch19-international-trade.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch19/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-19) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-19) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch19.html) |
| 20. [Tipos de cambio y finanzas internacionales](https://quarcs-lab.github.io/macro102-site/notebooks/ch20-exchange-rates-and-international-finance.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch20-exchange-rates-and-international-finance.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch20/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-20) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-20) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch20.html) |


### Mirando hacia adelante: capítulo 21

Considere lo que ha aprendido la macroeconomía y las preguntas que siguen abiertas.

| Capítulo | Cuaderno | Diapositivas | Video, pódcast, cuestionario |
| --- | --- | --- | --- |
| 21. [Reflexiones finales](https://quarcs-lab.github.io/macro102-site/notebooks/ch21-parting-thoughts.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch21-parting-thoughts.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/ch21/) | [Video](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-21) · [Pódcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-21) · [Cuestionario](https://quarcs-lab.github.io/macro102-site/quizzes/ch21.html) |


## Nueve apéndices: herramientas, crecimiento económico y modelos DSGE

Los apéndices siguen ahora tres rutas de aprendizaje complementarias:

- **Herramientas (A–C).** Comience con Colab, Python y el asistente de IA integrado en Colab; aprenda a obtener datos macroeconómicos; y repase las matemáticas mediante cálculos en Python.
- **Crecimiento económico (D–G).** Utilice la Penn World Table para descomponer el crecimiento del PIB y las brechas de ingreso en contribuciones del capital, el trabajo y la productividad. Explore si los países más pobres alcanzan a los más ricos mediante medidas de convergencia; después incorpore capital humano al modelo de Solow y replique el análisis entre países de Mankiw, Romer y Weil (1992). El apéndice G pregunta de dónde provienen las brechas de productividad y estudia el papel de las instituciones.
- **Modelos DSGE (H–I).** Escriba, resuelva y estime modelos macroeconómicos con Snowdrop. El apéndice H incluye la estimación por máxima verosimilitud y métodos bayesianos del modelo neokeynesiano de Ireland (2004) con datos de Estados Unidos. El apéndice I resuelve el modelo estimado de Smets–Wouters y vuelve a calcular las funciones de impulso-respuesta del capítulo 15.

El apéndice B instala sus bibliotecas de datos adicionales en la primera celda de código; H e I instalan Snowdrop en esa celda. **Los nueve apéndices cuentan con cuadernos computacionales y diapositivas de clase.**

| Capítulo | Cuaderno | Diapositivas |
| --- | --- | --- |
| A. [Google Colab y Python con apoyo de IA](https://quarcs-lab.github.io/macro102-site/notebooks/appA-google-colab-and-ai-powered-python.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appA-google-colab-and-ai-powered-python.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/appA/) |
| B. [Acceso a datos macroeconómicos con Python](https://quarcs-lab.github.io/macro102-site/notebooks/appB-accessing-macroeconomic-data-with-python.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appB-accessing-macroeconomic-data-with-python.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/appB/) |
| C. [Repaso de matemáticas para macroeconomía](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appC-math-review-for-macroeconomics.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/appC/) |
| D. [Contabilidad del crecimiento y del desarrollo](https://quarcs-lab.github.io/macro102-site/notebooks/appD-growth-and-development-accounting.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appD-growth-and-development-accounting.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/appD/) |
| E. [Crecimiento y convergencia entre países](https://quarcs-lab.github.io/macro102-site/notebooks/appE-growth-and-convergence-across-countries.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appE-growth-and-convergence-across-countries.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/appE/) |
| F. [Modelo de crecimiento de Solow ampliado](https://quarcs-lab.github.io/macro102-site/notebooks/appF-augmented-solow-growth-model.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appF-augmented-solow-growth-model.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/appF/) |
| G. [Crecimiento e instituciones](https://quarcs-lab.github.io/macro102-site/notebooks/appG-growth-and-institutions.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appG-growth-and-institutions.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/appG/) |
| H. [Modelización DSGE con Python](https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appH-dsge-modeling-with-python.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/appH/) |
| I. [El modelo DSGE de Smets y Wouters](https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.html) | [Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appI-the-dsge-model-of-smets-and-wouters.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro102-site/slides/appI/) |


## A quién se dirige

El libro está dirigido a estudiantes de grado y maestría, autodidactas, personas que aprenden ciencia de datos y buscan aplicaciones económicas, y economistas que desean experiencia práctica con Python. **No se requieren conocimientos previos de programación.** Quienes se interesen por el crecimiento económico pueden explorar los apéndices D–G, mientras que H–I conectan los modelos macroeconómicos con su solución y estimación.

Comience por el [prefacio](https://quarcs-lab.github.io/macro102-site/), elija uno de los capítulos anteriores o empiece por el apéndice A si los cuadernos computacionales son nuevos para usted.
