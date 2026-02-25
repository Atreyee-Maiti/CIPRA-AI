import os

BASE_URL = os.getenv("BASE_URL", "https://api.example-store.com/v1")
API_KEY = os.getenv("API_KEY", "qa-test-2026")

HEADERS = {
    "x-api-key": API_KEY,
    "Content-Type": "application/json"
}