import os
os.environ.setdefault("SECRET_KEY", "test-secret-key")   # must be set BEFORE importing the app

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from main import app
from database import Base, get_db

@pytest.fixture()
def client():
    engine=create_engine("sqlite://",connect_args={"check_same_thread": False},poolclass=StaticPool,)
    TestingSession=sessionmaker(bind=engine)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db=TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db]=override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()

@pytest.fixture()
def auth_headers(client):
    client.post("/register", json={"username": "riya", "password": "secret123"})
    resp=client.post("/login", data={"username": "riya", "password": "secret123"})
    token=resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture()
def patient_data():
    return {"id":"P001", "name":"Riya", "city":"Delhi", "age":22,
            "gender":"female", "height":1.65, "weight":58}