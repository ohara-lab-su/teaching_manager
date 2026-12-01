# Installation and launch

Install `PySide6`, `x_logger`, and the device package (`cobotta2` or `ur`). Run one of the following commands from the repository root.

For direct operation, stop the server for that device. COBOTTA uses `CobottaCtrl` over b-CAP and UR uses `UrCtrl`.

```bash
python example/teaching_cobotta_gui_local.py
python example/teaching_ur_gui_local.py
```

For remote operation, start the device server first. Set `SERVER_IP` and `SERVER_PORT` in the GUI-side YAML to match it.

```bash
python example/teaching_cobotta_gui_client.py
python example/teaching_ur_gui_client.py
```

| Device | Default YAML | Teaching storage |
| --- | --- | --- |
| COBOTTA | `example/config_cobotta3_server5.yaml` | Device-side P variables. Saving on exit also writes `example/robot_positions.json` on the GUI computer after synchronization. |
| UR | `example/ur_server.yaml` | `ROBOT_VAR_FILE` from the YAML used to create `UrCtrl`. |

For direct operation, set `COBOTTA_IP` for COBOTTA or `ROBOT_IP` for UR. Set `USE_TEACHING_MANAGER: true` and `ROBOT_VAR_FILE` in the UR configuration on the local computer for direct operation or on the server for remote operation. [Storage and exit behavior](storage.md)

## Building Pages

With Sphinx, MyST Parser, and the Read the Docs theme installed, run `bash docs/build.sh`.
The output is `docs/_build/html/`. GitHub Actions uses the same script.
