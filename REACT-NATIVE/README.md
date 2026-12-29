# 📱 React Native

[← Coding Notes](../README.md)

<img align="right" width="176" src="../.github/readme/react-native.gif" alt="">

These notes connect 15 TypeScript component lessons to a meal tracker built with Expo. Start with a single line of text, then see how screens share styles, pass data through props and read saved meals when a tab gets focus.

[Core notes](NOTES.md) · [All 15 components](components/README.md) · [Meal tracker walkthrough](src/README.md) · [Project file guide](PROJECT_GUIDE.md)

<br clear="right">

## 📖 Component guide

| Lessons | What to look for | Open the code |
| --- | --- | --- |
| 01–02 · Native elements | A `View` groups elements, `Text` displays words and platform APIs supply device details. | [Basic text](components/1_basic_text.tsx) · [Device information](components/2_device_info.tsx) |
| 03–04 · Styling | Compare a style object on a single element with named styles shared across a screen. | [Inline styles](components/3_inline_style.tsx) · [StyleSheet](components/4_stylesheet.tsx) |
| 05–06 · Navigation | Change the stack title or hide the default header. | [Set a title](components/5_header_text.tsx) · [Hide the header](components/6_remove_header.tsx) |
| 07–08 · Shared design | Follow the color palette and spacing from a shared file into the date header. | [Global styles](components/7_global_styling.tsx) · [Home header](components/8_home_header.tsx) |
| 09–10 · Props and totals | The grid sums nutrients across meals and passes each value, label, color and goal to a card. | [Macro card](components/9_MacroCard.tsx) · [Macro grid](components/10_MacroGrid.tsx) |
| 11–12 · Lists and callbacks | Render the five newest entries and refresh the list after a confirmed deletion. | [Meal row](components/11_MealItem.tsx) · [Recent meals](components/12_RecentMeals.tsx) |
| 13–15 · Device features | Compare the system share sheet, clipboard and local notifications. | [Share](components/13_sharebutton.tsx) · [Copy](components/14_copybutton.tsx) · [Reminder switch](components/15_remindertoggler.tsx) |

## 🧭 Follow a meal through the app

The [root layout](src/app/_layout.tsx) opens the [tab navigator](src/app/%28tabs%29/_layout.tsx). Each screen has a different role in the same data flow.

1. **[Add Meal](src/app/%28tabs%29/add_meals.tsx)** holds the input fields in React state. It checks for a name and calories, converts the numeric fields and calls `addMeal`.
2. **[Storage](src/storage/meal.ts)** assigns an ID and timestamp, puts the new record first and saves the array as JSON under the `meals` key in AsyncStorage.
3. **[Home](src/app/%28tabs%29/index.tsx)** reloads the list with `useFocusEffect`. The dashboard totals use **all saved meals**, even though the recent list shows only five.
4. **[All Meals](src/app/%28tabs%29/meals.tsx)** displays every saved entry. A long press opens a confirmation for one meal. **Clear All** removes the entire list immediately.

## 💻 Run and check the tracker

With Node.js and npm installed, run these commands from `REACT-NATIVE`.

```sh
npm ci
npm start
```

Open the app on a connected device or emulator. With an empty meal list, enter the following values to check how the grid adds up its inputs.

| Entry | Calories | Protein | Carbs | Fat |
| --- | ---: | ---: | ---: | ---: |
| Meal A | 300 | 15 g | 42 g | 8 g |
| Meal B | 200 | 10 g | 22 g | 8 g |
| **Expected total** | **500** | **25 g** | **64 g** | **16 g** |

Return to Home and check that Meal B appears first. Reopen the app to check persistence. If your list already has entries, add these values to the totals you saw before saving.

## 🔔 Reminders and configuration

The reminder switch is commented out on Home. The [notification helpers](src/utils/notification.tsx) request permission and schedule reminders for noon and 6 pm. Disabling or rescheduling reminders cancels all scheduled notifications for the app.

The [project guide](PROJECT_GUIDE.md) explains [Expo settings](app.json), [npm scripts and dependencies](package.json) and [build profiles](eas.json).

[React Native components and APIs](https://reactnative.dev/docs/components-and-apis) · [Expo SDK 57 reference](https://docs.expo.dev/versions/v57.0.0/)
