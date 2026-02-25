import requests
from config.config import BASE_URL, HEADERS


class APIClient:

    @staticmethod
    def create_product(payload):
        return requests.post(f"{BASE_URL}/products", json=payload, headers=HEADERS)

    @staticmethod
    def get_product(product_id):
        return requests.get(f"{BASE_URL}/products/{product_id}", headers=HEADERS)