# Meal tracker

[Coding Notes](../../README.md) › [React Native](../README.md)

## Follow a saved meal

1. [Navigation](app/README.md) opens the [Add Meal form](app/%28tabs%29/add_meals.tsx). The form holds the inputs in React state and converts the numeric fields before saving.
2. [Local storage](storage/README.md) adds an ID and timestamp, then saves the newest meal at the front of the list.
3. [Home](app/%28tabs%29/index.tsx) reads the list when the tab gets focus. The [macro grid](../components/10_MacroGrid.tsx) adds up the nutrients across all saved meals.
4. [All Meals](app/%28tabs%29/meals.tsx) renders the full list. Long-pressing a [meal row](../components/11_MealItem.tsx) opens a delete confirmation.

## Optional reminders

The [notification helpers](utils/README.md) handle permissions and scheduling. The switch is currently commented out in the Home screen.
