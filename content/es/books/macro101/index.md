---
# Sin book_format por ahora: el filtro solo distingue libros publicados y libros abiertos en línea.
# date da el año 2027 en el filtro. El día es solo provisional.
authors:
- admin
date: "2027-01-01T00:00:00Z"
publishDate: "2026-12-31T00:00:00Z"
book_updated: "2026-12-31T15:18:25+09:00"
external_link: ""
image:
  caption: ""
  focal_point: Smart
summary: "Próxima publicación en 2027. Descubra los modelos clave de la macroeconomía con historias intuitivas, visualizaciones de datos impactantes y modelos interactivos con los que da gusto jugar. Los 16 capítulos comienzan en una pequeña isla imaginaria y luego viajan a países reales. No necesita saber economía ni Python. El sitio web del libro ya ofrece gratis diapositivas de clase, cuadernos y mapas mentales."
tags:
- python
- macroeconomics
- data-science
title: "Introducción a la macroeconomía"
subtitle: "Un enfoque interactivo con Python"
links:
  - name: "Sitio web"
    url: "https://quarcs-lab.github.io/macro101-hub/"
    icon_pack: ai
    icon: open-data
  - name: "Biblioteca de Python"
    url: "https://quarcs-lab.github.io/pymacro101/"
    icon_pack: fab
    icon: python
  - name: "Primer cuaderno (Colab)"
    url: "https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/start-here.ipynb"
    icon_pack: fab
    icon: google
  - name: "GitHub"
    url: "https://github.com/quarcs-lab/pymacro101"
    icon_pack: fab
    icon: github
---

¿Por qué algunos países son ricos? ¿Por qué las economías dejan de crecer por un tiempo? ¿Por qué suben los precios? ¿Y cómo están conectados los países? **Introducción a la macroeconomía** responde a estas cuatro grandes preguntas para estudiantes de primer año de macroeconomía.

