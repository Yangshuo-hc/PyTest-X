from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import os

app = FastAPI(title="本地测试商城 API")

# 配置 Jinja2 模板，用于渲染前端页面
templates_dir = os.path.join(os.path.dirname(__file__), "templates")
templates = Jinja2Templates(directory=templates_dir)

# ----------------- 模拟数据库 -----------------
PRODUCTS = [
    {"id": 1, "name": "Python自动化测试实战", "price": 99.0, "desc": "从零开始学自动化框架搭建"},
    {"id": 2, "name": "高级测试开发进阶", "price": 199.0, "desc": "CI/CD、Docker与测试架构师之路"},
    {"id": 3, "name": "性能测试从入门到精通", "price": 129.0, "desc": "JMeter实战解析"},
]
CART = []
ORDERS = []
COMMENTS = []

# ----------------- 数据模型 -----------------
class CartItem(BaseModel):
    product_id: int
    quantity: int = 1

class CommentModel(BaseModel):
    product_id: int
    content: str

# ----------------- 前端 UI 路由 -----------------
# 因为 Vue 使用 {{ }}，Jinja2 也使用 {{ }}，会产生冲突。
# 我们不修改 Jinja2，而是直接返回 HTML 文件内容，不经过 Jinja2 渲染
@app.get("/", response_class=HTMLResponse)
async def index():
    """渲染首页 SPA"""
    with open(os.path.join(templates_dir, "index.html"), "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

# ----------------- 后端 API 路由 -----------------
@app.get("/api/products")
def get_products():
    """获取商品列表"""
    return {"code": 0, "msg": "success", "data": PRODUCTS}

@app.post("/api/cart")
def add_to_cart(item: CartItem):
    """加入购物车"""
    # 简单校验商品是否存在
    if not any(p["id"] == item.product_id for p in PRODUCTS):
        raise HTTPException(status_code=404, detail="Product not found")
    CART.append(item.dict())
    return {"code": 0, "msg": "Added to cart successfully"}

@app.get("/api/cart")
def get_cart():
    """获取购物车列表"""
    return {"code": 0, "msg": "success", "data": CART}

@app.post("/api/order")
def create_order():
    """下单 (清空购物车并生成订单)"""
    if not CART:
        return {"code": 400, "msg": "Cart is empty"}
    
    order_id = f"ORD2026{len(ORDERS) + 1000}"
    new_order = {
        "order_id": order_id,
        "items": CART.copy(),
        "status": "pending"  # 状态: pending -> paid
    }
    ORDERS.append(new_order)
    CART.clear()
    return {"code": 0, "msg": "Order created", "data": {"order_id": order_id}}

@app.get("/api/orders")
def get_orders():
    """获取订单列表"""
    return {"code": 0, "msg": "success", "data": ORDERS}

@app.post("/api/pay")
def pay_order(order_id: str):
    """订单付款"""
    for order in ORDERS:
        if order["order_id"] == order_id:
            if order["status"] == "paid":
                return {"code": 400, "msg": "Order is already paid"}
            order["status"] = "paid"
            return {"code": 0, "msg": "Payment successful"}
    return {"code": 404, "msg": "Order not found"}

@app.post("/api/comments")
def add_comment(comment: CommentModel):
    """添加评论"""
    COMMENTS.append(comment.dict())
    return {"code": 0, "msg": "Comment added successfully"}

@app.get("/api/comments/{product_id}")
def get_comments(product_id: int):
    """获取某个商品的评论"""
    product_comments = [c for c in COMMENTS if c["product_id"] == product_id]
    return {"code": 0, "msg": "success", "data": product_comments}

# 重置接口，用于在测试用例 setup 时清理脏数据
@app.post("/api/reset")
def reset_data():
    CART.clear()
    ORDERS.clear()
    COMMENTS.clear()
    return {"code": 0, "msg": "All data has been reset"}
