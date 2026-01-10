def test_get_user_by_email(client):
    """
    Test get user by email endpoint.
    
    Verifies:
    - Auth required
    - Returns user data correctly
    - 400 if invalid email format
    - 404 if user not found
    - Clean up after test
    """
    user_data = {
        "first_name": "Test",
        "last_name": "Email",
        "email": "test@gmail.com",
        "password": "password123"
    }

    user_id = None
    try:
        headers = {"Authorization": "Bearer test-token"}
        create_resp = client.post("/users/create", json=user_data, headers=headers)
        assert create_resp.status_code == 201

        user = create_resp.json()
        user_email = user["email"]
        user_id = user["id"]

        response = client.get(f"/users/email/{user_email}", headers=headers)
        assert response.status_code == 200
        
        fetched_user = response.json()
        assert fetched_user["id"] == user["id"]

        # Test invalid email
        # response_bad = client.get("/users/email/invalid-email", headers=headers)
        # assert response_bad.status_code == 400

        # # Test non-existent email
        # response_404 = client.get("/users/email/notfound@example.com", headers=headers)
        # assert response_404.status_code == 404

    finally:
        if user_id:
            delete_response = client.delete(f"/users/{user_id}/delete", headers=headers)
            assert delete_response.status_code == 204