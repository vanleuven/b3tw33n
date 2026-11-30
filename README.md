# b3tw33n
integrations

## Pushup Quest 💪

`pushup-quest/` is a gamified tracker for doing 20 pushups a day. It's a small installable web app (PWA) with no build step.
Everything is stored in your browser's local storage.

- **One tap per set**: tap "I did my 20" after your set, and do bonus sets of 20 for extra XP.
- **XP & levels**: 1 XP per pushup, +25 XP for hitting the daily goal, plus a streak bonus of +5 XP per day (up to +50). You rank up from Rookie to Pushup Deity.
- **Streaks & freezes**: every 7-day streak earns a 🧊 freeze (max 3), which saves your streak automatically if you miss a day.
- **Daily side quests**: a rotating bonus challenge each day, like "do your set before 8 AM" or "do a bonus second set".
- **18 badges**, a 5-week heatmap, stats, and confetti when you hit your goal.
- Evening reminder notifications (while the app is open), sound and vibration, JSON export and import.

Run it locally:

```sh
cd pushup-quest && python3 -m http.server 8000   # then open http://localhost:8000
```

To use it on your phone, host the folder anywhere static (for example GitHub Pages) and choose "Add to Home Screen".
