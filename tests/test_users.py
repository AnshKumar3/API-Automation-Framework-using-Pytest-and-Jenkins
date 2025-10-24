"""
Simple test cases for Users API. 
"""

import pytest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from utils.api_client import APIClient

@pytest.fixture
def api_client():
    return APIClient("https://reqres.in/api")

@pytest.mark.smoke
@pytest.mark.api
def test_get_users_list(api_client):
    """Test getting list of users"""
    response = api_client.get("/users")
    
    assert response is not None
    assert "data" in response
    assert isinstance(response["data"], list)
    assert len(response["data"]) > 0

@pytest.mark.api
def test_get_single_user(api_client):
    """Test getting a single user"""
    response = api_client.get("/users/1")
    
    assert response is not None
    assert "data" in response
    assert response["data"]["id"] == 1
    assert "email" in response["data"]

@pytest.mark.api
def test_create_user(api_client):
    """Test creating a new user"""
    user_data = {
        "name": "Test User",
        "job": "Software Engineer"
    }
    
    response = api_client.post("/users", user_data)
    
    assert response is not None
    assert "id" in response
    assert response["name"] == user_data["name"]
    assert response["job"] == user_data["job"]

@pytest.mark.api
def test_update_user(api_client):
    """Test updating a user"""
    user_data = {
        "name": "Updated User",
        "job": "Senior Software Engineer"
    }
    
    response = api_client.put("/users/1", user_data)
    
    assert response is not None
    assert response["name"] == user_data["name"]
    assert response["job"] == user_data["job"]

@pytest.mark.api
def test_delete_user(api_client):
    """Test deleting a user"""
    response = api_client.delete("/users/1")
    
    # Delete should return empty response or success status
    assert response is not None
