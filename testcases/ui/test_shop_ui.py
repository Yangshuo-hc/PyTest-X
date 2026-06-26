import allure
from playwright.sync_api import Page
from common.base_page import BasePage
from common.request_client import RequestClient

@allure.feature("电商平台 UI 自动化测试")
class TestShopUI:
    def setup_method(self):
        """每个用例执行前清理商城数据，避免购物车残留影响断言。"""
        self.client = RequestClient()
        self.client.reset_shop_data()

    @allure.story("加入购物车流程")
    def test_add_to_cart_flow(self, page: Page):
        """
        你的练手任务：
        1. 实例化 base_page = BasePage(page)
        2. 访问首页: base_page.navigate("/")
        3. 点击商品1的加入购物车按钮: base_page.click("#add-cart-1")
           (由于加入了 alert，你可能需要处理 dialog，或者直接点击)
        4. 点击导航栏去购物车: base_page.click("#nav-cart")
        5. 断言购物车页面中出现了这件商品 (通过 get_text 验证)
        """
        base_page = BasePage(page)
        base_page.navigate("/")

        page.on("dialog", lambda dialog: dialog.accept())
        base_page.click("#add-cart-1")
        base_page.click("#nav-cart")

        cart_text = base_page.get_text("#page-cart")
        assert "商品 ID: 1" in cart_text
        assert "数量: 1" in cart_text
    
