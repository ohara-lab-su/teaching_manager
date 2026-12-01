# Teaching Manager

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://github.com/ohara-lab-su/teaching_manager/blob/main/README.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://github.com/ohara-lab-su/teaching_manager/blob/main/README.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Fteaching_manager-181717?logo=github)](https://github.com/ohara-lab-su/teaching_manager/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/teaching_manager/en/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/index.en.html)

**Version 0.2.0** — A Python package and PySide6 GUI for robot position teaching and P-variable management.

## Features

Teaching Manager uses the device instance or synchronous DeviceProxy supplied by a launcher. Its shared GUI reads the current position, teaches numbered P points, and imports or exports JSON.

- **COBOTTA** uses both device-side P variables and a JSON file on the GUI computer. Teaching and clearing write and read back the selected point. Choosing Save on exit synchronizes changed points that are still listed, then writes the displayed list to the default JSON file. You can also export the list manually.
- **The bundled UR examples** read the current position and write points through `UrCtrl`. The local `UrCtrl` in direct mode or the server's `UrCtrl` in remote mode stores the points at `ROBOT_VAR_FILE` from its YAML. The active storage location is locked in the GUI. Use the export button to write a separate JSON copy to a location of your choice.
- **For device-managed teaching**, the launcher passes operation method names to `run_teaching_gui(..., methods=...)`. [Python API](docs/en/python_api.md)

To use saved variables from Python, load the entire JSON file with `RobotVarManager.load()`, then read the values via `list_vars()` and key lookup. Gaps remain absent. [Python API](docs/en/python_api.md)

## Launch

Install `PySide6`, `x_logger`, and the package for your device. Run the launcher for your device and connection mode from the repository root. Stop the device server before using direct mode. The client launchers use a running server.

| Device | Direct | Remote client |
| --- | --- | --- |
| COBOTTA | [teaching_cobotta_gui_local.py](example/teaching_cobotta_gui_local.py) | [teaching_cobotta_gui_client.py](example/teaching_cobotta_gui_client.py) |
| UR | [teaching_ur_gui_local.py](example/teaching_ur_gui_local.py) | [teaching_ur_gui_client.py](example/teaching_ur_gui_client.py) |

Run the chosen file as `python example/<filename>`. See the startup guide for YAML and point storage settings. [Installation and launch](docs/en/quickstart.md)

## Documentation

- [English tutorials and API](docs/en/index.md)
- [日本語チュートリアル・API](docs/ja/index.md)
- [Documentation home](docs/index.md)

Sphinx generates the API reference from docstrings for `RobotVarManager`, `TeachingModel`, `TeachingController`, and the
GUI. Build with `bash docs/build.sh`.

**Important:** Clear writes `[0, 0, 0, 0, 0, 0, -1]`. Removing a Cobotta row does not delete the robot's internal
variable. Automatic teaching to an unused P number is not implemented. Discarding on exit does not undo robot writes
already performed.

[Changelog](CHANGELOG.md)
