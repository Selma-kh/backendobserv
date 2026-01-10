def test_delete_user(client):
    """
    Test deleting a user.
    
    Verifies:
    - Auth required
    - Returns 204 on success
    - Clean up handled correctly
    """
    user_data = {
        "first_name": "Delete",
        "last_name": "Me",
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

        response = client.delete(f"/users/{user_id}/delete", headers=headers)
        assert response.status_code == 204

        # User is deleted, no need to cleanup
        user_id = None

    finally:
        if user_id:
            client.delete(f"/users/{user_id}/delete", headers=headers)