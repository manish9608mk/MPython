"""Opt-in real MongoDB lab using a uniquely named disposable collection.

Set MPYTHON_MONGO_URI and MPYTHON_MONGO_DB explicitly. Use a local
learning database. The script creates one new collection and removes
only that collection in finally. No pre-existing collection is edited.
"""
import os
from uuid import uuid4

def main():
    from pymongo import MongoClient, ASCENDING
    uri = os.environ.get("MPYTHON_MONGO_URI")
    database = os.environ.get("MPYTHON_MONGO_DB")
    if not uri or not database:
        raise SystemExit("Set MPYTHON_MONGO_URI and MPYTHON_MONGO_DB for a disposable learning database")
    name = "mpython_lab_" + uuid4().hex
    with MongoClient(uri, serverSelectionTimeoutMS=5000) as client:
        client.admin.command("ping")
        db = client[database]
        collection = db.create_collection(name)
        try:
            collection.create_index([("sku", ASCENDING)], unique=True)
            collection.create_index([("category", ASCENDING),("amount", ASCENDING)])
            collection.insert_many([
                {"sku":"a","category":"book","amount":100,"tags":["python","sql"]},
                {"sku":"b","category":"book","amount":200,"tags":["python"]},
                {"sku":"c","category":"course","amount":300,"tags":["sql"]},
            ])
            assert collection.count_documents({"tags":"python"}) == 2
            found = list(collection.find({"category":"book","amount":{"$gte":100}},
                        {"_id":0,"sku":1}).sort("sku",1))
            assert found == [{"sku":"a"},{"sku":"b"}]
            result = collection.update_one({"sku":"a"},{"$inc":{"amount":50},"$addToSet":{"tags":"python"}})
            assert result.matched_count == result.modified_count == 1
            totals = list(collection.aggregate([
                {"$group":{"_id":"$category","total":{"$sum":"$amount"}}},
                {"$sort":{"_id":1}}
            ]))
            assert totals == [{"_id":"book","total":350},{"_id":"course","total":300}]
            assert list(collection.find({"sku":"a"}).explain().keys())
            assert collection.delete_one({"sku":"c"}).deleted_count == 1
            assert collection.count_documents({}) == 2
        finally:
            collection.drop()
    print("MongoDB live query, index and aggregation checks passed")

if __name__ == "__main__":
    main()
