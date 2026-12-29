# ☕ Java

[← Coding Notes](../README.md)

<img align="right" width="176" src="../.github/readme/java.gif" alt="">

The first set of notes follows a Java program from `main` through input, decisions, loops and methods. The second set shows how classes hold state, how constructors initialize objects and how methods can share a name.

[Java basics](BASIC%20OF%20JAVA/README.md) · [Object-oriented programming](OOPS/README.md) · [Console practice](JAVA%20PRACTICE/README.md)

<br clear="right">

## 📖 Reading order

| Topic | What to follow | Examples |
| --- | --- | --- |
| Program structure | Identify the class name, the entry point and the variables local to a method. | [Class header](BASIC%20OF%20JAVA/A_basic_Header.java) · [Variables](BASIC%20OF%20JAVA/B_variables.java) |
| Values and collections | Compare primitive values with objects. See how an index selects an array element. | [Data types](BASIC%20OF%20JAVA/C_dataTypes.java) · [Strings](BASIC%20OF%20JAVA/D_strings.java) · [Arrays](BASIC%20OF%20JAVA/E_arrays.java) |
| Input and control flow | Read a number, select a branch and decide when a loop should stop. | [Scanner](BASIC%20OF%20JAVA/I_input.java) · [Conditions](BASIC%20OF%20JAVA/J_conditional_statements.java) · [Loops](BASIC%20OF%20JAVA/L_loops.java) |
| Methods and exceptions | Trace arguments into a method and see where an exception gets handled. | [Methods](BASIC%20OF%20JAVA/O_function_method.java) · [Try and catch](BASIC%20OF%20JAVA/N_try_catch.java) |
| Classes and objects | Compare the fields on two instances and how a constructor sets them. | [Classes](OOPS/A_class.java) · [Constructors](OOPS/B_constructor.java) |
| Reusing behavior | Compare inheriting a method, overriding it and implementing an interface. | [Polymorphism](OOPS/C_polymorphism.java) · [Inheritance](OOPS/D_inheritance.java) · [Interfaces](OOPS/H_interface.java) |
| Access and encapsulation | Read the account definitions alongside the code that accesses their fields and methods. | [Accounts](OOPS/E_bank_package.java) · [Access modifiers](OOPS/E_package_access_modifier.java) · [Encapsulation](OOPS/F_encapsulation.java) |

## 🔍 How does Java pick a method?

In [the overloading example](OOPS/C_polymorphism.java), the `Stu` class defines three versions of `printinfo`. The compiler uses the number and types of the arguments to choose a signature.

| Call | Selected signature | Output |
| --- | --- | --- |
| `s1.printinfo(s1.age)` | `printinfo(int)` | `19` |
| `s1.printinfo(s1.name)` | `printinfo(String)` | `shaurya singhal` |
| `s1.printinfo(s1.name, s1.age)` | `printinfo(String, int)` | `shaurya singhal 19` |

**Overriding** happens when a subclass provides its own implementation of an inherited instance method with the same signature. In [the shapes example](OOPS/D_inheritance.java), compare `Triangle.area(int, int)` with `EquilateralTriangle.area(int, int)`.

## 💻 Run an example

With a JDK installed, run these commands from the `JAVA` folder. The first file declares `package OOPS`, so the launch command includes the package name.

```sh
javac OOPS/C_polymorphism.java
java OOPS.C_polymorphism
```

For a single-file example, the [console program](JAVA%20PRACTICE/shaurya.java) reads an integer and prints it back. The [number guessing game](BASIC%20OF%20JAVA/P_small_game.java) adds a loop and high or low hints. Its target ranges from 0 through 99, and a negative guess exits the loop.
