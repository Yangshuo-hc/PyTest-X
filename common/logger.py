import os
import sys
from loguru import logger
from common.paths import LOG_DIR

# 确保日志目录存在
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

# 定义日志文件路径模板
log_file_path = os.path.join(LOG_DIR, "test_run_{time:YYYY-MM-DD}.log")

# 1. 移除 Loguru 默认的处理器 (避免重复输出)
logger.remove()

# 2. 添加控制台输出 (高亮显示，用于开发调试)
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level="INFO",
    enqueue=True  # 支持多线程/多进程异步安全
)

# 3. 添加文件输出 (保留详细日志，用于排查问题)
# rotation="00:00" 表示每天0点自动创建一个新日志文件
# retention="7 days" 表示日志最多保留 7 天
logger.add(
    log_file_path,
    rotation="00:00",
    retention="7 days",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="DEBUG",
    encoding="utf-8",
    enqueue=True
)

# 导出一个简短别名供全局使用
log = logger
