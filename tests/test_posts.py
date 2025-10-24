"""
Simple test cases for Posts API.
"""

import pytest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from utils.api_client import APIClient

@pytest.fixture
def api_client():
    return APIClient("https://jsonplaceholder.typicode.com")

@pytest.mark.smoke
@pytest.mark.api
def test_get_all_posts(api_client):
    """Test getting all posts"""
    response = api_client.get("/posts")
    
    assert response is not None
    assert isinstance(response, list)
    assert len(response) > 0

@pytest.mark.api
def test_get_single_post(api_client):
    """Test getting a single post"""
    response = api_client.get("/posts/1")
    
    assert response is not None
    assert response["id"] == 1
    assert "title" in response
    assert "body" in response

@pytest.mark.api
def test_create_post(api_client):
    """Test creating a new post"""
    post_data = {
        "title": "Test Post",
        "body": "This is a test post",
        "userId": 1
    }
    
    response = api_client.post("/posts", post_data)
    
    assert response is not None
    assert response["title"] == post_data["title"]
    assert response["body"] == post_data["body"]

@pytest.mark.api
def test_update_post(api_client):
    """Test updating a post"""
    post_data = {
        "id": 1,
        "title": "Updated Post",
        "body": "This is an updated post",
        "userId": 1
    }
    
    response = api_client.put("/posts/1", post_data)
    
    assert response is not None
    assert response["title"] == post_data["title"]
    assert response["body"] == post_data["body"]

@pytest.mark.api
def test_delete_post(api_client):
    """Test deleting a post"""
    response = api_client.delete("/posts/1")
    
    # Delete should return empty response or success status
    assert response is not None
