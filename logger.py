import logging
import os
from logging.handlers import TimedRotatingFileHandler

LOG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")


def setup_logger() -> logging.Logger:
    """配置并返回 logger，同时输出到控制台和按天分割的日志文件。"""
    os.makedirs(LOG_DIR, exist_ok=True)

    logger = logging.getLogger("weibo-checkin")
    logger.setLevel(logging.INFO)

    # 避免重复添加 handler
    if logger.handlers:
        return logger

    fmt = logging.Formatter("%(asctime)s | %(message)s", datefmt="%Y-%m-%d %H:%M:%S")

    # 控制台
    console = logging.StreamHandler()
    console.setFormatter(fmt)
    logger.addHandler(console)

    # 按天分割的日志文件，保留 30 天
    file_handler = TimedRotatingFileHandler(
        os.path.join(LOG_DIR, "checkin.log"),
        when="midnight",
        backupCount=30,
        encoding="utf-8",
    )
    file_handler.setFormatter(fmt)
    logger.addHandler(file_handler)

    return logger
