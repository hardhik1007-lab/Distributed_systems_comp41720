# strong_consistency_demo.py
from datetime import datetime
from utils import get_client, collection_with_concerns, timeit

DB = "ds_lab"
COLL = "user_profiles"

def main():
    client = get_client()
    coll_w = collection_with_concerns(client, DB, COLL, w="majority")
    coll_r = collection_with_concerns(client, DB, COLL, read_concern_level="majority", prefer_secondary=True)

    user_id = 1
    new_email = f"alice+{int(datetime.utcnow().timestamp())}@example.com"

    def do_update():
        return coll_w.update_one({"user_id": user_id}, {"$set": {"email": new_email, "last_login_time": datetime.utcnow()}})
    result, write_ms = timeit(do_update)
    print(f"[WRITE] w=majority matched={result.matched_count} modified={result.modified_count} latency_ms={write_ms:.2f}")

    def do_read():
        return coll_r.find_one({"user_id": user_id}, {"_id": 0, "user_id": 1, "email": 1, "last_login_time": 1})
    doc, read_ms = timeit(do_read)
    print(f"[READ] readConcern=majority doc={doc} latency_ms={read_ms:.2f}")

    print("Expectation: read reflects the latest email immediately (no staleness) due to majority concerns.")

if __name__ == "__main__":
    main()