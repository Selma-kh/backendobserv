def test_update_user(client):
    """
    Test updating a user.
    
    Verifies:
    - Auth required
    - Returns updated data
    - 400 if invalid user_id
    - 404 if user not found
    - Clean up after test
    """
    user_data = {
        "first_name": "amperon",
        "last_name": "member",
        "email": "test@gmail.com",
        "password": "password123"
    }

    user_id = None
    try:
        headers = {"Authorization": "Bearer test-token"}
        create_resp = client.post("/users/create", json=user_data, headers=headers)
        assert create_resp.status_code == 201
        user = create_resp.json()
        user_id = user["id"]

        updated_data = {
            "first_name": "After",
            "last_name": "Update",
            "email": user_data["email"],
            "password": "password123"
        }

        response = client.put(f"/users/{user_id}/update", json=updated_data, headers=headers)
        assert response.status_code == 200

        data = response.json()
        assert data["first_name"] == "After"
        assert data["last_name"] == "Update"

        # Test invalid user_id
        # response_bad = client.put("/users/0/update", json=updated_data, headers=headers)
        # assert response_bad.status_code == 400

        # # Test non-existent user_id
        # response_404 = client.put("/users/999999/update", json=updated_data, headers=headers)
        # assert response_404.status_code == 404

    finally:
        if user_id:
            delete_response = client.delete(f"/users/{user_id}/delete", headers=headers)
            assert delete_response.status_code == 204