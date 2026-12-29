# 🍃 PyMongo

[← Coding Notes](../README.md)

<img align="right" width="176" src="../.github/readme/pymongo.gif" alt="">

These 17 lessons use Python to work with MongoDB. Follow a document from insertion through updates and queries, then see how indexes enforce uniqueness and aggregation turns individual records into a summary.

[Connection example](01_Connection.py) · [Shared database setup](db.py) · [Aggregation](17_Aggregation_Data.py)

<br clear="right">

## 🔌 Connect to a test database

1. From `PYMONGO`, install the dependencies with `python -m pip install pymongo python-dotenv`.
2. Create a local `.env` file here. The [connection helper](db.py) reads a lowercase variable named `uri`. For a local MongoDB server on its default port, use `uri=mongodb://localhost:27017/`.
3. Check that the connection points to a disposable instance. These examples use the database `hackathon` and can insert, replace or delete real documents. Keep credentials out of version control.

To check connectivity without changing any records, run this in a Python session from this folder.

```python
from db import Client

print(Client.admin.command("ping"))
```

A successful response includes `"ok": 1.0`. A successful ping confirms the connection even if the collections are empty.

## 📖 Lessons by collection

| Collection | What to follow | Examples |
| --- | --- | --- |
| `users` | Create a document, retrieve it and change or delete a matching record. | [02 Insert and find](02_insert_find.py) · [03 Update](03_update.py) · [04 Delete](04_delete.py) |
| `users` | Use a filter to choose documents and a projection to choose fields. Sort the results or count matches. | [05 Comparisons](05_Compare.py) · [06 Projection](06_projection.py) · [07 Sorting](07_Sorting.py) · [08 Object IDs](08_ObjectID.py) · [09 Counts and distinct values](09_functions.py) |
| `moreInfo` | Query an embedded address with `address.city` and update a skills array. | [Sample inserts](insert.py) · [10 Nested documents](10_nested_documents.py) · [11 Arrays of objects](11_array_of_objects.py) |
| `users` and `moreInfo` | Compare updating individual fields with replacing a document. A replacement can remove fields you leave out. | [12 Replace](12_Replace.py) · [13 Update operators](13_UpdateOperators.py) |
| `email` | Enforce unique email addresses, catch duplicate inserts and limit the number of results. | [14 Unique indexes](14_index_uniqueField.py) · [15 Duplicate keys](15_deplicateKeyError.py) · [16 Pagination](16_Pagination.py) |
| `students` | Count students by stream, filter by age and calculate averages and ranges. | [17 Aggregation](17_Aggregation_Data.py) |

**Before running lesson 08**, check that a user named `rohit` exists. The first lookup reads `user["_id"]` directly. If the query finds nobody, `find_one` returns `None`. Use an ID from your own test collection for the later lookup.

## 🔍 Count students aged 20 or older by stream

[Lesson 17](17_Aggregation_Data.py) includes 20 sample documents. The data block and insertion call are commented out. The expected counts below assume exactly one copy of that sample in `students`.

```python
from db import students

pipeline = [
    {"$match": {"age": {"$gte": 20}}},
    {"$group": {"_id": "$stream", "count": {"$sum": 1}}},
    {"$sort": {"_id": 1}},
]
for group in students.aggregate(pipeline):
    print(group)
```

`$match` keeps 14 students. `$group` counts each matching document once, and `$sort` puts the stream names in alphabetical order.

| Stream | CE | CSE | ECE | IT | ME |
| --- | ---: | ---: | ---: | ---: | ---: |
| All students | 3 | 6 | 4 | 4 | 3 |
| Age 20 or older | 2 | 5 | 3 | 1 | 3 |

Compare the order of those steps with [WHERE and GROUP BY in SQL](../MY%20SQL/15_clause_order.sql).
