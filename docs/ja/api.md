# Python API リファレンス

教示点の保存と読込みには `RobotVarManager` を使います。画面からの操作は
`TeachingController` が受け取り、`TeachingModel` がロボットの状態を扱います。

## RobotVarManager

```{eval-rst}
.. automodule:: teaching_manager.robot_var_manager
   :members:
   :undoc-members:
   :show-inheritance:
```

## TeachingModel

```{eval-rst}
.. automodule:: teaching_manager.teaching_model
   :members:
   :show-inheritance:
```

## TeachingController

```{eval-rst}
.. automodule:: teaching_manager.teaching_controller
   :members:
   :show-inheritance:
```

## GUI の起動と画面

```{eval-rst}
.. automodule:: teaching_manager.teaching_gui
   :members: run_teaching_gui, TeachingWindow
   :show-inheritance:
```
