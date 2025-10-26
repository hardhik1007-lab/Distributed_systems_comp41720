# utils.py
import time
from pymongo import MongoClient, ReadPreference
from pymongo.read_concern import ReadConcern
from pymongo.write_concern import WriteConcern

MONGODB_URI_PRIMARY = "mongodb://mongo1:27017,mongo2:27017,mongo3:27017/?replicaSet=rs0"
MONGODB_URI_SECONDARY = "mongodb://mongo1:27017,mongo2:27017,mongo3:27017/?replicaSet=rs0&readPreference=secondary"


def get_client(uri=MONGODB_URI_PRIMARY):
    return MongoClient(uri, serverSelectionTimeoutMS=5000)

def collection_with_concerns(client, db_name, coll_name, w=None, read_concern_level=None, prefer_secondary=False):
    db = client[db_name]
    coll = db.get_collection(coll_name)

    if w is not None:
        coll = coll.with_options(write_concern=WriteConcern(w=w))
    if read_concern_level is not None:
        coll = coll.with_options(read_concern=ReadConcern(read_concern_level))
    if prefer_secondary:
        coll = coll.with_options(read_preference=ReadPreference.SECONDARY_PREFERRED)
    return coll

def timeit(fn, *args, **kwargs):
    start = time.perf_counter()
    result = fn(*args, **kwargs)
    end = time.perf_counter()
    return result, (end - start) * 1000.0  # ms