import pytest
@pytest.mark.smoke
@pytest.mark.parametrize(
    "keyword, expect_results",
    [
        ("茶", True),
        ("xyz不存在商品123", False)
    ],
    ids=[
         "has_results",
         "no_results"
    ]
)
def test_product_search(api_client,base_url,keyword, expect_results):
    response = api_client.get(
        f"{base_url}/api/product/product/list",
         params={
             "keyword": keyword,
             "page":1,
             "size":10},
        timeout=15

    )

    assert response.status_code == 200, (
        f"请求失败：{response.status_code}，"
        f"响应：{response.text}"
    )

    body = response.json()

    assert body["code"] == 0, (
        f"业务失败：code={body.get('code')}，"
        f"message={body.get('message')}"
    )

    data = body["data"]

    assert isinstance(data, dict)
    assert "records" in data
    assert isinstance(data["records"], list)
    assert isinstance(data["total"], int)

    if expect_results:
        assert data["total"] > 0
        assert len(data["records"]) > 0
    else:
        assert data["total"] == 0
        assert data["records"] == []

    for product in data["records"]:
        assert isinstance(product, dict)
        assert isinstance(product["productId"], int)
        assert isinstance(product["productName"], str)
        assert product["productName"]
