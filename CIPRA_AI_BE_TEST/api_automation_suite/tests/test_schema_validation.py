import allure
from utils.api_client import APIClient


@allure.feature("Product Management")
@allure.story("Schema Validation")
def test_response_schema_fields():

    payload = {
        "name": "Schema Test Product",
        "category": "Electronics",
        "price": 19.99,
        "stock_quantity": 5
    }

    response = APIClient.create_product(payload)
    body = response.json()

    allure.attach(response.text, "Schema Response", allure.attachment_type.JSON)

    required_fields = ["id", "status", "created_at"]

    for field in required_fields:
        assert field in body

    assert isinstance(body.get("price", 0.0), float)

    # SQL Verification Query
    # SELECT stock_quantity FROM products WHERE id = '<product_id>';