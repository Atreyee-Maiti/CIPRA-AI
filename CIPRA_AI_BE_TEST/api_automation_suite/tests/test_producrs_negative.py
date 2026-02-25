import allure
from utils.api_client import APIClient


@allure.feature("Product Management")
@allure.story("Negative Validation")
def test_create_product_negative_price():

    payload = {
        "name": "Invalid Product",
        "category": "Electronics",
        "price": -5.00,
        "stock_quantity": 10
    }

    response = APIClient.create_product(payload)
    allure.attach(response.text, "Negative Price Response", allure.attachment_type.JSON)
    assert response.status_code == 400


@allure.feature("Product Management")
@allure.story("Negative Validation")
def test_create_product_missing_name():

    payload = {
        "category": "Electronics",
        "price": 10.00,
        "stock_quantity": 10
    }

    response = APIClient.create_product(payload)
    allure.attach(response.text, "Missing Name Response", allure.attachment_type.JSON)
    assert response.status_code == 400