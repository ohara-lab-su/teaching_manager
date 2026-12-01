"""CobottaCtrl に b-CAP で直結するティーチング GUI。"""

import sys
from pathlib import Path

EXAMPLE_DIR = Path(__file__).resolve().parent
ROOT = EXAMPLE_DIR.parent
sys.path.insert(0, str(ROOT / "src"))

from teaching_manager.teaching_gui import run_teaching_gui
from x_logger import XLogger

CONFIG_FILE = EXAMPLE_DIR / "config_cobotta3_server5.yaml"
JSON_FILE = EXAMPLE_DIR / "robot_positions.json"


def main() -> int:
    """COBOTTA の制御実体を生成し、装置側の P 変数を GUI で編集する。"""

    from cobotta2 import CobottaCtrl, Config

    config = Config(str(CONFIG_FILE))
    logger = XLogger(log_level="info")
    robot = CobottaCtrl(config=config, backend="bcap", logger=logger)
    try:
        return run_teaching_gui(robot, "CobottaCtrl", str(JSON_FILE), logger=logger)
    finally:
        robot.disconnect()


if __name__ == "__main__":
    raise SystemExit(main())
