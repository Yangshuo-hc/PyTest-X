import allure
from common.request_client import RequestClient

@allure.feature("商品模块 API 测试")
class TestShopAPI:
    def setup_method(self):
        """每个用例执行前初始化客户端，并清理一下后端脏数据"""
        self.client = RequestClient()
        self.client.reset_shop_data()

    @allure.story("获取商品列表")
    def test_get_products(self):
        """
        你的练手任务 1：
        调用 self.client.get("/api/products")
        断言 response.status_code == 200
        断言 response.json()["code"] == 0
        断言 data 列表中至少有商品
        """
        response = self.client.get("/api/products")

        assert response.status_code == 200
        body = response.json()
        assert body["code"] == 0
        assert len(body["data"]) > 0
        
    @allure.story("加入购物车")
    def test_add_to_cart(self):
        """
        你的练手任务 2：
        构造 payload: {"product_id": 1, "quantity": 1}
        调用 self.client.post("/api/cart", json=payload)
        断言 code == 0 且提示成功
        然后调用获取购物车接口，断言购物车里面有这件商品
        """
        payload = {"product_id": 1, "quantity": 1}
        response = self.client.post("/api/cart", json=payload)

        assert response.status_code == 200
        body = response.json()
        assert body["code"] == 0
        assert body["msg"] == "Added to cart successfully"

        cart_response = self.client.get("/api/cart")
        assert cart_response.status_code == 200
        cart_body = cart_response.json()
        assert cart_body["code"] == 0
        assert payload in cart_body["data"]
