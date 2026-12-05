import pytest


@pytest.mark.security
def test_cart_requires_login(api_client, base_url):
    response = api_client.get(
        f"{base_url}/api/cart/cart/list",
        timeout=15
    )

    assert response.status_code == 200, response.text

    body = response.json()

    assert body["code"] == 401, (
        f"未登录访问购物车应返回 401，"
        f"实际 code={body.get('code')}，"
        f"message={body.get('message')}"
    )

@pytest.mark.smoke
def test_cart_with_login(auth_client, base_url):
    response = auth_client.get(
        f"{base_url}/api/cart/cart/list",
        timeout=15
    )

    assert response.status_code == 200, response.text

    body = response.json()

    assert body["code"] == 0, (
        f"登录后访问购物车失败："
        f"code={body.get('code')}，"
        f"message={body.get('message')}"
    )

    data = body["data"]

    assert isinstance(data, dict)
    assert isinstance(data["cartList"], list)