El libro es obra de **Carlos Mendez**, y su título original es *Introductory Macroeconomics: An Interactive Python Approach*. **Se publicará en 2027**, en inglés. El [sitio web del libro](https://quarcs-lab.github.io/macro101-hub/) ya está abierto, con diapositivas de clase, cuadernos y mapas mentales gratuitos para los 16 capítulos. Así, usted puede comenzar a aprender hoy, antes de que se publique el libro.

## Tres ideas que trabajan juntas

Este libro parte de una convicción sencilla. Podemos comprender mejor la macroeconomía mediante **historias intuitivas, visualizaciones de datos impactantes y modelos interactivos con los que los estudiantes disfruten jugando**. Cada una de estas ideas ayuda por sí sola, pero ayudan más cuando trabajan juntas.

- **Historias intuitivas.** Cada capítulo comienza con una historia y dos preguntas. Una tormenta rompe la mayoría de las herramientas de una isla. Alguien borra el precio del pan y escribe uno más alto. Un barco lleno de zapatos llega desde un vecino rico.
- **Modelos interactivos.** Usted cambia un número, ve cómo se mueve el gráfico y comienza a entender por qué. Las ecuaciones clave también están aquí. Sin embargo, en la mayoría de los capítulos usted mueve un gráfico y calcula un caso a mano antes de ver la ecuación principal.
- **Visualizaciones de datos impactantes.** Un modelo tiene que coincidir con la evidencia. Una imagen de países reales muestra de un vistazo dónde funciona un modelo y dónde falla.

Así, la historia plantea una pregunta, el modelo ofrece una posible respuesta y los datos nos dicen hasta qué punto podemos confiar en ella.

## Una pequeña isla y muchos países reales

La mayoría de las historias ocurre en **Islandia**, una isla imaginaria que no debe confundirse con el país europeo. En el primer capítulo tiene 100 habitantes y 800 herramientas, como botes, redes y talleres. Los números son pequeños, de modo que usted puede comprobarlos a mano. A medida que avanza el libro, la isla gana investigadores, un banco central, una deuda pública y barcos de un vecino rico.

Una isla inventada no basta, por lo que cada capítulo también mira a países reales. La primera página compara Bolivia con Japón. Otras páginas visitan Egipto, Ghana, Vietnam, Noruega y muchos otros lugares, y algunos gráficos muestran más de 140 países a la vez.

<figure style="width:min(1130px,calc(100vw - 40px));max-width:none;position:relative;left:50%;transform:translateX(-50%);">
  <a href="mind-map-chapter-4.webp">
    <img src="mind-map-chapter-4.webp" alt="Mapa mental del capítulo 4, en inglés. Pregunta si construir más herramientas puede hacer crecer a Islandia para siempre. Tiene tres ramas: cómo se construyen y se pierden las herramientas; el punto de reposo, con 8 herramientas y un ingreso de 4; y el ahorro y la convergencia, donde más ahorro eleva el ingreso de 4 a 4.9 y luego el crecimiento se detiene." width="1671" height="941" loading="lazy" decoding="async" style="width:100%;height:auto;">
  </a>
  <figcaption>El mapa mental del capítulo 4, sobre la acumulación de capital (en inglés). Cada capítulo tiene un mapa como este en el <a href="https://quarcs-lab.github.io/macro101-hub/">sitio web del libro</a>. <a href="mind-map-chapter-4.webp">Abra el mapa a tamaño completo</a>.</figcaption>
</figure>

## Predecir, mover y explicar

El hábito más importante de este libro tiene tres pasos.

1. **Predecir.** Escriba lo que espera.
2. **Mover.** Mueva un control deslizante y observe el gráfico.
3. **Explicar.** Diga con sus propias palabras lo que ocurrió.

Una predicción equivocada no es un fracaso, porque le muestra exactamente dónde puede aprender algo.

Los gráficos con controles deslizantes provienen de [pymacro101](https://quarcs-lab.github.io/pymacro101/), una biblioteca de Python gratuita creada para este libro. Una línea corta de Python abre la mayoría de ellos. A partir del capítulo 2, usted también escribe modelos, con ecuaciones casi iguales a las que escribiría en papel. De este modo, aprende algo de Python mientras piensa en la economía.

## Qué contiene el libro

El libro tiene **16 capítulos** en **cinco partes**, con **196 figuras**. Cada capítulo termina con ejercicios, y el último del capítulo 16 es un proyecto sobre un país real.

En las tablas siguientes, **el título abre la página del capítulo en el sitio web del libro, Colab abre su cuaderno y Diapositivas abre las diapositivas de clase**. Todos estos materiales son gratuitos y están en inglés.

### Preliminares: capítulos 1 y 2

Esta parte plantea las cuatro grandes preguntas y muestra cómo describir toda una economía con números.

| Capítulo | Cuaderno | Diapositivas |
| --- | --- | --- |
| 1. [Las grandes preguntas](https://quarcs-lab.github.io/macro101-hub/#chapter-1) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/start-here.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-1) |
| 2. [De los números a los modelos](https://quarcs-lab.github.io/macro101-hub/#chapter-2) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/count-an-economy.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-2) |

### El largo plazo: capítulos 3 a 7

Esta parte explica cómo las herramientas y las nuevas ideas elevan el ingreso, cómo se determinan los empleos y los salarios, y por qué el dinero pierde valor.

| Capítulo | Cuaderno | Diapositivas |
| --- | --- | --- |
| 3. [Por qué algunos países producen más](https://quarcs-lab.github.io/macro101-hub/#chapter-3) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-production-model.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-3) |
| 4. [Acumular capital y alcanzar a los demás](https://quarcs-lab.github.io/macro101-hub/#chapter-4) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-model-of-saving.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-4) |
| 5. [Cómo las nuevas ideas mantienen vivo el crecimiento](https://quarcs-lab.github.io/macro101-hub/#chapter-5) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-model-of-ideas.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-5) |
| 6. [Empleos y salarios](https://quarcs-lab.github.io/macro101-hub/#chapter-6) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-model-of-jobs.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-6) |
| 7. [Cuando el dinero pierde valor](https://quarcs-lab.github.io/macro101-hub/#chapter-7) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-model-of-money.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-7) |

### El corto plazo: capítulos 8 a 13

Esta parte sigue los años buenos y los malos, y muestra qué pueden hacer al respecto los bancos centrales y los gobiernos.

| Capítulo | Cuaderno | Diapositivas |
| --- | --- | --- |
| 8. [Tiempos buenos y tiempos malos](https://quarcs-lab.github.io/macro101-hub/#chapter-8) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/good-and-bad-years.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-8) |
| 9. [Cómo las tasas de interés mueven el gasto](https://quarcs-lab.github.io/macro101-hub/#chapter-9) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/interest-rates-and-spending.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-9) |
| 10. [Cómo los bancos centrales conducen la economía](https://quarcs-lab.github.io/macro101-hub/#chapter-10) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/run-the-central-bank.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-10) |
| 11. [Por qué los precios se aceleran y se frenan](https://quarcs-lab.github.io/macro101-hub/#chapter-11) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/when-prices-speed-up.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-11) |
| 12. [Choques y recuperaciones](https://quarcs-lab.github.io/macro101-hub/#chapter-12) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/when-a-shock-hits.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-12) |
| 13. [Cuando los gobiernos se endeudan](https://quarcs-lab.github.io/macro101-hub/#chapter-13) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/can-a-government-borrow-forever.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-13) |

### La economía internacional: capítulos 14 y 15

Esta parte estudia el comercio y el valor de una moneda.

| Capítulo | Cuaderno | Diapositivas |
| --- | --- | --- |
| 14. [Por qué comercian los países](https://quarcs-lab.github.io/macro101-hub/#chapter-14) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/what-can-an-island-sell.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-14) |
| 15. [Cuánto vale una moneda](https://quarcs-lab.github.io/macro101-hub/#chapter-15) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/what-is-a-coin-worth.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-15) |

### Síntesis: capítulo 16

La última parte une los modelos, y entonces usted gobierna Islandia durante 20 años.

| Capítulo | Cuaderno | Diapositivas |
| --- | --- | --- |
| 16. [Dirigir toda la economía](https://quarcs-lab.github.io/macro101-hub/#chapter-16) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/run-the-whole-economy.ipynb) | [Diapositivas](https://quarcs-lab.github.io/macro101-hub/#slides-16) |

## Qué puede usar hoy gratis

El libro llegará en 2027, pero no tiene que esperar para usar estos materiales.

- **[Sitio web del libro](https://quarcs-lab.github.io/macro101-hub/).** Tiene una página para cada capítulo, con un breve resumen, un mapa mental y un modelo que se mueve. Allí también puede leer completa una versión preliminar del capítulo 4.
- **Diapositivas de clase.** Cada capítulo tiene una presentación para una clase de 90 minutos. Los gráficos de las diapositivas también se mueven.
- **Cuadernos.** Cada capítulo tiene un cuaderno público, que es una página web donde usted puede ejecutar los programas. Necesita un navegador y una cuenta de Google, y no hay nada que instalar.
- **[pymacro101](https://quarcs-lab.github.io/pymacro101/).** Esta biblioteca de Python reúne los modelos y los datos del libro. Su código está abierto en [GitHub](https://github.com/quarcs-lab/pymacro101).

## Para quién es el libro

Este libro es para **estudiantes de primer año de macroeconomía**. No necesita conocimientos de economía ni saber Python. El álgebra básica es suficiente para las ecuaciones, y no hay cálculo diferencial ni integral. Si estudia por su cuenta, el libro también es para usted, porque explica cada paso desde el comienzo.

El libro también apoya a **docentes**. Cada capítulo comienza con una historia y dos preguntas, de modo que también puede abrir una clase. Los capítulos se apoyan unos en otros, y el ritmo ideal es de un capítulo por semana.

## Un primer paso, y el siguiente

Este libro es un primer paso. El siguiente es [Macroeconomía intermedia: Un enfoque interactivo con Python](/es/books/macro102/), que utiliza la misma isla y estudia los mismos modelos con mayor profundidad. El nuevo libro conserva lo esencial y lo cuenta de una manera más intuitiva.

La inteligencia artificial fue útil para crear el código, redactar los borradores de los capítulos y hacer los dibujos del nuevo libro. Carlos Mendez revisa todo el contenido y asume la responsabilidad por él.

Ahora es su turno. Abra el [sitio web del libro](https://quarcs-lab.github.io/macro101-hub/), elija una pregunta y haga su primera predicción.
