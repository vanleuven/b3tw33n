# b3tw33n
integrations

## Fitly 💪

`pushup-quest/` holds Fitly, a gamified tracker for a daily routine: 20 pushups, 50 crunches and 20 deep squats every day, plus a neck routine (2 sets of 10 neck curls, reverse neck curls, chin tucks and tongue presses) every other day. Tai chi water scoops are an optional bonus. It's a small installable web app (PWA) with no build step.
Everything is stored in your browser's local storage.

- **One tap per task**: tap the button on each daily card when that exercise is done, and tick off each neck set. Bonus sets earn extra XP.
- **Streaks**: a day counts when everything on that day's list is done. "Move neck day" shifts the every-other-day schedule.
- **XP & levels**: 1 XP per pushup, 1 per 2 crunches, 1 per deep squat, 5 per neck set, +25 XP for finishing the day, plus a streak bonus of +5 XP per day (up to +50). You rank up from Rookie to Pushup Deity.
- **Streaks & freezes**: every 7-day streak earns a 🧊 freeze (max 3), which saves your streak automatically if you miss a day. Missed days show as blue squares on the 5-week calendar, with a 🧊 where a freeze saved the streak.
- **Daily side quests**: a rotating bonus challenge each day, like "do your set before 8 AM" or "do a bonus second set".
- **Day-complete celebration**: finishing everything opens a full-screen rainbow aurora with a soft ambient chord and a breathing prompt. Tap it and the sound glides up an octave and swells to a bright peak before settling. Vibration works on phones that support it, and you can replay it from the Today screen.
- **Optional tai chi water scoops**: one tap logs them for +15 XP. Skipping them never breaks a streak.
- **29 badges as a galaxy map**: each badge is a planet, moon, comet, galaxy or black hole, grouped into systems by exercise and lit up when you earn it. Plus a 5-week calendar and stats.
- **Look**: the Fitly logo in extra-bold Unbounded, purple and black, set in Plus Jakarta Sans.
- Evening reminder notifications (while the app is open), sound and vibration, JSON export and import.

Run it locally:

```sh
cd pushup-quest && python3 -m http.server 8000   # then open http://localhost:8000
```

To use it on your phone, host the folder anywhere static (for example GitHub Pages) and choose "Add to Home Screen".
