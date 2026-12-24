# 変更履歴

[![en](https://img.shields.io/badge/lang-en-red.svg)](CHANGELOG.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](CHANGELOG.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Fteaching_manager-181717?logo=github)](https://github.com/ohara-lab-su/teaching_manager/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/teaching_manager/ja/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/)

## v0.2.5 (2026-12-24)

- bugfix
  <!-- modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp) -->

## v0.2.4 (2026-12-24)

- bugfix
  <!-- modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp) -->

## v0.2.3 (2026-12-22)

- パッケージの `__version__` と `version.py` の `version()` で、
  インストールした配布物の版を取得できる。版番号は pyproject.toml で管理する。
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

## [0.2.2]

共通 GUI、コントローラー、モデルで、Python 3.7〜3.9 が型注釈を評価するときに
インポートが失敗する問題を修正しました。ファイル名や P 番号のリストなどの注釈に
`typing.Optional` と `typing.List` を使います。0.2.1 からの更新では、
呼び出し方や JSON の保存先を変更する必要はありません。

## [0.2.1]

0.2.0 で揃えた直結・クライアントの教示経路に、設定済み JSON への明示保存と保存先の表示を加えました。

- **サーバー・クライアント構成の保存**。GUI は `methods["save"]` で指定された操作を引数なしで呼びます。クライアントはサーバーに教示点の取得・更新・保存を依頼します。同梱の UR 起動例では、クライアント版は DeviceProxy、ローカル版は `UrCtrl` を使って `save_robot_vars()` を呼びます。どちらも制御実体の起動設定で選んだ `ROBOT_VAR_FILE` に保存します。保存成功後は `methods["get_save_path"]` で指定した取得メソッドを呼び、JSON の絶対パスを表示します。
- **制御クラスへの組み込み**。教示の実装、保存先、登録済みの教示データと未保存状態は TM の `TeachingData` が持ちます。制御クラスは自身を渡し、TM がその公開メソッドで現在値を読みます。装置内部にも保存する機種は、対応する書き込みメソッドを渡します。装置書き込みの成功後に JSON を更新するため、その後の JSON 保存が失敗した場合は装置側の更新が残ります。
- **単独起動の保存先**。`run_teaching_gui(..., json_file=...)` に指定した JSON を使います。省略すると教示内容をメモリに保持し、初回の保存操作でフォルダを選びます。その起動中は、選んだフォルダの `robot_positions.json` を続けて使います。GUI を使わないコードでも、既存の `RobotVarManager(filename=...)` にパスを渡せば、引数なしの `load()` と `save()` が同じファイルを使います。
- **指定した教示点の変更**。教示では選んだ P 番号だけを更新して読み戻します。起動例が `methods["delete"]` を指定している場合、GUI の一覧から指定した点を削除でき、接続先での削除に成功してから画面に反映します。未選択の教示点や、同じファイルの J・I・F などの変数は保持されます。
- **保存失敗時の整合性**。変数マネージャーは保存先と同じフォルダで JSON を完成させてから既存ファイルを置き換えます。保存を伴う一点更新は、書き込みが成功した時点でキャッシュに反映します。失敗した場合はファイルと参照値がともに更新前の状態に残るため、同じ点を再試行できます。読込時は JSON のルートがオブジェクトであることを確認し、不正なら既存のキャッシュを保持します。
- **現在位置取得のエラー**。位置取得が失敗し、接続先が `error_description` を提供する場合は、その理由を GUI に表示します。

## [0.2.0]

**Teaching Manager を、制御実体を直接使う場合も、既存サーバーをクライアントから使う場合も、同じ教示操作を提供するモジュールとして位置づけ直しました。** 0.1.4 では教示点の読書きに使うメソッド名を GUI に渡せましたが、同梱の UR 起動例はその指定を使わず、現在位置を UR サーバーから取得し、教示点を GUI 側の JSON に保存していました。その構成では、GUI が教示した点を、サーバー側の実験プログラムが同じ P 番号で参照できませんでした。

0.2.0 では、**制御実体をどこで起動するかで、教示点の管理・保存・接続の責務が決まる**ようにしました。版を 0.1 系から 0.2 系へ進めた理由は、同梱例の運用モデルが変わり、GUI と実験プログラムが同じ制御実体の教示点を使う構成になったためです。

- **起動と操作の分担**。UR と COBOTTA の起動例をそれぞれローカル版とクライアント版に分けました。ローカル版は機器の DeviceClass を生成します。クライアント版は同期 DeviceProxy を作り、既存サーバーの制御実体を利用します。どちらも同じ `run_teaching_gui()` に渡します。教示点を管理する制御実体への呼び出しは、起動例が操作名を渡し、共通 GUI がその名前で呼ぶ方式です。
- **設定と教示データの所有者**。同梱の UR 例では、`UrCtrl` を生成する側が起動時の YAML の `ROBOT_VAR_FILE` を使います。GUI は `get_all_var()` で既存点を読み、`set_P()` で指定した一点を更新し、`get_P()` で読み戻します。クライアントからの教示も、サーバー側の `move("P10")` が参照する値を更新します。別の JSON を表示に読み込む操作はこの構成で無効にし、0.2.0 の手動出力は表示中の P 点を別ファイルへ書き出す「エクスポート」としました。COBOTTA 同梱例の装置側 P 変数への教示と終了時の JSON 保存は従来の経路を使います。
- **GUI の寿命と装置の寿命**。初期の一覧取得が応答待ちでも GUI を閉じられます。更新や保存が進行中なら完了を待ち、終了時保存の確認は一度だけ表示します。保存に失敗したときは原因を表示し、ウィンドウを開いたままにします。ローカル版は自分が生成した制御実体を終了時に切断し、クライアント版は自分の HTTP クライアントを閉じます。
- **UR 側の対応**。UR v0.0.17 が `UrCtrl` 側の教示点管理を Teaching Manager の `RobotVarManager` に委譲し、P 番号の読み書きと移動が同じ変数を参照できるようにしました。UR v0.3.0 は、既存サーバーが教示点と装置の接続を持ち、現在位置取得や `take_arm()` で必要な Receive 復旧を制御実体側で扱うようにしました。TM 0.2.0 はこの役割分担に沿い、GUI の起動・終了をサーバー側の装置接続の寿命から独立させます。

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
