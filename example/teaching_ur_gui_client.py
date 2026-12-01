"""既存の UR サーバーを同期 DeviceProxy で使うティーチング GUI。"""

import logging
import sys
from pathlib import Path

EXAMPLE_DIR = Path(__file__).resolve().parent
ROOT = EXAMPLE_DIR.parent
sys.path.insert(0, str(ROOT / "src"))

from teaching_manager.teaching_gui import run_teaching_gui
from x_logger import XLogger

#######################################################
# UR の接続設定は、この起動スクリプトと同じディレクトリから読む。
CONFIG_FILE = EXAMPLE_DIR / "ur_server.yaml"

#######################################################

# httpx のログを WARNING レベル以上にする（INFO を抑制）
logging.getLogger("httpx").setLevel(logging.WARNING)


def main() -> int:
    """機種に対応する接続オブジェクトを作り、教示画面を起動する。"""

    from ur import Config
    from ur.server_fastapi import DeviceProxy

    device_name = "UrCtrl"
    config = Config(str(CONFIG_FILE))
    logger = XLogger(log_level="info")

    robot = DeviceProxy(
        device_name,
        config=config,
        logger=logger,
        async_mode=False,
    )
    try:
        return run_teaching_gui(
            robot,
            device_name,
            config.ROBOT_VAR_FILE,
            logger=logger,
            methods={
                "current": "get_current_position",
                "read_all": "get_all_var",
                "read": "get_P",
                "write": "set_P",
                "delete": "delete_teaching_points",
            },
        )
    finally:
        robot.close()


if __name__ == "__main__":
    sys.exit(main())
