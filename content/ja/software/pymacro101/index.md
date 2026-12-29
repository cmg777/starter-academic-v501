---
date: "2026-12-27T00:00:00Z"
external_link: ""
image:
  caption: ""
  focal_point: Smart
summary: "人々がもっと貯蓄すると、あるいは中央銀行が金利を上げると、経済はどうなるのでしょうか？pymacro101は、インタラクティブなグラフ、短いレッスン、実際のデータを使い、経済を動かして答えを確かめられるPythonライブラリです。"
tags:
- python
- macroeconomics
title: "pymacro101"

links:
  - name: "ウェブサイト"
    url: "https://quarcs-lab.github.io/pymacro101/"
    icon_pack: ai
    icon: open-data
  - name: "クイックスタート（Colab）"
    url: "https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/start-here.ipynb"
    icon_pack: fab
    icon: google
  - name: "レッスン"
    url: "https://quarcs-lab.github.io/pymacro101/lessons/"
    icon_pack: fas
    icon: graduation-cap
  - name: "モデル"
    url: "https://quarcs-lab.github.io/pymacro101/models/"
    icon_pack: fas
    icon: layer-group
  - name: "実際のデータ"
    url: "https://quarcs-lab.github.io/pymacro101/facts/gallery.html"
    icon_pack: fas
    icon: chart-line
  - name: "教員向け"
    url: "https://quarcs-lab.github.io/pymacro101/teachers.html"
    icon_pack: fas
    icon: chalkboard-teacher
  - name: "API リファレンス"
    url: "https://quarcs-lab.github.io/pymacro101/reference/"
    icon_pack: fas
    icon: book
  - name: "AI / LLM 向け"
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

**動かして学ぶマクロ経済モデルを、Pythonで。**

`pymacro101` は、マクロ経済学の入門コースのためのPythonライブラリです。どのグラフにも、モデルの数値ごとにスライダーが付いています。学生は経済を動かし、何が起こるかを観察します。このライブラリには、**20のモデル**、**20のレッスン**、そして**実際の国々のデータを扱う49の関数**が収められています。すべてのレッスンはGoogle Colabで開きます。必要なのはブラウザだけで、Pythonの経験は要りません。なお、レッスンとウェブサイトは英語です。

## まず経済学を発見する

各レッスンは、方程式ではなく、問いや短い物語から始まります。学生はまず、何が起こるかを**予測**します。次に、スライダーまたは1行のコードで**試し**ます。最後に、答えを自分の予測と**比べ**ます。こうして、方程式を学ぶ前に経済学を発見できます。

## 変化を1ステップずつ見る

