# 🐍 Python

[← Coding Notes](../README.md)

<img align="right" width="176" src="../.github/readme/python.gif" alt="">

The nine lectures move from expressions and control flow to file handling and object-oriented programming. For a specific method, the [quick reference](PYTHON/README.md) groups examples by data type.

[First lesson](LECTURE%201/1_basics.py) · [First exercise](LECTURE%201/PRACTICE/1.py) · [Recursive sum](LECTURE%206/PRACTICE/6.py)

<br clear="right">

## 📖 Lecture guide

| Lecture | Notes | What to look for | Exercises |
| --- | --- | --- | --- |
| 01 | [Values and expressions](LECTURE%201/README.md) | Convert keyboard input to numbers and predict the type of an expression. | [4 exercises](LECTURE%201/PRACTICE/README.md) |
| 02 | [Strings and decisions](LECTURE%202/README.md) | Slice a string and select a branch with `if`, `elif` and `else`. | [5 exercises](LECTURE%202/PRACTICE/README.md) |
| 03 | [Lists and tuples](LECTURE%203/README.md) | Compare a list you can edit with a tuple whose elements stay fixed. | [4 exercises](LECTURE%203/PRACTICE/README.md) |
| 04 | [Dictionaries and sets](LECTURE%204/README.md) | Look up values by key and use a set to count distinct items. | [4 exercises](LECTURE%204/PRACTICE/README.md) |
| 05 | [Loops and ranges](LECTURE%205/README.md) | Trace the first and last values of a `range` and follow `break` and `continue`. | [12 exercises](LECTURE%205/PRACTICE/README.md) |
| 06 | [Functions and recursion](LECTURE%206/README.md) | Identify a recursive function’s base case and follow each return value. | [7 exercises](LECTURE%206/PRACTICE/README.md) |
| 07 | [File input and output](LECTURE%207/README.md) | Choose between reading, writing and appending, then close files with `with`. | [5 exercises](LECTURE%207/PRACTICE/README.md) |
| 08 | [Classes and objects](LECTURE%208/README.md) | Separate class attributes from the state of each instance. | [2 exercises](LECTURE%208/PRACTICE/README.md) |
| 09 | [Inheritance and polymorphism](LECTURE%209/README.md) | Trace a call to `super()` and see how special methods implement operators. | [3 exercises](LECTURE%209/PRACTICE/README.md) |

## 🧰 Choosing a collection

| Reference | When it fits | Example |
| --- | --- | --- |
| [Lists](PYTHON/1%20LIST/README.md) | Order matters and you want to edit the sequence. | [Sort a list of grades](LECTURE%203/PRACTICE/4.py) |
| [Tuples](PYTHON/2%20TUPLES/README.md) | You want an ordered sequence with fixed positions. | [Count A grades](LECTURE%203/PRACTICE/3.py) |
| [Dictionaries](PYTHON/3%20DICTIONARY/README.md) | A meaningful key identifies each value. | [Store marks by subject](LECTURE%204/PRACTICE/3.py) |
| [Sets](PYTHON/4%20SET/README.md) | You care about membership or distinct values. | [Count distinct subjects](LECTURE%204/PRACTICE/2.py) |

For text operations, open [Strings](PYTHON/5%20STRINGS/README.md). For functions such as `len`, `zip` and `enumerate`, open [Built-ins](PYTHON/6%20BUILD%20IN%20FUNCTIONS/README.md).

## 🔍 Why copy a list before reversing it?

The [palindrome example](LECTURE%203/PRACTICE/2.py) makes a copy before it calls `reverse()`. Try the same steps with a list that reads differently backwards.

```python
original = [1, 2, 3]
backwards = original.copy()
backwards.reverse()
print(original, backwards)
print(original == backwards)
```

The first line prints `[1, 2, 3] [3, 2, 1]` and the comparison returns `False`. If you replace `original.copy()` with `original`, both names refer to the same list. Reversing one also changes the other, so the comparison always returns `True`.

## 💻 Run the examples

Use Python 3 from the **repository root**. The file examples include `PYTHON/` in their paths.

```sh
python "PYTHON/LECTURE 6/PRACTICE/6.py"
python "PYTHON/LECTURE 7/PRACTICE/5.py"
```

- Enter `4` for the recursive sum. Each call subtracts one until it reaches zero. The pending additions then return `10`.
- The [file exercise](LECTURE%207/PRACTICE/5.py) splits [number.txt](LECTURE%207/PRACTICE/number.txt) at commas and counts **6** even numbers. Repeated values count each time.

Keep copies of text files you want to preserve before trying the writing and deletion examples.
