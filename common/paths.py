import os

# 获取项目根目录 (通过当前文件向上一级、再向上一级获得)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 核心目录路径定义，方便全局调用
CONFIG_DIR = os.path.join(BASE_DIR, "config")
DATA_DIR = os.path.join(BASE_DIR, "data")
LOG_DIR = os.path.join(BASE_DIR, "logs")
REPORT_DIR = os.path.join(BASE_DIR, "reports")
