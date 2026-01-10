def test_create_user(client):
    """
    Test the user creation endpoint.
    
    Verifies:
    - User creation returns 201 Created
    - Returned data matches input
    - Requires no auth (or add auth header if your create requires token)
    - Clean up deletes user after test
    """
    user_data = {
        "first_name": "amperon",
        "last_name": "tech",
        "email": "test@gmail.com",
        "password": "mypassword"
    }

    user_id = None
    try:
        # Add Authorization header if your create endpoint requires token
        headers = {"Authorization": "Bearer test-token"}
        response = client.post("/users/create", json=user_data, headers=headers)
        assert response.status_code == 201

        data = response.json()
        user_id = data["id"]

        assert data["email"] == user_data["email"]
        assert data["first_name"] == user_data["first_name"]
        assert data["last_name"] == user_data["last_name"]
        
    finally:
        if user_id:
            delete_response = client.delete(f"/users/{user_id}/delete", headers=headers)
            assert delete_response.status_code == 204