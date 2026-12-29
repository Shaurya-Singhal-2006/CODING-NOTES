# 🐬 MySQL

[← Coding Notes](../README.md)

<img align="right" width="176" src="../.github/readme/mysql.gif" alt="">

These 24 SQL lessons use college records to explain how tables relate to one another. Start with a six-row student table, compare individual marks with city totals and see which rows survive a join.

[SQL basics](01_sql_basics.sql) · [College setup](08_college_setup.sql) · [Clause order](15_clause_order.sql)

<br clear="right">

## 🗂️ Which files go together?

Use a disposable MySQL instance. Some scripts create databases, reuse names or delete data. The examples form several short sequences, so you can pick a topic without running every earlier file.

| Goal | Setup | Follow with |
| --- | --- | --- |
| Query student marks | [08 College setup](08_college_setup.sql) creates `college.student` and inserts six rows. | Read lessons 09–15 before [16 Update and delete](16_update_and_delete.sql) changes the sample. |
| Follow a foreign key | [17 Foreign keys](17_foreign_keys.sql) creates `dept` and `teacher`. | [18 Cascades](18_cascade.sql) recreates `teacher` and updates a department ID. |
| Change a table | [19 Alter table](19_alter_table.sql) creates `sample`. | [20 Truncate and drop](20_truncate_and_drop.sql) clears the rows, then removes the table. |
| Combine two results | [21 Joins](21_joins.sql) creates `stu` and `course`. | [22 UNION and UNION ALL](22_union_and_union_all.sql) compares their student IDs. |
| Save a query | [23 Subqueries](23_subqueries.sql) creates a separate table named `stud`. | [24 Views](24_views.sql) creates, queries and drops a view over `stud`. |

In lesson 23, run the first `SELECT AVG(marks) FROM stud` separately or add its missing statement terminator before executing the next query.

## 📖 Foundations and queries

| Topic | What to look for | Lessons |
| --- | --- | --- |
| SQL vocabulary | Decide whether a command changes data, changes a schema or reads rows. | [01 Basics](01_sql_basics.sql) · [02 Data types](02_data_types.sql) · [03 Commands](03_sql_commands.sql) |
| Schema design | Choose column types, identify each row with a key and constrain the values a column accepts. | [04 Databases](04_databases.sql) · [05 Tables](05_tables.sql) · [06 Keys](06_keys.sql) · [07 Constraints](07_constraints.sql) |
| Row selection | Pick columns, remove repeated values from the result and combine conditions. | [09 SELECT and DISTINCT](09_select_and_distinct.sql) · [10 WHERE](10_where.sql) · [11 Operators](11_operators.sql) |
| Sorting and grouping | Order the result, count records and apply conditions to a whole group. | [12 LIMIT and ORDER BY](12_limit_and_order_by.sql) · [13 Aggregates](13_aggregate_functions.sql) · [14 GROUP BY and HAVING](14_group_by_and_having.sql) · [15 Clause order](15_clause_order.sql) |

## 🔍 How many students live in cities where someone scored above 90?

Run this query against the original rows from [lesson 08](08_college_setup.sql). The question asks about **everyone in each qualifying city**.

```sql
SELECT city, COUNT(*) AS students, MAX(marks) AS top_mark
FROM college.student
GROUP BY city
HAVING MAX(marks) > 90
ORDER BY city;
```

| City | Students | Top mark |
| --- | ---: | ---: |
| Delhi | 3 | 96 |
| Mumbai | 2 | 93 |

Pune drops out because its highest mark is 78. Delhi keeps all three students because one scored 96.

Move the condition to `WHERE marks > 90` before `GROUP BY` and remove the `HAVING` clause. The count falls to **one student in each city** because the filter now removes individual rows before grouping.

Compare this with [grouping by course in pandas](../PANDAS/13_groupby.py) and [grouping by stream in MongoDB](../PYMONGO/17_Aggregation_Data.py).
