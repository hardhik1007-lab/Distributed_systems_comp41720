# seed.py
from datetime import datetime
from utils import get_client, collection_with_concerns

DB = "ds_lab"
COLL = "user_profiles"

def main():
    client = get_client()
    coll = collection_with_concerns(client, DB, COLL, w="majority")

    docs = [
        {"user_id": 1, "username":"hardhik", "email": "hardhik@example.com", "last_login_time": datetime.utcnow()},
        {"user_id": 2, "username": "messi", "email": "messi@example.com", "last_login_time": datetime.utcnow()},
        {"user_id": 3, "username": "dhoni", "email": "dhoni@example.com", "last_login_time": datetime.utcnow()},
    ]
    res = coll.insert_many(docs, ordered=True)
    print(f"Inserted {len(res.inserted_ids)} docs with majority write concern. IDs: {res.inserted_ids}")

if __name__ == "__main__":
    main()