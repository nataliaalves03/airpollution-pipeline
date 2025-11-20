import pytest
from fastapi.testclient import TestClient

from src.api import app

client = TestClient(app)

BASE_URL = "http://127.0.0.1:8000/statistics"


def assert_status_code(response, expected_status=200):
    """Check if the response status code is as expected."""
    assert response.status_code == expected_status, f"Expected {expected_status}, but got {response.status_code}."


def assert_key_in_dict(data, key, parent="Response"):
    """Check if the key exists in the dictionary and raise a clear message if not."""
    assert key in data, f"{parent} does not contain '{key}'."


def assert_statistics_keys(stats):
    """Check that required keys exist in statistics objects."""
    required_keys = ["name", "average", "median", "std"]
    for key in required_keys:
        assert_key_in_dict(stats, key, parent="Statistics object")


# Test get countries
def test_get_countries():
    url = f"{BASE_URL}/countries"
    headers = {"Accept": "application/json"}

    response = client.get(url, headers=headers)
    assert_status_code(response)

    data = response.json()
    assert_key_in_dict(data, "countries")

    first_country = data["countries"][0]
    assert_key_in_dict(first_country, "entity", parent="Country object")
    assert_key_in_dict(first_country, "code", parent="Country object")
    assert_key_in_dict(first_country, "statistics", parent="Country object")

    first_stat = first_country["statistics"][0]
    assert_statistics_keys(first_stat)


# Test get years
def test_get_years():
    url = f"{BASE_URL}/years"
    headers = {"Accept": "application/json"}

    response = client.get(url, headers=headers)
    assert_status_code(response)

    data = response.json()
    assert_key_in_dict(data, "years")

    first_year = data["years"][0]
    assert_key_in_dict(first_year, "year", parent="Year object")
    assert_key_in_dict(first_year, "statistics", parent="Year object")

    first_stat = first_year["statistics"][0]
    assert_statistics_keys(first_stat)
