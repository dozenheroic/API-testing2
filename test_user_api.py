import pprint
from user_api import UserAPI

def test_user_api():
    api = UserAPI()

    body = {
        "id": 1,
        "username": "alex",
        "firstName": "Alex",
        "lastName": "Black",
        "email": "alex@example.com",
        "password": "12345",
        "phone": "123456",
        "userStatus": 1
    }

    msg = api.create_user("alex", body)
    pprint.pprint(msg)

    data = api.get_user("alex")
    assert data["username"] == "alex"

    login_info = api.login_user("alex", "12345")
    pprint.pprint(login_info)

    delete_msg = api.delete_user("alex")
    pprint.pprint(delete_msg)
