# Teaching Manager

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://github.com/ohara-lab-su/teaching_manager/blob/main/README.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://github.com/ohara-lab-su/teaching_manager/blob/main/README.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Fteaching_manager-181717?logo=github)](https://github.com/ohara-lab-su/teaching_manager/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/teaching_manager/ja/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/)

**Version 0.2.3** — ロボット位置のティーチングとP変数のJSON管理を行うPythonパッケージ／PySide6 GUI。

## インストール

```bash
pip install teaching-manager
```

## 0.2 系の設計

Teaching Manager は、GUI で教示した P 番号を実験プログラムから同じ意味で使うための Python パッケージです。0.1.4 の同梱 UR 例では、現在位置の取得先と教示点を保存する GUI が別々のデータを持っていました。0.2.0 は、起動時に選んだ制御実体が教示点を管理し、GUI と実験プログラムがその教示点を共有する構成へ移行しました。ファイルの所在と装置接続の責任が変わるため、0.1 系から 0.2 系に進めています。

- **サーバー・クライアント**では、サーバーが起動時の設定で教示点を管理し、GUI は同期 DeviceProxy で同じ操作を呼びます。
- **ローカルで DeviceClass を使う場合**は、GUI の起動例が制御実体を生成します。その実体が自身の設定を使い、サーバー構成と同じ教示操作を扱います。
- **GUI が単独で保存する場合**は、起動時の `json_file` が保存先です。省略時は初回保存でフォルダを選びます。Python から JSON だけを扱う場合は `RobotVarManager` を利用できます。

0.2.1 では、GUI の保存ボタンが制御実体の設定済み JSON に書き込み、その絶対パスを表示します。制御クラスに組み込む教示の実装と保存状態は TM の `TeachingData` が管理します。UR では、教示した P10 を同じ `UrCtrl` の `move("P10")` から参照できます。同梱 COBOTTA 例では、従来の装置側 P 変数と終了時の JSON 保存を扱います。 [設計と構成](docs/ja/overview.md) · [教示点の保存](docs/ja/storage.md)

## 起動

`teaching_manager` と使用する装置のパッケージ、`PySide6`、`x_logger` を同じ Python 環境に用意し、リポジトリ直下から機種・接続方式に対応する一つの起動例を実行します。直結では対象装置のサーバーを停止します。クライアント版は稼働中のサーバーを使います。

| 装置 | 直結 | クライアント |
| --- | --- | --- |
| COBOTTA | [teaching_cobotta_gui_local.py](example/teaching_cobotta_gui_local.py) | [teaching_cobotta_gui_client.py](example/teaching_cobotta_gui_client.py) |
| UR | [teaching_ur_gui_local.py](example/teaching_ur_gui_local.py) | [teaching_ur_gui_client.py](example/teaching_ur_gui_client.py) |

各ファイルを `python example/<ファイル名>` で実行します。YAML と教示点の場所は [導入・起動](https://ohara-lab-su.github.io/teaching_manager/ja/quickstart.html) を参照してください。

## ドキュメント

- [日本語チュートリアル・API](docs/ja/index.md)
- [English tutorial and API](docs/en/index.md)
- [ドキュメントトップ](docs/index.md)

PagesはSphinxで生成し、`RobotVarManager`、`TeachingModel`、`TeachingController`、GUIのAPIをdocstringから自動抽出します。
`bash docs/build.sh` でビルドできます。

**注意:** 0クリアは `[0, 0, 0, 0, 0, 0, -1]`
を書き込みます。Cobottaの「一覧削除」は実機値を削除しません。空き番号への自動ティーチングは未実装です。実機書き込みは終了時の「保存しない」では元に戻りません。

[変更履歴](CHANGELOG.ja.md)
