from tinydb import TinyDB, Query
import json
import os

# 1 GB limit (bytes)
MAX_BYTES = 1_000_000_000


class FileDB:
    def __init__(self, path="data/db.json"):
        self.path = path
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        self.db = TinyDB(self.path)

    def size_bytes(self) -> int:
        try:
            return os.path.getsize(self.path)
        except OSError:
            return 0

    def _estimate_size(self, doc) -> int:
        return len(json.dumps(doc, ensure_ascii=False).encode("utf-8"))

    def can_insert(self, doc) -> bool:
        return (self.size_bytes() + self._estimate_size(doc)) <= MAX_BYTES

    def insert(self, doc):
        """Insert a document if it doesn't push the DB over the 1GB cap.

        Raises ValueError if the limit would be exceeded.
        """
        if not self.can_insert(doc):
            raise ValueError("Inserting this document would exceed the 1 GB database limit")
        return self.db.insert(doc)

    def insert_multiple(self, docs):
        inserted = []
        for d in docs:
            inserted.append(self.insert(d))
        return inserted

    def all(self):
        return self.db.all()

    def search(self, cond):
        return self.db.search(cond)

    def truncate(self):
        self.db.truncate()

    def close(self):
        self.db.close()


if __name__ == "__main__":
    # quick manual test
    fdb = FileDB()
    fdb.truncate()
    print("DB size bytes:", fdb.size_bytes())
    doc = {"name": "alice", "email": "alice@example.com"}
    print("Inserting doc...", fdb.insert(doc))
    print("All docs:", fdb.all())
    fdb.close()
