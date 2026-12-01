# Overview and architecture

## The design change in 0.2.0

Teaching Manager lets an experiment use the same P number that was taught in the GUI. In the bundled UR launcher in 0.1.4, the GUI read the current pose from the server and saved taught points to its own JSON file. Motion on the server read the server controller's variables, so teaching a point in the GUI did not update the value that motion used.

Version 0.2.0 made launchers supply either a local DeviceClass or a synchronous DeviceProxy for an existing server to the same GUI. When the controller owns the points, it provides the initial list, updates the selected point, and reads it back. On UR, for example, `move("P10")` resolves the point taught on that same `UrCtrl`. This complements UR v0.0.17's variable management and v0.3.0's device connection and Receive recovery design.

The move from 0.1 to 0.2 reflects a change in how the GUI starts, where the taught points live, and who closes the device connection. Version 0.2.1 applied that design to the GUI Save button, which now saves to the configured JSON.

## Responsibilities

| Component | Responsibility |
| --- | --- |
| Launcher | Creates a DeviceClass or synchronous DeviceProxy and supplies operation names to `run_teaching_gui(..., methods=...)`. |
| GUI and Controller | Request the current pose, display points, obtain confirmation, and report results. |
| TeachingModel | Holds display state and calls the supplied operations to read and update points. Uses the specified JSON when the GUI owns the data. |
| DeviceClass | Defines device operations, pose units, startup configuration, and save results when it owns the taught points. |
| RobotVarManager | Holds variables in a Python process and reads and writes one JSON file. Works without the GUI. |

Closing the client GUI closes its HTTP connection. A local launcher releases the device connections of the controller it created. When comparing launch modes, use one controller for each device.

See [Teaching-point storage](storage.md) for configuration and save behavior, and [Python API usage](python_api.md) for the operation names, arguments, and return values.
