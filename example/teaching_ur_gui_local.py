"""UrCtrl に直結するティーチング GUI。"""

import sys
from pathlib import Path

EXAMPLE_DIR = Path(__file__).resolve().parent
ROOT = EXAMPLE_DIR.parent
sys.path.insert(0, str(ROOT / "src"))

from teaching_manager.teaching_gui import run_teaching_gui
from x_logger import XLogger

CONFIG_FILE = EXAMPLE_DIR / "ur_server.yaml"


def main() -> int:
    """UR の制御実体を生成し、制御実体の教示点を GUI で編集する。"""

    from ur import Config, UrCtrl

    config = Config(str(CONFIG_FILE))
    logger = XLogger(log_level="info")
    robot = UrCtrl(config=config, logger=logger)
    try:
        return run_teaching_gui(
            robot,
            "UrCtrl",
            logger=logger,
            methods={
                "current": "get_current_position",
                "read_all": "get_all_var",
                "read": "get_P",
                "write": "set_P",
                "save": "save_robot_vars",
                "get_save_path": "get_teaching_data_save_path",
                "delete": "delete_teaching_points",
            },
        )
    finally:
        robot.disconnect()


if __name__ == "__main__":
    raise SystemExit(main())
