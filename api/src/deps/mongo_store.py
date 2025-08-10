from pymongo import MongoClient, ASCENDING

class MongoStore:
    def __init__(self, uri: str, db_name: str):
        self.client = MongoClient(uri)
        self.db = self.client[db_name]
        self.products = self.db["products"]
        self.logs = self.db["logs"]
        self.products.create_index([("product_id", ASCENDING)], unique=True)

    def upsert_product(self, doc: dict):
        self.products.update_one({"product_id": doc["product_id"]}, {"$set": doc}, upsert=True)

    def get_product(self, product_id: str) -> dict | None:
        return self.products.find_one({"product_id": product_id}, {"_id": 0})

    def log(self, record: dict):
        self.logs.insert_one(record)
