import pprint
from store_api import StoreAPI

def test_store_api():
    api = StoreAPI()

    inventory = api.get_inventory()
    pprint.pprint(inventory)

    body = {
        "id": 10,
        "petId": 2,
        "quantity": 1,
        "shipDate": "2025-01-01T00:00:00.000Z",
        "status": "placed",
        "complete": False
    }

    msg = api.create_order(10, body)
    pprint.pprint(msg)

    order = api.get_order(10)
    assert order["id"] == 10
    pprint.pprint(order)

    deleted = api.delete_order(10)
    pprint.pprint(deleted)
