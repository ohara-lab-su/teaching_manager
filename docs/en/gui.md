# GUI tutorial

1. Open the GUI to view the taught points. When the controller owns the data, the GUI displays all registered P points.
2. Select the current-position button to read the robot's pose. If the controller reports a reason for a failed read, the GUI displays it.
3. Enter a P number or select a single row, then choose to write the current position. After confirmation, the GUI updates that point. The controller-managed examples read that point back for display.
4. The context menu offers Clear and, where configured, Remove from list. Use Ctrl/Command or Shift to select multiple rows. Clear writes `[0, 0, 0, 0, 0, 0, -1]`.
5. Select Save. On success, the GUI displays the absolute path of the JSON file when available. See [launch mode and storage path](storage.md) for the destination. In GUI-owned operation without a configured path, the first save prompts for a folder.

You can close the GUI while the initial list is loading. If you close it during teaching or saving, the exit procedure continues after the operation finishes. If you choose to save on exit, the window closes on success and stays open with an error on failure. See [storage and synchronization in the bundled COBOTTA examples](storage.md) for how completed device writes are handled.
