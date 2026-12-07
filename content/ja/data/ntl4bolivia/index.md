---
data_type: repository
region: bolivia
date: "2026-12-07T00:00:00Z"
external_link: ""
image:
  caption: ""
  focal_point: Center
summary: ボリビアの343の自治体の夜間光を、3つの時間スケールで提供します。年次（1992–2024年）と月次（1992年4月以降）は6つのデータセットで、日次（2012年以降）はGoogle Earth Engineのアプリで利用できます。インタラクティブなダッシュボード、データ辞書、問いに応じた指標の選び方のガイドを備えています。
tags:
- spatial
- regional
- python
title: "NTL4Bolivia：ボリビアのサブナショナル夜間光アトラス"
doi: "10.5281/zenodo.24919719"
links:
  - name: "ウェブサイト"
    url: "https://quarcs-lab.github.io/ntl4bolivia/"
    icon_pack: ai
    icon: open-data
  - name: "データ辞書"
    url: "https://quarcs-lab.github.io/ntl4bolivia/dictionary/"
    icon_pack: fas
    icon: book
  - name: "GEEアプリ"
    url: "https://quarcs-lab.github.io/ntl4bolivia/gee-apps/"
    icon_pack: fas
    icon: globe-americas
  - name: "日次アプリ（GEE）"
    url: "https://carlos-mendez.projects.earthengine.app/view/ntl4bolivia-black-marble-daily"
    icon_pack: fas
    icon: moon
  - name: "クイックスタート（Colab）"
    url: "https://colab.research.google.com/github/quarcs-lab/ntl4bolivia/blob/main/notebooks/01_quickstart_python.ipynb"
    icon_pack: fab
    icon: google
url_code: "https://github.com/quarcs-lab/ntl4bolivia"
url_pdf: ""
url_slides: ""
url_video: ""
---

<strong>NTL4Bolivia</strong>（ボリビアのサブナショナル夜間光アトラス）は、ボリビアの343の自治体と先住民族の領域の夜間光を、研究者やアナリストが使いやすい形で、3つの時間スケールで提供します。