ほとんどのモデルでは、変化を[ステップごと](https://quarcs-lab.github.io/pymacro101/graphs-and-tables.html#steps)に説明することもできます。学生はスライダーを1つ動かし、**Step by step**、続いて **Next** を押します。すると、線のシフト、線に沿った動き、新しい均衡などが、1つずつグラフに示されます。年を追うモデルでは、ステップは1年ごとに続きます。こうして学生は、結果だけでなく、経済がそこに至るまでの道筋も確認できます。

## 2つの使い方

どのモデルにも2つの形があります。どちらも同じ数値と同じグラフを示します。

**学ぶ（Learn）**：学生は方程式を[通常の数学の書き方](https://quarcs-lab.github.io/pymacro101/equations.html)で入力し、計算の各ステップを確認します。

**シミュレーションする（Simulate）**：学生はいくつかの数値を指定するだけで、同じ結果を1行で得られます。

## 機能の概要

**[はじめの一歩](https://quarcs-lab.github.io/pymacro101/lessons/start-here.html)**：経済についての4つの大きな問いと、国が1年間に生産するもの。

**[長期の成長](https://quarcs-lab.github.io/pymacro101/lessons/try-the-production-model.html)**：生産、貯蓄、アイデア。なぜ豊かな国があるのでしょうか。ほかの国は追いつけるのでしょうか。[連動する4つのグラフの物語](https://quarcs-lab.github.io/pymacro101/lessons/boats-or-ideas.html)では、船とアイデアのどちらの贈り物が長く役立つかを考えます。

**[雇用・貨幣・物価](https://quarcs-lab.github.io/pymacro101/lessons/try-the-model-of-jobs.html)**：失業、賃金、ローン、インフレーション。

**[良い年と悪い年](https://quarcs-lab.github.io/pymacro101/lessons/good-and-bad-years.html)**：金利、支出、ショック、そして中央銀行の仕事。

**[政府](https://quarcs-lab.github.io/pymacro101/lessons/can-a-government-borrow-forever.html)**：公的債務と、それを誰が支払うのか。

**[貿易と通貨](https://quarcs-lab.github.io/pymacro101/lessons/what-can-an-island-sell.html)**：国々が互いに何を売り、その通貨にどれだけの価値があるのか。

**[経済全体](https://quarcs-lab.github.io/pymacro101/lessons/run-the-whole-economy.html)**：すべての部分を1つにまとめ、ゲームも用意しています。学生は20年間、中央銀行の役を務めます。毎年、新しいニュースが届きます。

**[実際のデータ](https://quarcs-lab.github.io/pymacro101/facts/)**：インフレーションから通貨危機まで、テーマごとに1つの関数があります。学生は国と年を選びます。[ギャラリー](https://quarcs-lab.github.io/pymacro101/facts/gallery.html)では、49のグラフをすべて見られます。データは、Penn World Table、Maddison Project Database、世界開発指標（World Development Indicators）などの[公開データ](https://quarcs-lab.github.io/pymacro101/data.html)に基づいています。

## 使用例

1行でモデルを描き、スライダーを動かします。

```python
import pymacro101 as pm

pm.saving(k=1).plot()   # saving, wear, and the way to the resting point
```

数値を1つ変えると、その後に起こることをグラフが説明します。

```python
pm.saving(k=1).change(s=0.3).plot(steps=True)   # people save more: what happens next?
```

同じモデルを自分で書き、各ステップを確認します。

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

実際の国々を見たり、中央銀行になったりできます。

```python
# inflation in three countries
pm.facts.inflation(["Bolivia", "Peru", "Japan"], since=1992).plot()

# 20 years as the central bank
pm.economy(surprises=7).plot("game")
```

どの関数にも、[リファレンス](https://quarcs-lab.github.io/pymacro101/reference/)のページと専用の短いColabノートブックがあります。

## インストール

Google Colabでは、お使いのコンピュータに何もインストールする必要はありません。各レッスンの最初のセルがライブラリを読み込みます。ご自身のコンピュータで使う場合は、Python 3.11以上が必要です。

```bash
pip install git+https://github.com/quarcs-lab/pymacro101@f24b053172c3ce775870bf95934194e3548098d5
```

このコマンドは、すべてのレッスンが読み込むものと同じバージョン0.26.0をインストールします。そのため、授業で使うグラフの数値は変わりません。最新版を使う場合は、`@` とそれ以降をすべて省いてください。

## 授業での活用

教員は、1つのグラフを5分間だけ使うことも、1回の授業で1つのレッスン全体を使うこともできます。[教員向けページ](https://quarcs-lab.github.io/pymacro101/teachers.html)では、レッスンの順序の例と、クラス全体で行うゲームを紹介しています。スライド、配布資料、試験のためにグラフを保存する方法も説明しています。

## 2冊の書籍とともに

このライブラリは、現在準備中の書籍 **Introductory Macroeconomics: An Interactive Data Science Approach** に付属するものです。また、[データサイエンスとマクロ経済モデル](/ja/books/macro102/)の[モデルのグラフの一部](https://quarcs-lab.github.io/pymacro101/macro102.html)を、スライダー付きで描きます。こちらの書籍は次の段階にあたり、中級マクロ経済学のコースに対応しています。

## 謝辞

`pymacro101` は [QuaRCS Lab](https://quarcs-lab.org) で開発されています。グラフには [Plotly](https://plotly.com/python/)、表には [Great Tables](https://posit-dev.github.io/great-tables/) を使用しています。コードはMITライセンスで、データには[それぞれのライセンス](https://quarcs-lab.github.io/pymacro101/data.html)が適用されます。お仕事や研究でこのライブラリをお使いの際は、[引用](https://github.com/quarcs-lab/pymacro101/blob/main/CITATION.cff)をお願いします。

これは初期のバージョンのため、名称が変わる可能性があります。新しい内容は[変更履歴](https://quarcs-lab.github.io/pymacro101/changelog.html)に記載しています。ご提案や修正のご連絡は、[GitHub](https://github.com/quarcs-lab/pymacro101/issues) でお待ちしています。
