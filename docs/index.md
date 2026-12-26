# Teaching Manager

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/teaching_manager/en/)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://ohara-lab-su.github.io/teaching_manager/ja/)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Fteaching_manager-181717?logo=github)](https://github.com/ohara-lab-su/teaching_manager/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/teaching_manager/en/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/index.en.html)
Teaching Manager lets you register robot positions in a GUI and refer to
them by P number in an experiment. The GUI and experiment use the same
controller, so the experiment can reuse the positions you taught.

- Read [Overview and architecture](en/overview.md) for the design history and component responsibilities.
- See [Installation and launch](en/quickstart.md) to start a local or client GUI.
- Use [Teaching-point storage and device synchronization](en/storage.md) to identify which process reads the configuration and saves the data.

```{toctree}
:maxdepth: 2
:caption: Contents

Overview and architecture <en/overview>
Installation and launch <en/quickstart>
GUI tutorial <en/gui>
Python API usage <en/python_api>
JSON management and robot synchronization <en/storage>
Python API reference <en/api>
```

## Version history

**Version 0.2.2**

Fixed a type annotation error that prevented GUI imports on Python 3.7–3.9.
In 0.2.0, the bundled UR launchers moved to controller-owned teaching points. Version 0.2.1 also routes the GUI Save button to the controller's configured JSON.
