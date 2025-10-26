# eventual_consistency_demo.py
import time
from datetime import datetime
from utils import get_client, collection_with_concerns, timeit

DB = "ds_lab"
COLL = "user_profiles"

def main():
    client = get_client()
    coll_w = collection_with_concerns(client, DB, COLL, w=1)
    coll_r = collection_with_concerns(client, DB, COLL, read_concern_level="local", prefer_secondary=True)

    user_id = 2
    new_email = f"bob+{int(datetime.utcnow().timestamp())}@example.com"

    def do_update():
        return coll_w.update_one({"user_id": user_id}, {"$set": {"email": new_email, "last_login_time": datetime.utcnow()}})
    result, write_ms = timeit(do_update)
    print(f"[WRITE] w=1 matched={result.matched_count} modified={result.modified_count} latency_ms={write_ms:.2f}")

    doc = coll_r.find_one({"user_id": user_id}, {"_id": 0, "user_id": 1, "email": 1, "last_login_time": 1})
    print(f"[IMMEDIATE READ] from secondary (readConcern=local) => {doc} (could be stale)")

    max_wait = 10.0
    start = time.perf_counter()
    loops = 0
    while True:
        loops += 1
        d = coll_r.find_one({"user_id": user_id}, {"_id": 0, "user_id": 1, "email": 1, "last_login_time": 1})
        if d and d.get("email") == new_email:
            elapsed = time.perf_counter() - start
            print(f"[EVENTUAL] converged after {loops} reads and {elapsed:.2f}s. Latest: {d}")
            break
        if time.perf_counter() - start > max_wait:
            print(f"[EVENTUAL] did not converge within {max_wait}s; try again or check replication health.")
            break
        time.sleep(0.25)

if __name__ == "__main__":
    main()