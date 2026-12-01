# 導入・起動

`PySide6`、`x_logger`、対象の装置パッケージ（`cobotta2` または `ur`）を用意します。リポジトリ直下で用途に合う一行を実行します。

直結版は対象装置のサーバーを停止した状態で実行します。COBOTTA は `CobottaCtrl` を b-CAP で、UR は `UrCtrl` を使います。

```bash
python example/teaching_cobotta_gui_local.py
python example/teaching_ur_gui_local.py
```

遠隔クライアント版は装置サーバーを先に起動し、GUI 側 YAML の `SERVER_IP` と `SERVER_PORT` をそのサーバーに合わせます。

```bash
python example/teaching_cobotta_gui_client.py
python example/teaching_ur_gui_client.py
```

| 装置 | 既定の YAML | 教示先 |
| --- | --- | --- |
| COBOTTA | `example/config_cobotta3_server5.yaml` | 装置側 P 変数。終了時に保存を選ぶと、同期後に GUI 側の `example/robot_positions.json` にも保存 |
| UR | `example/ur_server.yaml` | `UrCtrl` を生成する側の YAML にある `ROBOT_VAR_FILE` |

直結の機器アドレスは COBOTTA が `COBOTTA_IP`、UR が `ROBOT_IP` です。UR の `USE_TEACHING_MANAGER: true` と `ROBOT_VAR_FILE` は、直結なら手元、遠隔ならサーバーの設定に指定します。 [保存のタイミングと終了時の動作](storage.md)

## Pages のビルド

Sphinx、MyST Parser、Read the Docs Theme をインストールした環境で `bash docs/build.sh` を実行します。
出力は `docs/_build/html/` です。GitHub Actions も同じスクリプトを使います。
