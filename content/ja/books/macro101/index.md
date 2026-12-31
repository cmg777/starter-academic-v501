---
# book_formatはまだ設定しません。フィルターには「刊行書籍」と「オープンなオンライン書籍」しかないためです。
# dateは年フィルターに2027年と表示するためのもので、日付は仮のものです。
authors:
- admin
date: "2027-01-01T00:00:00Z"
publishDate: "2026-12-31T00:00:00Z"
book_updated: "2026-12-31T15:18:25+09:00"
external_link: ""
image:
  caption: ""
  focal_point: Smart
summary: "2027年刊行予定。直感的な物語、印象に残るデータの可視化、そして楽しく動かせるインタラクティブなモデルを通じて、マクロ経済学の主要なモデルを学びます。全16章は小さな架空の島から始まり、実際の国々へと広がります。経済学やPythonの予備知識は必要ありません。本書のウェブサイトでは、授業用スライド、ノートブック、マインドマップをすでに無料で公開しています。"
tags:
- python
- macroeconomics
- data-science
title: "入門マクロ経済学"
subtitle: "インタラクティブなPythonアプローチ"
links:
  - name: "ウェブサイト"
    url: "https://quarcs-lab.github.io/macro101-hub/"
    icon_pack: ai
    icon: open-data
  - name: "Pythonライブラリ"
    url: "https://quarcs-lab.github.io/pymacro101/"
    icon_pack: fab
    icon: python
  - name: "最初のノートブック（Colab）"
    url: "https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/start-here.ipynb"
    icon_pack: fab
    icon: google
  - name: "GitHub"
    url: "https://github.com/quarcs-lab/pymacro101"
    icon_pack: fab
    icon: github
---

なぜ豊かな国があるのでしょうか。なぜ経済の成長はしばらく止まることがあるのでしょうか。なぜ物価は上がるのでしょうか。そして、国々はどのようにつながっているのでしょうか。『**入門マクロ経済学**』は、マクロ経済学を初めて学ぶ大学1年生に向けて、この4つの大きな問いに答えます。

