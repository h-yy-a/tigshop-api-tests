
import pytest
import requests
import os
BASE_URL = os.getenv(
    "TIGSHOP_BASE_URL",
    "https://java-b2c-pro.tigshop.cn"
)


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL



@pytest.fixture
def api_client():
    session = requests.Session()
    session.headers.update({
        "Accept": "application/json",
    "X-Shop-Id":"0"})

    yield session

    session.close()



@pytest.fixture
def auth_client(api_client, access_token):
    api_client.headers.update({
        "Authorization": f"Bearer {access_token}"
    })

    yield api_client

@pytest.fixture
def available_sku(api_client, base_url):
    response = api_client.get(
        f"{base_url}/api/product/product/list",
        params={
            "page": 1,
            "size": 20,
            "keyword": "茶"
        },
        timeout=15
    )

    assert response.status_code == 200, response.text

    body = response.json()
    assert body["code"] == 0

    products = body["data"]["records"]
    assert isinstance(products, list)

    for product in products:
        for sku in product.get("productSku", []):
            if sku.get("skuStock", 0) > 0:
                return {
                    "productId": product["productId"],
                    "skuId": sku["skuId"],
                    "shopId": product.get("shopId", 0),
                    "skuStock": sku["skuStock"]
                }

    pytest.fail("没有找到库存大于 0 的商品 SKU")



@pytest.fixture
def created_cart_item(auth_client, base_url, available_sku):
    product_id = available_sku["productId"]
    sku_id = available_sku["skuId"]
    shop_id = available_sku["shopId"]

    def get_cart_items():
        response = auth_client.get(
            f"{base_url}/api/cart/cart/list",
            timeout=15
        )

        assert response.status_code == 200, response.text

        body = response.json()
        assert body["code"] == 0

        return [
            cart
            for group in body["data"]["cartList"]
            for cart in group["carts"]
        ]

    existing_items = [
        item for item in get_cart_items()
        if item["productId"] == product_id
        and item["skuId"] == sku_id
    ]

    if existing_items:
        pytest.fail(
            f"购物车已存在 productId={product_id}，"
            f"skuId={sku_id}，不能自动删除原有数据"
        )

    add_response = auth_client.post(
        f"{base_url}/api/cart/cart/addToCart",
        json={
            "id": product_id,
            "skuId": sku_id,
            "number": 1,
            "skuItem": [
                {
                    "productId": product_id,
                    "skuId": sku_id,
                    "num": 1
                }
            ],
            "type": 0,
            "isQuick": False,
            "shopId": shop_id
        },
        timeout=15
    )

    assert add_response.status_code == 200, add_response.text

    add_body = add_response.json()

    assert add_body["code"] == 0, (
        f"加购失败：code={add_body.get('code')}，"
        f"message={add_body.get('message')}"
    )

    matching_items = [
        item for item in get_cart_items()
        if item["productId"] == product_id
        and item["skuId"] == sku_id
    ]

    if len(matching_items) != 1:
        pytest.fail(
            "加购后未找到唯一购物车记录："
            f"productId={product_id}，skuId={sku_id}"
        )

    cart_item = matching_items[0]
    cart_id = cart_item["cartId"]

    try:
        yield cart_item
    finally:
        delete_response = auth_client.post(
            f"{base_url}/api/cart/cart/removeItem",
            json={
                "cartIds": [cart_id]
            },
            timeout=15
        )

        assert delete_response.status_code == 200, (
            delete_response.text
        )

        delete_body = delete_response.json()

        assert delete_body["code"] == 0, (
            f"清理测试数据失败："
            f"code={delete_body.get('code')}，"
            f"message={delete_body.get('message')}"
        )


@pytest.fixture(scope="session")
def access_token(base_url):
    username = os.getenv("TIGSHOP_USERNAME", "123123")
    password = os.getenv("TIGSHOP_PASSWORD", "123123")

    response = requests.post(
        f"{base_url}/api/user/login/signin",
        json={
            "login_type": "password",
            "username": username,
            "password": password,
            "mobile": "",
            "mobile_code": "",
            "verify_token": ""
        },
        headers={
            "Accept": "application/json",
            "X-Shop-Id": "0"
        },
        timeout=15
    )

    assert response.status_code == 200, response.text

    body = response.json()

    assert body["code"] == 0, (
        f"登录失败：code={body.get('code')}，"
        f"message={body.get('message')}"
    )

    token = body["data"]["token"]

    assert isinstance(token, str)
    assert token

    return token