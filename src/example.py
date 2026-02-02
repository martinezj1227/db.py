
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))

from db import FileDB
from tinydb import Query


def main():
    db = FileDB()
    db.truncate()

    docs = [
        {"id": 1, "text": "hello world"},
        {"id": 2, "text": "another doc", "meta": {"tags": ["demo"]}},
    ]

    print("Inserting docs...")
    db.insert_multiple(docs)

    print("DB size:", db.size_bytes(), "bytes")
    print("All documents:")
    for d in db.all():
        print(d)

    # simple query
    User = Query()
    res = db.search(User.id == 2)
    print("Query id==2 ->", res)

    db.close()


if __name__ == "__main__":
    main()