著者は**Carlos Mendez**、原題は *Introductory Macroeconomics: An Interactive Python Approach* です。**2027年に英語で刊行される予定です。** [本書のウェブサイト](https://quarcs-lab.github.io/macro101-hub/)はすでに公開されており、全16章の授業用スライド、ノートブック、マインドマップを無料で利用できます。刊行を待たずに、今日から学び始めることができます。

## 互いに支え合う3つの考え方

本書の出発点は、シンプルな信念です。**直感的な物語、印象に残るデータの可視化、そして学生が楽しく動かせるインタラクティブなモデル**があれば、マクロ経済学はもっとよく理解できます。それぞれが単独でも役立ちますが、組み合わせるとさらに大きな助けになります。

- **直感的な物語。** 各章は、1つの物語と2つの問いから始まります。嵐が島の道具の大半を壊します。パン屋が値段を消し、もっと高い値段を書きます。豊かな隣の島から、靴を満載した船がやって来ます。
- **インタラクティブなモデル。** 数値を1つ変えると、グラフが動き、その理由が見えてきます。重要な方程式も学びます。ただし、ほとんどの章では、主要な方程式を見る前に、グラフを動かし、具体例を手で計算します。
- **印象に残るデータの可視化。** モデルは、現実のデータと合っていなければなりません。実際の国々を描いた図を見れば、モデルがどこで当てはまり、どこで当てはまらないかが一目で分かります。

つまり、物語が問いを示し、モデルが1つの答えを示し、データがその答えをどこまで信頼できるかを教えてくれます。

## 1つの小さな島と、たくさんの実際の国々

物語の多くは、架空の島**Islandia**（アイランディア）を舞台にしています。第1章の島には、100人の住民と、船、網、作業場など800の道具があります。数値が小さいので、手計算で確かめられます。読み進めるにつれて、島には研究者、中央銀行、公的債務が加わり、豊かな隣の島から船もやって来ます。

架空の島だけでは十分ではありません。そこで、各章では実際の国々にも目を向けます。最初のページではボリビアと日本を比べます。その後もエジプト、ガーナ、ベトナム、ノルウェーなど多くの国が登場し、140か国以上を一度に示すグラフもあります。

<figure style="width:min(1130px,calc(100vw - 40px));max-width:none;position:relative;left:50%;transform:translateX(-50%);">
  <a href="mind-map-chapter-4.webp">
    <img src="mind-map-chapter-4.webp" alt="第4章のマインドマップ（英語）。道具を増やし続ければIslandiaは永遠に成長できるかを問います。3つの枝は、道具の蓄積と損耗、道具8と所得4の静止点、そして貯蓄とキャッチアップです。貯蓄を増やすと所得は4から4.9に上がり、その後成長は止まります。" width="1671" height="941" loading="lazy" decoding="async" style="width:100%;height:auto;">
  </a>
  <figcaption>第4章「資本の蓄積とキャッチアップ」のマインドマップ（英語）です。<a href="https://quarcs-lab.github.io/macro101-hub/">本書のウェブサイト</a>には、すべての章のマインドマップがあります。<a href="mind-map-chapter-4.webp">原寸のマップを開く</a></figcaption>
</figure>

## 予測し、動かし、説明する

本書で最も大切な習慣は、3つのステップです。

1. **予測する。** どうなると思うかを書き留めます。
2. **動かす。** スライダーを1つ動かし、グラフを見ます。
3. **説明する。** 何が起こったかを自分の言葉で説明します。

予測が外れても、失敗ではありません。どこに学ぶべきことがあるかを、はっきり教えてくれるからです。

スライダー付きのグラフは、本書のために作られた無料のPythonライブラリ[pymacro101](https://quarcs-lab.github.io/pymacro101/)によるものです。そのほとんどは、短いPythonコード1行で開きます。第2章からは、紙に書くのとほぼ同じ形で方程式を入力し、自分でもモデルを作ります。こうして、経済について考えながら、Pythonも少しずつ身に付きます。

## 本書の内容

本書は**5部**構成の**全16章**で、**196点の図**を収めています。各章の終わりには練習問題があり、第16章の最後の問題は、実際の国についてのプロジェクトです。

以下の表では、**章のタイトルは本書のウェブサイトにある各章のページ、Colabはノートブック、スライドは授業用スライドを開きます**。いずれも無料で、英語の教材です。

### 準備：第1章と第2章

4つの大きな問いを立て、経済全体を数値で表す方法を示します。

| 章 | ノートブック | スライド |
| --- | --- | --- |
| 1. [大きな問い](https://quarcs-lab.github.io/macro101-hub/#chapter-1) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/start-here.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-1) |
| 2. [数値からモデルへ](https://quarcs-lab.github.io/macro101-hub/#chapter-2) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/count-an-economy.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-2) |

### 長期：第3章から第7章

道具と新しいアイデアがどのように所得を高めるか、雇用と賃金がどのように決まるか、そしてなぜお金の価値が下がるかを説明します。

| 章 | ノートブック | スライド |
| --- | --- | --- |
| 3. [なぜ多く生産する国があるのか](https://quarcs-lab.github.io/macro101-hub/#chapter-3) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-production-model.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-3) |
| 4. [資本の蓄積とキャッチアップ](https://quarcs-lab.github.io/macro101-hub/#chapter-4) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-model-of-saving.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-4) |
| 5. [新しいアイデアが成長を支える仕組み](https://quarcs-lab.github.io/macro101-hub/#chapter-5) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-model-of-ideas.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-5) |
| 6. [雇用と賃金](https://quarcs-lab.github.io/macro101-hub/#chapter-6) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-model-of-jobs.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-6) |
| 7. [お金の価値が下がるとき](https://quarcs-lab.github.io/macro101-hub/#chapter-7) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/try-the-model-of-money.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-7) |

### 短期：第8章から第13章

良い年と悪い年を追い、中央銀行と政府に何ができるかを示します。

| 章 | ノートブック | スライド |
| --- | --- | --- |
| 8. [良い時期と悪い時期](https://quarcs-lab.github.io/macro101-hub/#chapter-8) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/good-and-bad-years.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-8) |
| 9. [金利が支出を動かす仕組み](https://quarcs-lab.github.io/macro101-hub/#chapter-9) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/interest-rates-and-spending.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-9) |
| 10. [中央銀行による経済のかじ取り](https://quarcs-lab.github.io/macro101-hub/#chapter-10) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/run-the-central-bank.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-10) |
| 11. [物価上昇が加速し、減速する理由](https://quarcs-lab.github.io/macro101-hub/#chapter-11) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/when-prices-speed-up.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-11) |
| 12. [ショックと回復](https://quarcs-lab.github.io/macro101-hub/#chapter-12) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/when-a-shock-hits.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-12) |
| 13. [政府が借金をするとき](https://quarcs-lab.github.io/macro101-hub/#chapter-13) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/can-a-government-borrow-forever.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-13) |

### 国際経済：第14章と第15章

貿易と通貨の価値を取り上げます。

| 章 | ノートブック | スライド |
| --- | --- | --- |
| 14. [国々が貿易をする理由](https://quarcs-lab.github.io/macro101-hub/#chapter-14) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/what-can-an-island-sell.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-14) |
| 15. [通貨の価値](https://quarcs-lab.github.io/macro101-hub/#chapter-15) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/what-is-a-coin-worth.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-15) |

### 総合：第16章

最後の部ではモデルを1つにまとめ、あなたがIslandiaを20年間運営します。

| 章 | ノートブック | スライド |
| --- | --- | --- |
| 16. [経済全体を動かす](https://quarcs-lab.github.io/macro101-hub/#chapter-16) | [Colab](https://colab.research.google.com/github/quarcs-lab/pymacro101/blob/main/notebooks/run-the-whole-economy.ipynb) | [スライド](https://quarcs-lab.github.io/macro101-hub/#slides-16) |

## 今日から無料で使える教材

本書の刊行は2027年ですが、次の教材はすぐに利用できます。

- **[本書のウェブサイト](https://quarcs-lab.github.io/macro101-hub/)。** 章ごとのページに、短い要約、マインドマップ、動かせるモデルがあります。第4章の暫定版は、全文を読むことができます。
- **授業用スライド。** 各章に、90分の授業1回分のスライドがあります。スライドの中のグラフも動きます。
- **ノートブック。** 各章に、プログラムを実行できるウェブページである公開ノートブックがあります。必要なのはブラウザとGoogleアカウントだけで、インストールは不要です。
- **[pymacro101](https://quarcs-lab.github.io/pymacro101/)。** 本書のモデルとデータを収めたPythonライブラリです。コードは[GitHub](https://github.com/quarcs-lab/pymacro101)で公開しています。

## 対象読者

本書は、**マクロ経済学を初めて学ぶ大学1年生**のための本です。経済学の知識も、Pythonの経験も必要ありません。方程式には基本的な代数だけを使い、微分積分は使いません。一歩ずつ最初から説明するので、独学の方にも適しています。

本書は、**授業を担当する先生方**にも役立ちます。各章は1つの物語と2つの問いから始まるので、そのまま授業の導入に使えます。章は前の章の内容を踏まえて進み、1週間に1章のペースが理想的です。

## 最初の一歩と、その次の一歩

本書は最初の一歩です。次の一歩は、同じ島を舞台に、同じモデルをより深く学ぶ[『中級マクロ経済学：インタラクティブなPythonアプローチ』](/ja/books/macro102/)です。本書では、要点に絞り、より直感的に説明します。

本書のコードの作成、各章の草稿の執筆、挿絵の制作には、人工知能を活用しました。内容はすべて著者が見直しており、その責任は著者にあります。

次はあなたの番です。[本書のウェブサイト](https://quarcs-lab.github.io/macro101-hub/)を開き、問いを1つ選んで、最初の予測を立ててみてください。
