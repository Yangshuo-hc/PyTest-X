from playwright.sync_api import Page
from common.logger import log
from common.config_reader import config

class BasePage:
    """
    UI 自动化底层页面对象封装 (基于 POM 模式)
    负责：提供统一的元素操作方法、自带等待、并记录日志
    """
    def __init__(self, page: Page):
        self.page = page
        self.base_url = config.ui_base_url

    def navigate(self, path="/"):
        """导航到指定页面"""
        url = f"{self.base_url}{path}"
        log.info(f"🌐 页面跳转 -> {url}")
        self.page.goto(url)

    def click(self, selector: str):
        """点击元素"""
        log.info(f"🖱️ 点击元素 -> {selector}")
        self.page.click(selector)

    def fill(self, selector: str, text: str):
        """向输入框填入内容"""
        log.info(f"⌨️ 输入内容 -> 元素: {selector} | 内容: '{text}'")
        self.page.fill(selector, text)

    def get_text(self, selector: str) -> str:
        """获取元素的文本内容"""
        # playwright 的 inner_text 会自动等待元素可见
        text = self.page.inner_text(selector)
        log.info(f"📖 获取文本 <- 元素: {selector} | 文本: '{text}'")
        return text
        
    def is_visible(self, selector: str) -> bool:
        """检查元素是否可见"""
        visible = self.page.is_visible(selector)
        log.info(f"👁️ 检查可见性 <- 元素: {selector} | 结果: {visible}")
        return visible
