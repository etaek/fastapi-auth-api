import pytest
from fastapi.testclient import TestClient
from main import app
import os
import json

client = TestClient(app)

def setup_module():
    """Clean up test data before running tests"""
    if os.path.exists("users.json"):
        os.remove("users.json")

def test_root_endpoint():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "FastAPI Authentication Server" in data["message"]

def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data
    assert "users_count" in data

def test_user_registration():
    """Test user registration"""
    user_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    response = client.post("/register", json=user_data)
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == user_data["email"]
    assert "created_at" in data

def test_duplicate_registration():
    """Test duplicate email registration"""
    user_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    # First registration should succeed
    response1 = client.post("/register", json=user_data)
    assert response1.status_code == 201
    
    # Second registration should fail
    response2 = client.post("/register", json=user_data)
    assert response2.status_code == 409
    assert "Email already registered" in response2.json()["detail"]

def test_user_login():
    """Test user login"""
    # Register user first
    user_data = {
        "email": "login@example.com",
        "password": "loginpassword123"
    }
    client.post("/register", json=user_data)
    
    # Login
    response = client.post("/login", json=user_data)
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_invalid_login():
    """Test login with invalid credentials"""
    user_data = {
        "email": "nonexistent@example.com",
        "password": "wrongpassword"
    }
    response = client.post("/login", json=user_data)
    assert response.status_code == 401
    assert "Invalid email or password" in response.json()["detail"]

def test_protected_endpoint():
    """Test protected endpoint with valid token"""
    # Register and login user
    user_data = {
        "email": "protected@example.com",
        "password": "protectedpassword123"
    }
    client.post("/register", json=user_data)
    login_response = client.post("/login", json=user_data)
    token = login_response.json()["access_token"]
    
    # Access protected endpoint
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/me", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == user_data["email"]

def test_protected_endpoint_without_token():
    """Test protected endpoint without token"""
    response = client.get("/me")
    assert response.status_code == 403

def test_protected_endpoint_invalid_token():
    """Test protected endpoint with invalid token"""
    headers = {"Authorization": "Bearer invalid_token"}
    response = client.get("/me", headers=headers)
    assert response.status_code == 401
