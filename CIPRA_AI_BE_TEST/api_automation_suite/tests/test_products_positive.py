import pytest
import allure
from utils.api_client import APIClient


@allure.feature("Product Management")
@allure.story("Positive E2E Flow")
@allure.severity(allure.severity_level.CRITICAL)
def test_create_and_get_product(product_payload):

    with allure.step("Create product via POST /products"):
        create_response = APIClient.create_product(product_payload)
        allure.attach(create_response.text, "Create Response", allure.attachment_type.JSON)
        assert create_response.status_code == 201

    response_body = create_response.json()
    product_id = response_body["id"]

    with allure.step("Validate schema fields"):
        assert "id" in response_body
        assert "status" in response_body
        assert "created_at" in response_body

    with allure.step("Retrieve created product via GET /products/{id}"):
        get_response = APIClient.get_product(product_id)
        allure.attach(get_response.text, "Get Response", allure.attachment_type.JSON)
        assert get_response.status_code == 200

    retrieved_body = get_response.json()

    with allure.step("Validate response matches input"):
        assert retrieved_body["name"] == product_payload["name"]
        assert retrieved_body["price"] == product_payload["price"]
        assert retrieved_body["attributes"] == product_payload["attributes"]
        assert isinstance(retrieved_body["price"], float)