- <strong>年次：</strong>4つのデータセット。1992年から2024年までの毎年。
- <strong>月次：</strong>2つのデータセット。1992年4月から2024年12月までの毎月。
- <strong>日次：</strong>2012年1月19日以降の毎晩。[Google Earth Engineのアプリ](https://carlos-mendez.projects.earthengine.app/view/ntl4bolivia-black-marble-daily)で提供します。ボリビアの任意の場所をクリックすると、その周囲の半径1 km、5 km、10 kmの範囲の光を一晩ごとに表示し、系列をCSVファイルでダウンロードできます。このアプリはNASAのBlack Marbleをそのまま表示するビューアーであり、6つのデータセットには含まれません。

6つのデータセットでは、自治体の境界にSDSN Bolivia の2025年版の自治体地図を用いています。各自治体、各県、国全体について、光に関する多くの統計量を提供します。土地全体の平均、人々が住む場所の平均（人口加重平均）、合計、パーセンタイル、最も明るいピクセル、光のある地域に住む人の割合などです。さらにバージョン2.2からは、各自治体の内部で光がどれほど不均等に分布しているかを示す指標も加わりました。実施前に基準を固定した共通の評価により、どの統計量を何に使うべきかを示しています。

夜間光は、夜に電灯がどこにあり、どのように広がっているかを示します。人間活動の代理指標であり、GDP、所得、貧困の代わりにはなりません。

## ダッシュボードを見る

[プロジェクトのウェブサイト](https://quarcs-lab.github.io/ntl4bolivia/)を開くと、インタラクティブなダッシュボードが表示されます。光のシリーズ（オリジナルまたは再調和版）と統計量を選び、1992年から2024年までの年を再生できます。連動する6つのパネルは、同じデータセットと同じ年を示します。衛星のピクセル、そこから計算した自治体の値、県とボリビア全体と比べた1つの自治体の推移、人口に応じた自治体の大きさ、県ごとのすべての自治体、そして最も明るい自治体と最も暗い自治体です。どのパネルでも自治体をクリックすると、その自治体を追跡できます。

さらに、[地図エクスプローラー](https://quarcs-lab.github.io/ntl4bolivia/explore/)では4つの年次データセットを、[月次のページ](https://quarcs-lab.github.io/ntl4bolivia/monthly/)では月と季節の変化を見られます。各自治体には個別のプロファイルもあります（例：[ラパス](https://quarcs-lab.github.io/ntl4bolivia/municipality/020101/)）。[GEEアプリ](https://quarcs-lab.github.io/ntl4bolivia/gee-apps/)のページには、データセットごとの Google Earth Engine のアプリと日次のアプリがあります。データセットのアプリでは、ボリビアの任意の場所をクリックすると、Earth Engine がその周囲の半径1 km、5 km、10 kmの範囲の光を毎年または毎月計算します。

## 6つのデータセット

このプロジェクトは、この期間をカバーする2つの世界規模の夜間光シリーズを取り上げ、それぞれについてオリジナルのデータセット（元データをそのまま自治体単位に集計したもの）と再調和版のデータセットを作成しています。各シリーズは2つの衛星の時代を「継ぎ目」でつないでいます。再調和版のデータセットは、古い時代を新しい時代に自治体ごとに接続し、各接続に95%区間を付けています。

| データセット | 光のシリーズ | 期間 |
|---|---|---|
| [VIIRS-like、オリジナル](https://quarcs-lab.github.io/ntl4bolivia/data/viirs-like-original/) | VIIRS-like（Cheng et al., 2026）、作成者が構築したとおり | 毎年、1992–2024年 |
| [VIIRS-like、再調和版](https://quarcs-lab.github.io/ntl4bolivia/data/viirs-like-reharmonized/) | VIIRS-like、衛星の時代を単位ごとに接続 | 毎年、1992–2024年 |
| [DMSP-like、オリジナル](https://quarcs-lab.github.io/ntl4bolivia/data/dmsp-like-original/) | DMSP-like（Chiovelli et al., 2026）、作成者が構築したとおり | 毎年、1992–2024年 |
| [DMSP-like、再調和版](https://quarcs-lab.github.io/ntl4bolivia/data/dmsp-like-reharmonized/) | DMSP-like、衛星の時代を単位ごとに接続 | 毎年、1992–2024年 |
| [VIIRS-like月次、オリジナル](https://quarcs-lab.github.io/ntl4bolivia/data/viirs-like-monthly-original/) | 月次のVIIRS-like（Cheng et al., 2026）、雲・火災・重複月のフラグ付き | 毎月、1992年4月–2024年12月 |
| [VIIRS-like月次、再調和版](https://quarcs-lab.github.io/ntl4bolivia/data/viirs-like-monthly-reharmonized/) | 月次のVIIRS-like、衛星の時代を単位ごとに接続 | 毎月、1992年4月–2024年12月 |

各データセットは、CSV形式とStata形式のパネルデータとして提供され、県と国全体の集計値、地図、コードブック、手法・品質・注意点に関する文書が付いています。すべての統計量は各単位のピクセルに対して厳密に計算され、独立した実装で検証されています。[データ辞書](https://quarcs-lab.github.io/ntl4bolivia/dictionary/)では、すべての列をわかりやすい言葉で説明しています。

## どの指標を何に使うか

4つの年次データセットの単純平均と人口加重平均は、評価の実施前に作成・固定された[10の基準](https://quarcs-lab.github.io/ntl4bolivia/evaluation/)で評価されました。継ぎ目での連続性、国勢調査やSDGアトラスとの一致、シリーズ間の一致、接続の精度などです。要点は次のとおりです。

- <strong>ある年の水準：</strong>オリジナルのデータセットの単純平均を使います（全体としては、VIIRS-likeオリジナルの `ntl_mean`）。
- <strong>1つの衛星の時代の中での成長：</strong>各シリーズのオリジナルのデータセットの単純平均を使います。
- <strong>継ぎ目をまたぐ成長（例：1992–2024年）：</strong>推奨できるシリーズはありません。基準が求める検出力で継ぎ目の検定に合格するシリーズがないためです。

[主な発見のページ](https://quarcs-lab.github.io/ntl4bolivia/findings/)では、すべての数値を独立したコードで再計算したうえで、プロジェクトの発見をまとめています。[Learnのセクション](https://quarcs-lab.github.io/ntl4bolivia/learn/)では、[データセット](https://quarcs-lab.github.io/ntl4bolivia/learn/which-dataset/)と[指標](https://quarcs-lab.github.io/ntl4bolivia/learn/which-measure/)の選び方を説明しています。

## 分析を始める

- <strong>データのダウンロード：</strong>[データのページ](https://quarcs-lab.github.io/ntl4bolivia/data/)から入手できます。1つのコマンドですべてを再構築できる再現キットも付いています。
- <strong>Google Colabでノートブックを実行：</strong>[Pythonのクイックスタート](https://colab.research.google.com/github/quarcs-lab/ntl4bolivia/blob/main/notebooks/01_quickstart_python.ipynb)では、パネルを読み込み、統計量を選び、1つの自治体を33年間追跡します。[リポジトリ](https://github.com/quarcs-lab/ntl4bolivia/tree/main/notebooks)には、地図、シリーズの比較、R、ゾーン統計、月次データのノートブックもあります。
- <strong>手法を学ぶ：</strong>ガイド付きのストーリー「[From pixel to panel](https://quarcs-lab.github.io/ntl4bolivia/learn/pixel-to-panel/)」と[手法のページ](https://quarcs-lab.github.io/ntl4bolivia/methods/)で学べます。
- <strong>AIツールで使う：</strong>ウェブサイトは[llms.txt](https://quarcs-lab.github.io/ntl4bolivia/llms.txt)、JSON API、ローカルのMCPサーバーを公開しており、AIアシスタントが発見を読み、データを照会できます（[AI & LLMs](https://quarcs-lab.github.io/ntl4bolivia/ai/)）。

ウェブサイトは英語とスペイン語、ノートブックは英語で提供されています。

## データの引用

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

使用したデータセットと統計量（例：`viirs-like-original`、`ntl_mean`）も明記し、元になった光のシリーズも引用してください。VIIRS-likeは[Cheng et al. (2026)](https://doi.org/10.5194/essd-18-3449-2026)、DMSP-likeは[Chiovelli et al. (2026)](https://doi.org/10.1093/ej/ueaf134)です。DOIはすべてのバージョンを対象とし（[Zenodo](https://doi.org/10.5281/zenodo.24919719)にアーカイブ）、常に最新版を指します。データ、文書、コードは[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja)ライセンスで公開されています。各データセットの引用は[引用のページ](https://quarcs-lab.github.io/ntl4bolivia/cite/)にあります。

*サムネイル：プロジェクトのラスターから描いた、ボリビアの343自治体における2024年の実際のVIIRS-like夜間光（Cheng et al., 2026）です。背景（星座を重ねたテッセレーション）はスクリプトで描いたもので、データは含みません。*
