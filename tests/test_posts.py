from api.jsonplaceholder_client import JsonPlaceholderClient

client=JsonPlaceholderClient()

def test_get_single_post():
    response=client.get_post(1)
    body=response.json()

    assert response.status_code == 200
    assert body["id"]==1
    assert body["title"]=="sunt aut facere repellat provident occaecati excepturi optio reprehenderit"
def test_get_all_posts():
    response=client.get_posts()
    body=response.json()

    assert response.status_code == 200
    assert len(body)==100
def test_invalid_post():
    response=client.get_post(999)
    assert response.status_code == 404
def test_create_post():
    payload={
        "title":"Test Post",
        "body":"This is a test post",
        "userId":1
    }
    response=client.create_post(payload)
    body=response.json()
    assert response.status_code == 201
    assert body["title"] == "Test Post"
    assert body["body"] == "This is a test post"
    assert body["userId"] == 1
def test_update_post():
    pass
def test_patch_post():
    pass
def test_delete_post():
    pass


