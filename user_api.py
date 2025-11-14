from base_request import BaseRequest, BASE_URL_PETSTORE

class UserAPI(BaseRequest):
    def __init__(self):
        super().__init__(BASE_URL_PETSTORE)

    def create_user(self, username, body):
        return self.post('user', username, body)

    def get_user(self, username):
        return self.get('user', username)

    def delete_user(self, username):
        return self.delete('user', username)

    def login_user(self, username, password):
        endpoint_id = f"login?username={username}&password={password}"
        return self.get("user", endpoint_id, expected_error=False)
