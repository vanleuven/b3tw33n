# b3tw33n
integrations

## Fitly 💪

`pushup-quest/` holds Fitly, a gamified tracker for a daily routine: 20 pushups, 50 crunches and 20 deep squats every day, plus a neck routine (2 sets of 10 neck curls, reverse neck curls, chin tucks and tongue presses) every other day. Tai chi water scoops are an optional bonus. It's a small installable web app (PWA) with no build step.
Everything is stored in your browser's local storage.

- **One tap per task**: tap the button on each daily card when that exercise is done, and tick off each neck set. Tap a finished card to log an extra set.
- **Streaks**: a day counts when everything on that day's list is done. "Move neck day" shifts the every-other-day schedule.
- **Streak goal**: set how many days in a row you're aiming for (7, 14, 30, 60, 100, 365 or any number) in Settings. The Today screen and the Badges page show your progress toward it.
- **Streaks & freezes**: every 7-day streak earns a 🧊 freeze (max 3), which saves your streak automatically if you miss a day. Missed days show as blue squares on the 5-week calendar, with a 🧊 where a freeze saved the streak.
- **Day-complete celebration**: finishing everything opens a full-screen rainbow aurora with a soft ambient chord and a breathing prompt. Tap it and the sound rushes up an octave in under two seconds, then explodes: a sub-bass boom, a roaring blast, a bright chord stab and firework crackle, before settling. Vibration works on phones that support it, and you can replay it from the Today screen.
- **Optional tai chi water scoops**: one tap logs them. Skipping them never breaks a streak.
- **Light speed badges**: all or nothing. Streak milestones from 3 to 365 days (plus one for a freeze saving your streak), each drawn as a planet, moon, comet, galaxy or star that lights up when you reach it. Plus a 5-week calendar and stats.
- **Health dashboard** (❤️ Health tab): steps, active calories, exercise minutes, sleep and resting heart rate from Apple Health, with today's tiles against goals, 7- and 30-day charts, finished-days vs other-days averages and a table view. A web page can't read Apple Health directly, so an iPhone Shortcut reads it and copies a few `key: value` lines that you paste in; the setup steps are on the Health screen. Health goals are in Settings. A ready-made Shortcut is in `pushup-quest/shortcut/` (`Fitly Health.shortcut`, built by `build_shortcut.py`); sign it on a Mac with `shortcuts sign --mode anyone --input "Fitly Health.shortcut" --output "Fitly Health signed.shortcut"` before importing.
- **Look**: the Fitly logo in extra-bold Unbounded, purple and black, set in Plus Jakarta Sans.
- Evening reminder notifications (while the app is open), sound and vibration, JSON export and import.

Run it locally:

```sh
cd pushup-quest && python3 -m http.server 8000   # then open http://localhost:8000
```

To use it on your phone, host the folder anywhere static (for example GitHub Pages) and choose "Add to Home Screen".
