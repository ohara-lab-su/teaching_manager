# Teaching Manager

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://github.com/ohara-lab-su/teaching_manager/blob/main/README.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://github.com/ohara-lab-su/teaching_manager/blob/main/README.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Fteaching_manager-181717?logo=github)](https://github.com/ohara-lab-su/teaching_manager/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/teaching_manager/en/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/index.en.html)

**Version 0.2.2** — A Python package and PySide6 GUI for robot position teaching and P-variable management.

## Installation

```bash
pip install teaching-manager
```

## Design of the 0.2 series

Teaching Manager is a Python package for teaching P numbers that experiments can use with the same meaning. In the bundled UR example in 0.1.4, the server supplied the current pose and the GUI kept a separate file of taught points. Version 0.2.0 moved the example to a shared controller that owns the points used by both the GUI and experiments. This change in data ownership and device connection lifecycles is why the project moved from the 0.1 series to 0.2.

- **Server and client**. The server uses its startup configuration to manage the points. The GUI calls the same operations through a synchronous DeviceProxy.
- **Local DeviceClass**. The launcher creates the controller, which uses its own configuration to perform the same teaching operations.
- **GUI-owned storage**. Set `json_file` at startup or choose a folder the first time you save. Python users can also use `RobotVarManager` independently of the GUI.

Version 0.2.1 saves to the controller's configured JSON and displays its absolute path in the GUI. TM's `TeachingData` provides the teaching implementation and manages storage for controllers that embed it. On UR, for example, `move("P10")` reads the point taught on that same `UrCtrl`. The bundled COBOTTA examples retain device-side P variables and exit-time JSON saving. [Overview and architecture](docs/en/overview.md) · [Teaching-point storage](docs/en/storage.md)

## Launch

Make `teaching_manager`, `PySide6`, `x_logger`, and the package for your device available in the same Python environment. Run the launcher for your device and connection mode from the repository root. Stop the device server before using direct mode. The client launchers use a running server.

| Device | Direct | Client |
| --- | --- | --- |
| COBOTTA | [teaching_cobotta_gui_local.py](example/teaching_cobotta_gui_local.py) | [teaching_cobotta_gui_client.py](example/teaching_cobotta_gui_client.py) |
| UR | [teaching_ur_gui_local.py](example/teaching_ur_gui_local.py) | [teaching_ur_gui_client.py](example/teaching_ur_gui_client.py) |

Run the chosen file as `python example/<filename>`. See the startup guide for YAML and point storage settings. [Installation and launch](https://ohara-lab-su.github.io/teaching_manager/en/quickstart.html)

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
