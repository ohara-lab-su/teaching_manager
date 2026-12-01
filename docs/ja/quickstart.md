# 導入・起動

`teaching_manager`、`PySide6`、`x_logger` と、使う起動例に対応する装置パッケージを同じ Python 環境に用意します。以下では TM のリポジトリ直下から実行します。

## サーバーとクライアント

装置サーバーを起動してから、クライアント側の YAML の `SERVER_IP`、`SERVER_PORT` を合わせます。UR の場合は、サーバーを起動する側の YAML で `USE_TEACHING_MANAGER: true` と `ROBOT_VAR_FILE` を設定します。

```bash
python example/teaching_ur_gui_client.py
python example/teaching_cobotta_gui_client.py
```

## ローカルで DeviceClass を使う

対象装置のサーバーを停止して、その装置に対応する起動例を実行します。UR の `ROBOT_IP`、`USE_TEACHING_MANAGER`、`ROBOT_VAR_FILE` はこの起動例の設定に指定します。COBOTTA の機器アドレスは `COBOTTA_IP` です。

```bash
python example/teaching_ur_gui_local.py
python example/teaching_cobotta_gui_local.py
```

| 同梱起動例 | GUI 起動例が読む YAML |
| --- | --- |
| UR | `example/ur_server.yaml` |
| COBOTTA | `example/config_cobotta3_server5.yaml` |

UR 例でサーバー・ローカル双方の保存ボタンを使うには、`save_robot_vars()` を公開した UR が必要です。保存先の判断は [教示点の保存](storage.md) を参照してください。

## GUI がファイルを管理する単独起動

Python から `run_teaching_gui()` を呼ぶ場合、`json_file` で使用する JSON を指定できます。フォルダを初回保存時に選ぶ場合は省略します。GUI を使わない利用方法は [Python API の使い方](python_api.md) を参照してください。

## Pages のビルド

Sphinx、MyST Parser、Read the Docs Theme をインストールした環境で `bash docs/build.sh` を実行します。
出力は `docs/_build/html/` です。GitHub Actions も同じスクリプトを使います。
