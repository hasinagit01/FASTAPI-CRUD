def create_task(client, title="Ma tâche", description="Description"):
    return client.post("/tasks/", json={"title": title, "description": description})


class TestListTasks:
    def test_empty_list(self, client):
        r = client.get("/tasks/")
        assert r.status_code == 200
        assert r.json()["data"] == []

    def test_returns_created_task(self, client):
        create_task(client)
        r = client.get("/tasks/")
        assert len(r.json()["data"]) == 1

    def test_pagination_meta_present(self, client):
        create_task(client)
        r = client.get("/tasks/")
        meta = r.json()["meta"]
        assert "current_page" in meta
        assert "total" in meta
        assert "from" in meta

    def test_pagination_page_and_limit(self, client):
        for i in range(5):
            create_task(client, title=f"Tâche {i + 1}")
        r = client.get("/tasks/?page=1&limit=2")
        assert r.status_code == 200
        assert len(r.json()["data"]) == 2
        assert r.json()["meta"]["per_page"] == 2

    def test_invalid_page_returns_422(self, client):
        r = client.get("/tasks/?page=0")
        assert r.status_code == 422

    def test_limit_above_100_returns_422(self, client):
        r = client.get("/tasks/?limit=200")
        assert r.status_code == 422


class TestGetTask:
    def test_success(self, client):
        task_id = create_task(client).json()["data"]["id"]
        r = client.get(f"/tasks/{task_id}")
        assert r.status_code == 200
        assert r.json()["data"]["id"] == task_id

    def test_not_found(self, client):
        r = client.get("/tasks/999")
        assert r.status_code == 404
        assert "error" in r.json()


class TestCreateTask:
    def test_success(self, client):
        r = create_task(client)
        assert r.status_code == 201
        data = r.json()["data"]
        assert data["title"] == "Ma tâche"
        assert data["description"] == "Description"
        assert "id" in data
        assert "created_at" in data

    def test_title_too_short_returns_422(self, client):
        r = client.post("/tasks/", json={"title": "x"})
        assert r.status_code == 422

    def test_description_optional(self, client):
        r = client.post("/tasks/", json={"title": "Titre valide"})
        assert r.status_code == 201

    def test_duplicate_title_returns_422(self, client):
        create_task(client, title="Titre unique")
        r = create_task(client, title="Titre unique")
        assert r.status_code == 422


class TestUpdateTask:
    def test_success(self, client):
        task_id = create_task(client).json()["data"]["id"]
        r = client.put(f"/tasks/{task_id}", json={"title": "Modifié", "description": "Nouvelle"})
        assert r.status_code == 200
        assert r.json()["data"]["title"] == "Modifié"

    def test_not_found_returns_404(self, client):
        r = client.put("/tasks/999", json={"title": "Titre", "description": ""})
        assert r.status_code == 404

    def test_title_too_short_returns_422(self, client):
        task_id = create_task(client).json()["data"]["id"]
        r = client.put(f"/tasks/{task_id}", json={"title": "x", "description": ""})
        assert r.status_code == 422


class TestDeleteTasks:
    def test_success_single(self, client):
        task_id = create_task(client).json()["data"]["id"]
        r = client.request("DELETE", "/tasks/", json={"ids": [task_id]})
        assert r.status_code == 200
        assert r.json()["data"]["deleted"] == 1

    def test_partial_delete(self, client):
        task_id = create_task(client).json()["data"]["id"]
        r = client.request("DELETE", "/tasks/", json={"ids": [task_id, 999]})
        assert r.json()["data"]["requested"] == 2
        assert r.json()["data"]["deleted"] == 1

    def test_empty_ids_returns_422(self, client):
        r = client.request("DELETE", "/tasks/", json={"ids": []})
        assert r.status_code == 422
