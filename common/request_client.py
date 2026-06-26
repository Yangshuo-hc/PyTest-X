import requests
import time
from common.logger import log
from common.config_reader import config

class RequestClient:
    """
    API 请求客户端底层封装
    负责：发送请求、自动附加 Base URL、记录详细的日志、处理异常
    """
    def __init__(self):
        self.session = requests.Session()
        self.base_url = config.api_base_url
        self.timeout = config.timeout

    def request(self, method, path, **kwargs):
        """核心请求方法"""
        url = f"{self.base_url}{path}"
        kwargs.setdefault('timeout', self.timeout)
        
        start_time = time.time()
        log.info(f"🚀 发送请求 -> {method.upper()} {url}")
        if "params" in kwargs:
            log.debug(f"Query 参数: {kwargs['params']}")
        if "json" in kwargs:
            log.debug(f"JSON Body: {kwargs['json']}")
            
        try:
            response = self.session.request(method, url, **kwargs)
            duration = round(time.time() - start_time, 3)
            log.info(f"📥 收到响应 <- 状态码: {response.status_code} | 耗时: {duration}s")
            
            try:
                log.debug(f"响应内容: {response.json()}")
            except ValueError:
                log.debug(f"响应内容: {response.text}")
                
            return response
        except Exception as e:
            log.error(f"❌ 请求异常: {e}")
            raise e

    def get(self, path, **kwargs):
        return self.request("GET", path, **kwargs)

    def post(self, path, **kwargs):
        return self.request("POST", path, **kwargs)

    def reset_shop_data(self):
        """专用于测试框架的 Hook：重置商城数据"""
        self.post("/api/reset")
        log.info("🔄 商城后端数据已重置")
