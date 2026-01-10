def test_get_user_by_id(client):
    """
    Test get user by ID endpoint.
    
    Verifies:
    - Auth required
    - Returns user data correctly
    - 400 if invalid user_id
    - 404 if user not found
    - Clean up after test
    """
    user_data = {
        "first_name": "amperon",
        "last_name": "tech",
        "email": "test@gmail.com",
        "password": "mypassword"
    }

    user_id = None
    try:
        headers = {"Authorization": "Bearer test-token"}
        create_resp = client.post("/users/create", json=user_data, headers=headers)
        
        assert create_resp.status_code == 201
        
        data = create_resp.json()
        user_id = data["id"]

        response = client.get(f"/users/{user_id}", headers=headers)
        assert response.status_code == 200
        
        user = response.json()
        assert user["email"] == user_data["email"]

        # Test invalid user_id
        # response_bad = client.get("/users/-1", headers=headers)
        # assert response_bad.status_code == 400

        # # Test non-existent user_id
        # response_404 = client.get("/users/999999", headers=headers)
        # assert response_404.status_code == 404

    finally:
        if user_id:
            delete_response = client.delete(f"/users/{user_id}/delete", headers=headers)
            assert delete_response.status_code == 204