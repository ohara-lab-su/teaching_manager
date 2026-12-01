# Teaching-point storage and device synchronization

## Launch mode and storage path

The process that owns the taught points chooses which data to load and where to save it. Startup configuration such as YAML selects the file. Teaching and saving update the data in that JSON.

| Launch mode | Who reads the configuration and saves the points |
| --- | --- |
| Server and client | The server's controller reads and writes the JSON selected at startup. The GUI requests reads, teaching, and saving through DeviceProxy. |
| Local DeviceClass | The GUI launcher creates the controller. That controller performs the same operations using its own configuration. |
| GUI-owned storage | The GUI uses the JSON set by `json_file`. When omitted, edits stay in memory until the first save. For that session, the GUI uses `robot_positions.json` in the folder selected on first save. |

## Controller-owned teaching points

The GUI fetches the initial set of values and displays all registered P points. Teaching updates and reads back one specified point. If `methods["save"]` is configured, the GUI requests saving to the controller's configured file without passing a path or the displayed list. The separate JSON import button is disabled in this configuration. A legacy launcher that omits `save` can export the displayed P points. The bundled UR examples use `ROBOT_VAR_FILE` from `UrCtrl`'s configuration.

## JSON format and save completion

```json
{
  "P10": [100, 200, 300, 0, 0, 0, -1],
  "P1000": [150, 200, 300, 0, 0, 0, -1]
}
```

The root is an object containing variable names and values. Numbering may have gaps, and the device's contract defines the pose length and units. The GUI displays P points. `RobotVarManager` also retains variables such as J, I, and F in the same file.

When `RobotVarManager.set_var()` is asked to save, it writes the complete JSON to the destination directory, replaces the previous file, and then publishes the new value to the cache. If writing fails, the previous file and cached values remain available.

## Storage and synchronization in the bundled COBOTTA examples

The bundled COBOTTA launchers continue to use device-side P variables. The initial display range is P0 through P20. Teaching and clearing write the selected point to the device and read it back. Removing a row leaves the device-side value intact. Choosing to save on exit synchronizes changed points still in the list and writes the default JSON. Device writes that already completed remain in effect if the user exits without saving.
