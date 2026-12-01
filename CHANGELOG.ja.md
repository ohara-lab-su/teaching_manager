# 変更履歴

[![en](https://img.shields.io/badge/lang-en-red.svg)](CHANGELOG.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](CHANGELOG.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Fteaching_manager-181717?logo=github)](https://github.com/ohara-lab-su/teaching_manager/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/teaching_manager/ja/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/)

## [0.2.0]

- UR と COBOTTA の GUI 起動例を直結版と遠隔クライアント版の四本に分けた。直結は機種の制御実体を生成し、遠隔は同期 DeviceProxy で既存サーバーを使う。

- 初期読込の応答が戻らない場合も、× で共通 GUI を終了できるようにした。
- 共通 GUI の終了時保存中に × を押しても、保存確認を重ねて表示しない。保存が成功したら閉じ、失敗したらエラーを表示する。
- 接続先が教示点を管理する場合、別の JSON を画面へ読み込むボタンを無効にした。教示点は設定済みの接続先に保存し、手元への書き出しはエクスポートとして明示した。
- UR の同梱起動例を、同期 DeviceProxy 経由で教示点の全件取得・個別更新を行う構成に変更した。運用 JSON はサーバー起動時の YAML で決まる。

## [0.1.4]

- 日英 README と Pages に、既存の変数管理 API で JSON の全件と欠番付きの P 点を取得する方法を記載した。
- COBOTTA の装置側教示・終了時の同期と既定 JSON 保存、UR 同梱 GUI のクライアント側保存、UR 制御実体からの既存 API の利用を明記した。変数管理の実装は従来どおり。
- `run_teaching_gui()` にメソッド名を渡せるようにした。機器が管理する教示点を起動時に全件取得し、教示時は指定の一点を書いて読み戻す。

## [0.1.3]

- Cobotta と UR の起動例を分け、UR 用の接続設定 `example/ur_server.yaml` を追加。
- `run_teaching_gui()` に共通の GUI 起動処理をまとめ、画面の生成前に `QApplication` を初期化。
- 日英の README と Pages を現在の起動方法に更新し、共通起動関数を API リファレンスに追加。
- Pages のトップから英語版と日本語版の目次へ移動できるように修正。

## [0.1.0] - 2026-10-23

### 変更・追加

- GUI実装を `src/teaching_manager/teaching_gui.py` に移し、`example/teaching_gui.py` を起動専用に整理。
- GUI／Controller／Model／RobotVarManagerのMVC責務を整理。
- `CobottaCtrl` とその他のデバイス名で実機P変数／JSON保存先を自動選択。
- 現在位置の取得、指定番号と選択行へのティーチング、読み戻し。
- 右クリックからの書き込み、0クリア、一覧削除。Ctrl/Command・Shiftによる複数選択。
- JSON読込・保存ダイアログに既定のフォルダとファイル名を設定。任意ファイルの選択に対応。
- 終了時の未保存変更確認、Cobotta内部値の同期、JSON保存。
- 通信処理のワーカー化、条件分岐の簡素化、保存時の状態管理を改善。
- 日本語／英語のREADME、CHANGELOG、Sphinxチュートリアル、API自動生成、GitHub Pagesワークフローを整備。

### 既知の制限

- 空き番号への自動ティーチングは未実装。
- 通信タイムアウトはDeviceProxy側の仕様確認が必要。
- GUIと実機での動作確認は未実施。

## [0.0.0] - 2026-10-23

初期版。P変数一覧、現在位置の取得、ティーチング、JSON入出力、基本的なMVC構成を導入。
