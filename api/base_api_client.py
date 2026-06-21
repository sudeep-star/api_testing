import requests
from api.routes import BASE_URL


class BaseApiClient:

    def get(self, endpoint, params=None, headers=None):
        return requests.get(
            f"{BASE_URL}{endpoint}",
            params=params,
            headers=headers
        )

    def post(self, endpoint, json=None, headers=None):
        return requests.post(
            f"{BASE_URL}{endpoint}",
            json=json,
            headers=headers
        )

    def put(self, endpoint, json=None, headers=None):
        return requests.put(
            f"{BASE_URL}{endpoint}",
            json=json,
            headers=headers
        )

    def delete(self, endpoint, headers=None):
        return requests.delete(
            f"{BASE_URL}{endpoint}",
            headers=headers
        )
    def patch(self, endpoint, json=None, headers=None):
        return requests.patch(
                 f"{BASE_URL}{endpoint}",
                            json=json,
                            headers=headers
    )