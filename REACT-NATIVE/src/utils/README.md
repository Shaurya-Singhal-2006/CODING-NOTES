# Meal reminders

[Coding Notes](../../../README.md) › [React Native](../../README.md) › [Meal tracker](../README.md)

[Open the notification helpers](notification.tsx) · [Open the reminder switch](../../components/15_remindertoggler.tsx)

When enabled, the switch requests permission, schedules lunch at 12 noon and dinner at 6 pm, and stores the setting under `remindersEnabled`. The switch is commented out in [Home](../app/%28tabs%29/index.tsx).

Both rescheduling and disabling reminders cancel **all** scheduled notifications for the app. Keep that in mind if you add another notification feature.
