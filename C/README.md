# ⚙️ C

[← Coding Notes](../README.md)

<img align="right" width="176" src="../.github/readme/c.gif" alt="">

These 11 chapters follow what happens to a value as you read it, store it, pass it to a function and write it to a file. Each chapter links to the notes and a separate set of numbered exercises.

[First program](CHAPTER%201/1_PROGRAM_STRUCTURE.c) · [First exercise](CHAPTER%201/PRATICE/1.c) · [Pointer example](CHAPTER%206/PRATICE/3.c)

<br clear="right">

## 📖 Chapter guide

| Chapter | Notes | What to look for | Exercises |
| --- | --- | --- | --- |
| 01 | [Program structure and variables](CHAPTER%201/README.md) | Match the type of a variable to the format used by `scanf` and `printf`. | [6 exercises](CHAPTER%201/PRATICE/README.md) |
| 02 | [Instructions and operators](CHAPTER%202/README.md) | Predict how precedence and integer division affect a calculation. | [6 exercises](CHAPTER%202/PRATICE/README.md) |
| 03 | [Conditionals](CHAPTER%203/README.md) | Choose between an `if` chain, a `switch` and a ternary expression. | [5 exercises](CHAPTER%203/PRATICE/README.md) |
| 04 | [Loops](CHAPTER%204/README.md) | Trace the condition, the loop body and the update step. | [13 exercises](CHAPTER%204/PRATICE/README.md) |
| 05 | [Functions and recursion](CHAPTER%205/README.md) | Follow arguments into a function and return values back to the caller. | [11 exercises](CHAPTER%205/PRATICE/README.md) |
| 06 | [Pointers](CHAPTER%206/README.md) | Distinguish a variable’s address from the value at that address. | [6 exercises](CHAPTER%206/PRATICE/README.md) |
| 07 | [Arrays](CHAPTER%207/README.md) | Walk an array by index or by moving a pointer. | [7 exercises](CHAPTER%207/PRATICE/README.md) |
| 08 | [Strings](CHAPTER%208/README.md) | Find the null character that marks the end of a string. | [9 exercises](CHAPTER%208/PRATICE/README.md) |
| 09 | [Structures](CHAPTER%209/README.md) | Group fields into records and access them with `.` or `->`. | [6 exercises](CHAPTER%209/PRATICE/README.md) |
| 10 | [File input and output](CHAPTER%2010/README.md) | Choose a file mode and check for the end of input. | [8 exercises](CHAPTER%2010/PRATICE/README.md) |
| 11 | [Dynamic memory](CHAPTER%2011/README.md) | Allocate a buffer, resize it and release it when you finish. | [6 exercises](CHAPTER%2011/PRATICE/README.md) |

## 🔍 How can two expressions change the same value?

In [Write through a pointer](CHAPTER%206/PRATICE/3.c), `ptr = &x` stores the address of `x`. The expression `*ptr` accesses the integer at that address. Watch both columns as the program runs.

| Statement | `x` | `*ptr` |
| --- | ---: | ---: |
| `*ptr = 0` | 0 | 0 |
| `*ptr += 5` | 5 | 5 |
| `(*ptr)++` | 6 | 6 |

The parentheses matter. `(*ptr)++` increments the integer. In `*ptr++`, the increment applies to the pointer.

Compare this with [swapping two local copies](CHAPTER%206/PRATICE/6.c). The function receives copies of the integers, so the caller still has `10` and `15` after the swap.

## 💻 Run the pointer example

With GCC installed, run these commands in PowerShell from the `C` folder.

```powershell
gcc -std=c11 -Wall -Wextra "CHAPTER 6/PRATICE/3.c" -o "$env:TEMP/pointers.exe"
& "$env:TEMP/pointers.exe"
```

Some lesson files collect several snippets. For example, [Pointers in function calls](CHAPTER%206/3_POINTERS_IN_FUNCTION_CALL.c) contains multiple definitions of `main`. Compile one example at a time. The pointer version of the square function needs the address of the integer, so call it with `_square(&number)`.

## 🧠 Review connections

- [Reverse an array](CHAPTER%207/PRATICE/5.c) to see why the loop only needs half the array length.
- [Count vowels](CHAPTER%208/PRATICE/8.c) to see how the end of a string controls a loop.
- Compare [`malloc`](CHAPTER%2011/2_MALLOC.c), [`calloc`](CHAPTER%2011/3_CALLOC.c) and [`realloc`](CHAPTER%2011/5_REALLOC.c). Track the requested size and when the program calls [`free`](CHAPTER%2011/4_FREE.c).
