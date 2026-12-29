# Meal tracker screens

[Coding Notes](../../../../README.md) › [React Native](../../../README.md) › [Meal tracker](../../README.md) › [Navigation](../README.md)

The [tab layout](_layout.tsx) registers three screens. Compare the two list views to see how each refreshes its state when it gets focus.

| Screen | What to follow in the code |
| --- | --- |
| [Home](index.tsx) | Load meals, calculate totals and display recent entries. |
| [Add Meal](add_meals.tsx) | Validate form fields, save a meal and return home. |
| [All Meals](meals.tsx) | List saved entries, remove one or clear the list. |

The **Clear All** action removes the saved list immediately.
