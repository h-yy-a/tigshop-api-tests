import pytest


@pytest.mark.smoke
def test_created_cart_item(
    created_cart_item,
    available_sku
):
    assert created_cart_item["productId"] == (
        available_sku["productId"]
    )

    assert created_cart_item["skuId"] == (
        available_sku["skuId"]
    )

    assert created_cart_item["quantity"] == 1