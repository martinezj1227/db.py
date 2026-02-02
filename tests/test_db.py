import pytest
from src.db import FileDB
import src.db as dbmodule


def test_insert_and_read(tmp_path):
    db_path = tmp_path / "data" / "db.json"
    d = FileDB(str(db_path))
    d.truncate()

    d.insert({"name": "bob"})
    all_docs = d.all()
    assert any(doc.get("name") == "bob" for doc in all_docs)
    d.close()


def test_size_limit_enforced(tmp_path):
    original = dbmodule.MAX_BYTES
    try:
        dbmodule.MAX_BYTES = 50
        db_path = tmp_path / "data" / "db.json"
        d = dbmodule.FileDB(str(db_path))
        with pytest.raises(ValueError):
            d.insert({"big": "x" * 100})
        d.close()
    finally:
        dbmodule.MAX_BYTES = original


def test_insert_multiple_and_count(tmp_path):
    db_path = tmp_path / "data" / "db.json"
    d = FileDB(str(db_path))
    d.truncate()
    ids = d.insert_multiple([{"n": i} for i in range(5)])
    assert len(ids) == 5
    assert len(d.all()) == 5
    d.close()
