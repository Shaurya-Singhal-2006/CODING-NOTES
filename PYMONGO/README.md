# PyMongo

[Coding Notes](../README.md)

These Python examples work with MongoDB documents. Follow a record from insertion through a filtered query, then explore indexes and aggregation.

## Before running the examples

1. Install `pymongo` and `python-dotenv`.
2. Set `uri` in a local `.env` file in this folder. Use a test instance because the examples can replace and delete documents.
3. Read [the shared connection](db.py) to see how the `hackathon` database and its collections are selected. [Sample inserts](insert.py) add documents to `moreInfo`.

## Connect and edit documents

- [01 · Connect to MongoDB](01_Connection.py)
- [02 · Insert and find documents](02_insert_find.py)
- [03 · Update fields](03_update.py)
- [04 · Delete documents](04_delete.py)

## Query a collection

- [05 · Comparison filters](05_Compare.py)
- [06 · Project selected fields](06_projection.py)
- [07 · Sort results](07_Sorting.py)
- [08 · Object IDs](08_ObjectID.py)
- [09 · Counts and distinct values](09_functions.py)

## Document structure and updates

- [10 · Nested documents](10_nested_documents.py)
- [11 · Arrays of objects](11_array_of_objects.py)
- [12 · Replace a document](12_Replace.py)
- [13 · Update operators](13_UpdateOperators.py)

## Indexes and reporting

- [14 · Unique indexes](14_index_uniqueField.py)
- [15 · Handle duplicate keys](15_deplicateKeyError.py)
- [16 · Pagination](16_Pagination.py)
- [17 · Aggregate student data](17_Aggregation_Data.py)
