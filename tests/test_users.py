import requests
from api.routes import BASE_URL
from api.jsonplaceholder_client import JsonPlaceholderClient

client=JsonPlaceholderClient()
def test_get_single_user():
    response=client.get_user(1)

    body=response.json()

    assert response.status_code == 200

def test_get_all_users():
    response=client.get_users()

    body=response.json()

    assert response.status_code == 200
    assert len(body)==10
    

def test_invalid_user():
    response=client.get_user(999)
    # response=requests.get(f"{BASE_URL}/users/999")

    assert response.status_code == 404


def test_create_user():
    payload={
        "name": "John Doe",
        "username": "johndoe",
        "email":"sudeep@test.com"
    }
    response=client.create_user(payload)
    body=response.json()

    assert response.status_code ==201
    assert body["name"]=="John Doe"
    assert body["username"]=="johndoe"
    assert body["email"]=="sudeep@test.com"


def test_update_user():
    payload={
        "name":"Updated User",
        "email":"updated@test.com"
    }
    response=client.update_user(1,payload)

    body=response.json()
    assert response.status_code ==200
    assert body["name"]=="Updated User"
    assert body["email"]=="updated@test.com"

def test_patch_user():
    payload={
        "name":"Patched User"
    }
    response=client.patch_user(1,payload)

    body=response.json()
    assert response.status_code ==200
    assert body["name"]=="Patched User"

 
def test_delete_user():
    response=client.delete_user(1)

    assert response.status_code ==200


