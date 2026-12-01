"""既存の COBOTTA サーバーを同期 DeviceProxy で使うティーチング GUI。"""

import logging
import sys
from pathlib import Path

EXAMPLE_DIR = Path(__file__).resolve().parent
ROOT = EXAMPLE_DIR.parent
sys.path.insert(0, str(ROOT / "src"))

from teaching_manager.teaching_gui import run_teaching_gui
from x_logger import XLogger

CONFIG_FILE = EXAMPLE_DIR / "config_cobotta3_server5.yaml"
JSON_FILE = EXAMPLE_DIR / "robot_positions.json"

# httpx のログを WARNING レベル以上にする（INFO を抑制）
logging.getLogger("httpx").setLevel(logging.WARNING)


def main() -> int:
    """機種に対応する接続オブジェクトを作り、教示画面を起動する。"""

    from cobotta2 import Config
    from cobotta2.server_fastapi import DeviceProxy

    config = Config(str(CONFIG_FILE))
    device_name = "CobottaCtrl"
    logger = XLogger(log_level="info")

    robot = DeviceProxy(
        device_name,
        config=config,
        logger=logger,
        async_mode=False,
    )
    try:
        return run_teaching_gui(robot, device_name, str(JSON_FILE), logger=logger)
    finally:
        robot.close()


if __name__ == "__main__":
    sys.exit(main())
