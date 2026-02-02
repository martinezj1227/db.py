import argparse
import json
from pathlib import Path
from src.db import FileDB, DBSizeExceeded


def init_db(args):
    db = FileDB(args.db, max_size_bytes=args.max_size)
    db.close()
    print(f"Initialized database at {args.db}")


def insert_doc(args):
    db = FileDB(args.db, max_size_bytes=args.max_size)
    try:
        doc = json.loads(args.json)
    except json.JSONDecodeError:
        print("Invalid JSON")
        return
    try:
        doc_id = db.insert(doc)
    except DBSizeExceeded as e:
        print("Insert failed:", e)
        return
    finally:
        db.close()
    print("Inserted id:", doc_id)


def find_docs(args):
    db = FileDB(args.db, max_size_bytes=args.max_size)
    filt = None
    if args.key and args.value:
        filt = {args.key: args.value}
    results = db.find(filter_by=filt)
    db.close()
    for r in results:
        print(json.dumps(r, ensure_ascii=False))


def stats(args):
    db = FileDB(args.db, max_size_bytes=args.max_size)
    size = Path(args.db).stat().st_size if Path(args.db).exists() else 0
    print("File:", args.db)
    print("Size:", size, "bytes")
    print("Documents:", db.count())
    db.close()


def main():
    p = argparse.ArgumentParser(description="Simple file-based unstructured DB demo")
    p.add_argument("--db", default="data/db.sqlite", help="Path to DB file")
    p.add_argument("--max-size", type=int, default=1_000_000_000, help="Max DB file size in bytes")
    sp = p.add_subparsers()

    p_init = sp.add_parser("init")
    p_init.set_defaults(func=init_db)

    p_insert = sp.add_parser("insert")
    p_insert.add_argument("--json", required=True, help="JSON document to insert")
    p_insert.set_defaults(func=insert_doc)

    p_find = sp.add_parser("find")
    p_find.add_argument("--key", help="Field name to filter by")
    p_find.add_argument("--value", help="Field value to filter by")
    p_find.set_defaults(func=find_docs)

    p_stats = sp.add_parser("stats")
    p_stats.set_defaults(func=stats)

    args = p.parse_args()
    if not hasattr(args, "func"):
        p.print_help()
        return
    args.func(args)


if __name__ == "__main__":
    main()
