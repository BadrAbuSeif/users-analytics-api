USER = {"name": "Sara", "email": "sara@example.com", "age": 30}


def test_user_lifecycle(client):
    user_id = client.post("/users/", json=USER).json()["id"]

    response = client.put(f"/users/{user_id}", json={"age": 31, "name": None})
    assert response.json()["age"] == 31
    assert response.json()["name"] == "Sara"

    assert client.delete(f"/users/{user_id}").status_code == 204
    assert client.get(f"/users/{user_id}").status_code == 404


def test_duplicate_email_is_rejected(client):
    client.post("/users/", json=USER)
    assert client.post("/users/", json=USER).status_code == 409


def test_invalid_input(client):
    assert client.get("/users/abc").status_code == 404
    assert client.get("/users/", params={"limit": 1000}).status_code == 422
    assert client.post("/users/", json={**USER, "age": -1}).status_code == 422


def test_analytics(client):
    assert client.get("/analytics/age-distribution").json() == {}

    client.post("/users/", json=USER)
    client.post("/users/", json={**USER, "email": "omar@example.com", "age": 20})

    assert client.get("/analytics/users").json()["average_age"] == 25.0
    assert client.get("/analytics/operations").json() == {"create": 2}
    assert sum(client.get("/analytics/activity-by-hour").json().values()) == 2


def test_post_image_is_saved_and_removed(client, tmp_path):
    response = client.post(
        "/posts/",
        data={"title": "Hello", "content": "World"},
        files={"image": ("evil.html", b"fake-image", "image/png")},
    )
    assert response.status_code == 201
    post = response.json()
    assert post["images"].endswith(".png")
    assert len(list(tmp_path.iterdir())) == 1

    assert client.delete(f"/posts/{post['id']}").status_code == 204
    assert list(tmp_path.iterdir()) == []


def test_non_image_upload_is_rejected(client):
    response = client.post(
        "/posts/",
        data={"title": "Hello", "content": "World"},
        files={"image": ("notes.txt", b"text", "text/plain")},
    )
    assert response.status_code == 400
