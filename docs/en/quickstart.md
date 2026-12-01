# Installation and launch

Make `teaching_manager`, `PySide6`, `x_logger`, and the device package used by your example available in the same Python environment. Run the following commands from the Teaching Manager repository root.

## Server and client

Start the device server, then set `SERVER_IP` and `SERVER_PORT` in the client YAML to match it. For UR, set `USE_TEACHING_MANAGER: true` and `ROBOT_VAR_FILE` in the YAML that starts the server.

```bash
python example/teaching_ur_gui_client.py
python example/teaching_cobotta_gui_client.py
```

## Local DeviceClass

Stop the server for the device and run the corresponding local launcher. Set `ROBOT_IP`, `USE_TEACHING_MANAGER`, and `ROBOT_VAR_FILE` in the UR launcher's configuration. COBOTTA uses `COBOTTA_IP` for the device address.

```bash
python example/teaching_ur_gui_local.py
python example/teaching_cobotta_gui_local.py
```

| Bundled launchers | YAML read by the GUI launcher |
| --- | --- |
| UR | `example/ur_server.yaml` |
| COBOTTA | `example/config_cobotta3_server5.yaml` |

The UR Save button requires a UR version exposing `save_robot_vars()` in both local and server use. See [Teaching-point storage](storage.md) to determine where the points are saved.

## Standalone GUI-owned storage

When calling `run_teaching_gui()` from Python, supply `json_file` to select the JSON file, or omit it to select a folder on the first save. See [Python API usage](python_api.md) for use without a GUI.

## Building Pages

With Sphinx, MyST Parser, and the Read the Docs theme installed, run `bash docs/build.sh`.
The output is `docs/_build/html/`. GitHub Actions uses the same script.
