# React Native

[Coding Notes](../README.md)

My React Native notes pair small TypeScript examples with a meal tracker built in Expo. Start with a single `Text` element, then follow a meal from a form to local storage and back to the dashboard.

## Reading guide

| Topic | Where to start |
| --- | --- |
| Native views, React and Expo | [Core notes and code examples](NOTES.md) |
| Styling, headers and reusable UI | [15 component lessons](components/README.md) |
| Screens, storage and notifications | [Meal tracker walkthrough](src/README.md) |
| Expo configuration, builds and assets | [Project file guide](PROJECT_GUIDE.md) |

## Try the app

From this directory, with Node.js and npm installed, run

```sh
npm ci
npm start
```

Open **Add Meal**, enter a name and calories, then save. Check **Home** for the updated totals and **All Meals** for the saved entry. The [reminder switch](components/15_remindertoggler.tsx) is a separate lesson and is commented out on the home screen.

[React Native components and APIs](https://reactnative.dev/docs/components-and-apis) · [Expo SDK 57 reference](https://docs.expo.dev/versions/v57.0.0/)
