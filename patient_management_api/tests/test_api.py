def test_register(client):
    response=client.post("/register",json={"username": "riya", "password": "secret123"})
    assert response.status_code==201

def test_register_twice(client):
    data={"username": "riya", "password": "secret123"}
    client.post("/register",json=data)
    response=client.post("/register",json=data)
    assert response.status_code==409

def test_login_wrong_password(client):
    client.post("/register", json={"username": "riya", "password": "secret123"})
    response=client.post("/login", data={"username": "riya", "password": "wrongpass"})
    assert response.status_code==401

def test_create_without_token(client):
    patient={"id": "P001", "name": "Riya", "city": "Delhi", "age": 22,
               "gender": "female", "height": 1.65, "weight": 58}
    response=client.post("/create", json=patient)
    assert response.status_code==401

def test_create_and_fetch(client, auth_headers):
    patient = {"id": "P001", "name": "Riya", "city": "Delhi", "age": 22,
               "gender": "female", "height": 1.65, "weight": 58}
    created = client.post("/create", json=patient, headers=auth_headers)
    assert created.status_code == 201

    fetched = client.get("/patient/P001")
    assert fetched.status_code == 200
    assert fetched.json()["bmi"] == 21.3

def test_delete(client,auth_headers):
    patient = {"id": "P001", "name": "Riya", "city": "Delhi", "age": 22,
                   "gender": "female", "height": 1.65, "weight": 58}
    client.post("/create", json=patient, headers=auth_headers)
    deleted=client.delete("/delete/P001",headers=auth_headers)
    assert deleted.status_code == 200
    fetched = client.get("/patient/P001")
    assert fetched.status_code==404

def test_verdict_overweight(client, auth_headers):
    patient = {"id": "P002", "name": "Sam", "city": "Delhi", "age": 30,
               "gender": "male", "height": 1.0, "weight": 25}
    client.post("/create", json=patient, headers=auth_headers)
    assert client.get("/patient/P002").json()["verdict"] == "Overweight"