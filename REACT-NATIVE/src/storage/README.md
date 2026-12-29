# Saving meals on the device

[Coding Notes](../../../README.md) › [React Native](../../README.md) › [Meal tracker](../README.md)

[Open the meal model and storage functions](meal.ts)

The app stores one JSON array under the `meals` key in AsyncStorage. Each `Meal` has an ID, a timestamp, a name, calories, protein, carbs and fat.

| Function | Effect |
| --- | --- |
| `getMeals` | Reads the array or returns an empty list if the key is missing. |
| `addMeal` | Assigns an ID and timestamp and saves the newest item first. |
| `deleteMeal` | Filters out one ID and writes the remaining items back. |
| `clearAllMeals` | Removes the entire key. |

Trace a write from [Add Meal](../app/%28tabs%29/add_meals.tsx) and a read from [Home](../app/%28tabs%29/index.tsx).
