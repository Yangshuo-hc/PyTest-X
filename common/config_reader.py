import os
import yaml
from common.paths import CONFIG_DIR

class ConfigReader:
    """
    配置文件读取类，基于单例模式或直接实例化均可。
    这里直接读取 config.yaml，并提供属性供外部调用。
    """
    def __init__(self, file_name="config.yaml"):
        self.file_path = os.path.join(CONFIG_DIR, file_name)
        self.config_data = self._read_yaml()

    def _read_yaml(self):
        """读取 YAML 文件并返回字典格式数据"""
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"配置文件未找到: {self.file_path}")
            
        with open(self.file_path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)

    @property
    def env(self):
        """获取当前运行环境"""
        return self.config_data.get("env", "test")

    @property
    def api_base_url(self):
        """获取当前环境下的 API Base URL"""
        return self.config_data.get(self.env).get("api_base_url")

    @property
    def ui_base_url(self):
        """获取当前环境下的 UI Base URL"""
        return self.config_data.get(self.env).get("ui_base_url")
        
    @property
    def timeout(self):
        """获取当前环境下的全局超时配置"""
        return self.config_data.get(self.env).get("timeout", 10)

# 实例化一个全局可用的配置对象
config = ConfigReader()
