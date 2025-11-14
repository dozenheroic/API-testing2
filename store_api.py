from base_request import BaseRequest, BASE_URL_PETSTORE

class StoreAPI(BaseRequest):
    def __init__(self):
        super().__init__(BASE_URL_PETSTORE)

    def get_inventory(self):
        return self.get("store", "inventory")

    def create_order(self, order_id, body):
        return self.post("store", f"order/{order_id}", body)

    def get_order(self, order_id):
        return self.get("store", f"order/{order_id}")

    def delete_order(self, order_id):
        return self.delete("store", f"order/{order_id}")
