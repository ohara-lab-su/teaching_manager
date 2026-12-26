# Teaching Manager

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/teaching_manager/en/)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://ohara-lab-su.github.io/teaching_manager/ja/)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Fteaching_manager-181717?logo=github)](https://github.com/ohara-lab-su/teaching_manager/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/teaching_manager/ja/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/)
Teaching Manager はロボットの教示点を GUI で登録し、実験プログラムから
P 番号で呼び出すためのツールである。GUI と実験プログラムが同じ制御実体を
参照することで、教示した位置をそのまま実験に使える。

- 設計変更の経緯と各クラスの役割は [概要・構成](overview.md)。
- ローカル版とクライアント版の起動方法は [導入・起動](quickstart.md)。
- 設定を読む場所とデータの保存先は [教示点の保存と装置側との同期](storage.md)。

```{toctree}
:maxdepth: 2
:caption: 目次

overview
quickstart
gui
python_api
storage
api
```

## 版別の変更点

**Version 0.2.2**

Python 3.7〜3.9 で型注釈の評価により GUI をインポートできない問題を修正しました。
0.2.0 で、教示点の管理を制御実体に任せる構成を同梱 UR 例に採用しました。0.2.1 は、その構成で GUI の保存操作も制御実体の設定済み JSON に反映します。
