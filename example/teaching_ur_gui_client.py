"""既存の UR ese774 サーバーを同期 DeviceProxy で使うティーチング GUI。

装置への接続と教示点の保存はサーバーの UrCtrl が担当する。
GUI の終了時には自身の HTTP クライアントを閉じる。
"""

import logging
from pathlib import Path

from teaching_manager.teaching_gui import run_teaching_gui
from ur import Config
from ur.server import DeviceProxy
from x_logger import XLogger


def main() -> int:
    logging.getLogger("httpx").setLevel(logging.WARNING)
    config = Config(Path(__file__).resolve().with_name("ur_server.yaml"))
    logger = XLogger(log_level="info", logger_name=config.CLIENT_LOGGER_NAME)
    robot = DeviceProxy("UrCtrl", config=config, logger=logger, async_mode=False)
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
        robot.close()


if __name__ == "__main__":
    raise SystemExit(main())
