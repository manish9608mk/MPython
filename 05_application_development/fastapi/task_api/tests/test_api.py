"""In-process HTTP integration tests with a new temporary SQLite file per test."""
from datetime import datetime, timedelta, timezone
from secrets import token_hex

import jwt
import pytest
from fastapi.testclient import TestClient
from app.main import create_app
from app.security import AUDIENCE, ISSUER

@pytest.fixture
def client(tmp_path):
    secret = token_hex(32)
    with TestClient(create_app(f"sqlite:///{tmp_path / 'test.db'}",secret,initialize=True)) as c:
        yield c,secret

def account(c,name):
    data = {"username":name,"password":"example-only-password"}
    response = c.post("/api/v1/users",json=data)
    assert response.status_code == 201
    assert set(response.json()) == {"id","username"}
    login = c.post("/api/v1/login",json=data)
    assert login.status_code == 200
    return {"Authorization":"Bearer "+login.json()["access_token"]}

def test_crud_pagination(client):
    c,_ = client
    headers = account(c,"alice")
    a = c.post("/api/v1/tasks",json={"title":" read "},headers=headers)
    b = c.post("/api/v1/tasks",json={"title":"write"},headers=headers)
    assert a.status_code == b.status_code == 201
    item = a.json()
    assert item["title"] == "read" and not item["done"]
    path = f"/api/v1/tasks/{item['id']}"
    assert c.get(path,headers=headers).json() == item
    assert c.get("/api/v1/tasks?limit=1",headers=headers).json() == [item]
    assert c.get(f"/api/v1/tasks?after={item['id']}",headers=headers).json() == [b.json()]
    updated = c.put(path,json={"title":"read","done":True},headers=headers)
    assert updated.status_code == 200 and updated.json()["done"]
    assert c.get("/api/v1/tasks?done=true",headers=headers).json() == [updated.json()]
    deleted = c.delete(path,headers=headers)
    assert deleted.status_code == 204 and deleted.content == b""
    assert c.get(path,headers=headers).status_code == 404

def test_auth_and_ownership(client):
    c,_ = client
    a,b = account(c,"alice"),account(c,"bobby")
    task = c.post("/api/v1/tasks",json={"title":"private"},headers=a).json()
    path = f"/api/v1/tasks/{task['id']}"
    assert c.get(path).status_code == 401
    assert c.get(path,headers=b).status_code == 404
    assert c.put(path,json={"title":"other","done":True},headers=b).status_code == 404
    assert c.delete(path,headers=b).status_code == 404
    assert c.get("/api/v1/tasks",headers=b).json() == []
    assert c.get(path,headers=a).json() == task
    assert c.post("/api/v1/login",json={"username":"alice","password":"incorrect-password"}).status_code == 401

def test_invalid_and_duplicate(client):
    c,_ = client
    headers = account(c,"alice")
    assert c.post("/api/v1/users",json={"username":"ALICE","password":"example-only-password"}).status_code == 409
    assert c.post("/api/v1/tasks",json={"title":" "},headers=headers).status_code == 422
    assert c.post("/api/v1/tasks",json={"title":"a","owner_id":9},headers=headers).status_code == 422
    assert c.get("/api/v1/tasks?limit=101",headers=headers).status_code == 422
    assert c.post("/api/v1/tasks",json={"title":"a"},headers=headers).status_code == 201
    assert c.post("/api/v1/tasks",json={"title":"a"},headers=headers).status_code == 409
    assert c.post("/api/v1/tasks",json={"title":"b"},headers=headers).status_code == 201

def test_token_validation_and_docs(client):
    c,secret = client
    account(c,"alice")
    now = datetime.now(timezone.utc)
    claims = {"sub":"1","iss":ISSUER,"aud":AUDIENCE,"iat":now-timedelta(minutes=2),
              "exp":now-timedelta(minutes=1)}
    expired = jwt.encode(claims,secret,algorithm="HS256")
    assert c.get("/api/v1/tasks",headers={"Authorization":"Bearer "+expired}).status_code == 401
    claims["exp"] = now+timedelta(minutes=1)
    claims["aud"] = "wrong-audience"
    wrong = jwt.encode(claims,secret,algorithm="HS256")
    assert c.get("/api/v1/tasks",headers={"Authorization":"Bearer "+wrong}).status_code == 401
    assert c.get("/api/v1/tasks",headers={"Authorization":"Bearer invalid"}).status_code == 401
    health = c.get("/health")
    assert health.json() == {"status":"ok"} and health.headers["X-Request-ID"]
    assert "/api/v1/tasks" in c.get("/openapi.json").json()["paths"]

def test_validation_does_not_echo_password(client):
    c,_ = client
    response = c.post("/api/v1/users",json={"username":"alice","password":"too-short"})
    assert response.status_code == 422
    assert "too-short" not in response.text
