# Changelog

[![en](https://img.shields.io/badge/lang-en-red.svg)](CHANGELOG.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](CHANGELOG.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Fteaching_manager-181717?logo=github)](https://github.com/ohara-lab-su/teaching_manager/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/teaching_manager/en/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/index.en.html)

## v0.2.5 (2026-12-24)

- bugfix
  <!-- modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp) -->

## v0.2.4 (2026-12-24)

- bugfix
  <!-- modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp) -->

## v0.2.3 (2026-12-22)

- Exposed the installed distribution version through the package
  `__version__` and `version.py`'s `version()`. Manage the version in
  pyproject.toml.
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

## [0.2.2]

Fixed an import failure on Python 3.7–3.9 when evaluating type annotations
in the shared GUI, controller and model. Annotations for filenames, lists of
P numbers and related values now use `typing.Optional` and `typing.List`.
Existing calls and JSON storage settings from 0.2.1 require no changes.

## [0.2.1]

Building on the shared direct and client teaching workflow from 0.2.0, this version adds explicit saves to the configured JSON and displays the destination in the GUI.

- **Saving with a server and client**. The GUI calls the operation in `methods["save"]` without arguments. The client requests point reads, updates, and saves from the server. In the bundled UR examples, the client uses DeviceProxy and the local launcher uses `UrCtrl` to call `save_robot_vars()`. Both save to the `ROBOT_VAR_FILE` selected when their controller starts. After saving, the GUI calls the getter configured in `methods["get_save_path"]` and displays the absolute JSON path.
- **Embedding in a control class**. TM's `TeachingData` owns the teaching implementation, storage path, recorded data, and pending saves. The control class passes its instance so TM can use the device's public current-value methods. Devices with internal teaching variables also supply the relevant writers. JSON is updated after a successful device write. If saving the JSON then fails, the device write remains in effect.
- **Standalone storage**. `run_teaching_gui(..., json_file=...)` uses the specified JSON file. If the argument is omitted, teaching edits stay in memory until the user chooses a folder when first saving. The GUI uses `robot_positions.json` in that folder for the rest of the session. Python code without a GUI can also supply a path to the existing `RobotVarManager(filename=...)` and use `load()` and `save()` without arguments.
- **Updating and deleting selected points**. Teaching updates and reads back the selected P number. If the launcher supplies `methods["delete"]`, the GUI can remove selected points and updates the display after the owner confirms deletion. Other taught points and variables such as J, I, and F in the same file are preserved.
- **Consistency when saving fails**. The variable manager writes a complete JSON file in the destination directory before replacing the existing file. A single-point update that requests a save enters the cache after the write succeeds. On failure, the file and its cached value retain their previous state so the update can be retried. Loading checks that the root is a JSON object and preserves the existing cache if the document is invalid.
- **Current-position errors**. If reading the current position fails and the device provides `error_description`, the GUI displays the reason.

## [0.2.0]

**Teaching Manager became a shared teaching module for both a directly instantiated controller and a client of an existing device server.** Version 0.1.4 let launchers specify the methods for reading and writing taught points. The bundled UR launcher did not use that option: it read the current pose from the UR server and stored taught points in a JSON file on the GUI side. A server-side experiment could therefore resolve a different value for the same P number.

Version 0.2.0 makes **where the controller is instantiated determine who owns the taught points, storage, and device connection**. The move from the 0.1 series to the 0.2 series reflects this change in the bundled workflow. Teaching and experiments can now use the points held by the same controller.

- **Startup and operations**. Split the UR and COBOTTA examples into local and client launchers. The local launcher creates the device's DeviceClass. The client launcher creates a synchronous DeviceProxy for a controller on an existing server. Both pass the object to the same `run_teaching_gui()`. For controller-managed points, the launcher supplies the operation names that the shared GUI calls.
- **Ownership of configuration and teaching data**. In the bundled UR examples, the process that instantiates `UrCtrl` uses `ROBOT_VAR_FILE` from its startup YAML. The GUI calls `get_all_var()` to fetch the existing points, `set_P()` to update the selected point, and `get_P()` to read it back. A teaching operation from the client updates the value that server-side `move("P10")` resolves. In this configuration, loading a separate JSON into the display is disabled. The 0.2.0 manual file output is an export of the displayed P points to a separate file. The bundled COBOTTA examples retain their existing device-side P-variable teaching and exit-time JSON saving.
- **GUI and device lifecycles**. The GUI can close while the initial point list is waiting for a response. If a write or save is in progress, it waits for the operation to finish and presents the exit-time save confirmation only once. A save failure is displayed and leaves the window open. The local launcher disconnects the controller it created, and the client launcher closes its own HTTP client.
- **Corresponding UR changes**. UR v0.0.17 delegated controller-side variable storage to Teaching Manager's `RobotVarManager`, letting P-variable reads, writes, and motion use the same values. UR v0.3.0 made the existing server responsible for the taught points and device connection, including Receive recovery for operations such as position reads and `take_arm()`. TM 0.2.0 follows that division of responsibility and gives the GUI a lifecycle independent of the server's device connection.

## [0.1.4]

- Document how to retrieve all JSON entries and read sparse P point numbers through the existing variable-management API.
- Clarify COBOTTA device-side teaching, synchronization and default JSON saving on exit, the bundled UR GUI's client-side file, and use of the existing API by the UR control instance. The variable manager implementation is unchanged.
- Let launchers pass method names to `run_teaching_gui()`. The GUI reads all points managed by the device at startup and writes and reads back the selected point when teaching.

## [0.1.3]

- Split the Cobotta and UR launch examples and added `example/ur_server.yaml` for UR connections.
- Moved shared GUI startup to `run_teaching_gui()`, which initializes `QApplication` before creating the window.
- Updated the English and Japanese README and Pages launch instructions and added the shared launcher to the API reference.
- Fixed the Pages home navigation to both the English and Japanese documentation.

## [0.1.0] - 2026-10-23

### Added and changed

- Moved the GUI implementation to `src/teaching_manager/teaching_gui.py`; retained `example/teaching_gui.py` as a launcher.
- Refined the MVC responsibilities of GUI, Controller, Model, and RobotVarManager.
- Automatically selected robot P-variable storage for `CobottaCtrl`, and JSON storage for other devices.
- Added current-position retrieval, teaching to a specified/selected P number, and readback.
- Added context-menu teaching, clearing, row removal, and Ctrl/Command/Shift multi-selection.
- Added JSON open/save dialogs with a configurable default directory and filename.
- Added exit-time change confirmation, Cobotta synchronization, and JSON saving.
- Improved worker-based communications, simplified conditionals, and refined save-state handling.
- Added bilingual README/CHANGELOG, Sphinx tutorials, generated API references, and a GitHub Pages workflow.

### Known limitations

- Automatic teaching to the first unused P number is not implemented.
- DeviceProxy communication timeout behavior requires separate verification.
- GUI and hardware integration have not been tested here.

## [0.0.0] - 2026-10-23

Initial version with P-variable listing, current-position retrieval, teaching, JSON import/export, and basic MVC separation.
