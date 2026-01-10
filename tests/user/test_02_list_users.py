def test_list_users(client):
    """
    Test listing users endpoint.
    
    Verifies:
    - Auth required (401 or 200)
    - Returns list of users
    - Clean up test user after test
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
        insertion_response = client.post("/users/create", json=user_data, headers=headers)

        assert insertion_response.status_code == 201
        
        data = insertion_response.json()
        user_id = data["id"]

        response = client.get("/users/", headers=headers)
        assert response.status_code == 200
        users = response.json()
        assert isinstance(users, list)

    finally:
        if user_id:
            delete_response = client.delete(f"/users/{user_id}/delete", headers=headers)
            assert delete_response.status_code == 204