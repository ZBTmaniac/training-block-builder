# Training Block Builder

**Open it:** https://zbtmaniac.github.io/training-block-builder/

## Why this exists

Starting to train shouldn't take a coach, a subscription, or a weekend of research. Training Block Builder turns a few answers into a running plan you can start today, explains the reasons behind it in plain words, and gets out of your way. The goal is simple: help people get moving, with less decision fatigue and more enjoyment of getting fitter.

It's built on a few principles:

- **Free.** No subscription and no paywall.
- **Private.** No account. Your answers and plans stay on your device.
- **Your plan, your call.** It flags common training mistakes and suggests fixes, but it never refuses to build the plan you ask for.
- **Fewer decisions.** Sensible defaults, and a short "why" wherever you have to choose.
- **Open about how it works.** Plans come from published coaching methods, and every rule is written down in [RULES.md](RULES.md).

## Put it on your phone

**iPhone (Safari):** open the link in Safari, tap **Share**, then **Add to Home Screen** with "Open as Web App" turned on.

- Tapping the link inside another app (Messages, Slack, email) opens a mini browser that can't add it properly. Long-press the link, copy it, and paste it into Safari.
- Other iPhone browsers (Firefox, Chrome) can add it too, but some show a letter instead of the icon. Safari gives you the real icon.

**Android (Chrome):** open the link, tap the **⋮** menu, then **Add to Home screen** or **Install app**.

Once it's opened once, it works without a connection.

## What it does

**Builds your plan**

- Answer seven quick questions and get a week-by-week plan for a 5K, 10K, half, or marathon, with real workouts and training paces or heart-rate targets.
- Masters version: athletes 50 and up can choose a plan built on Joe Friel's *Fast After 50*: two hard days a week with more recovery between them, a lighter week every third week, and intensity kept.
- Duathlons too: pick Multisport for a sprint or standard duathlon at beginner, intermediate, or advanced level, patterned on free, published plans, with bricks, race rehearsals, and a race-week guide.
- Triathlons too: pick Multisport, then Triathlon, for a sprint or Olympic race. Swims are written for your pool (25 yards, 25 meters, or 50 meters) and start from how far you can swim today. Choose "I have a swim coach" and swim days become sessions with your coach. Know your CSS? Enter it, or a 400 and a 200 time, for swim paces; plans of 10 weeks or more test it partway through. Open-water racers who haven't swum in open water get buddy swims near the end, and the app is upfront about swim safety and lessons.
- Multisport starting points are advice, not gates: below them, the app recommends a shorter race or a single-sport plan, then builds the plan you picked.
- Rides too: pick Cycling to raise your FTP or train for a century, gravel event, time trial, or crit. Indoor-first, with every target in watts, heart rate, effort, and cadence so it works on a smart trainer, a spin bike, or with nothing at all.
- Rows too: pick Indoor rowing for a 1,000 m, 2,000 m, 5,000 m, half marathon, or marathon row, or a no-race fitness block. Target splits per 500 m and stroke rates come from any recent result, heart-rate ranges come from a max you've actually seen (never an age formula) or else the talk test, with back-friendly long rows and strength for bone health.
- New to running? If you can't run 30 minutes yet, it starts with a run-walk phase and explains running terms in plain words.
- Adds strength training matched to your equipment (bodyweight, dumbbells/kettlebells, or barbell), placed around your hard runs and long run.
- Plans for heat: a warm race gets heat-adaptation work and race-day guidance.
- Race week gets a guide: carb loading done right, fueling you've practiced, target pace and splits, what to wear, and a send-off.

**Fits your life**

- Move a session to another day in the week, or swap a hard workout for an easy run when the day goes sideways.
- Away for a few days? Mark the dates during setup or from the plan. Those sessions drop out, and your long session moves to another day that week if one fits.
- Can't run, ride, or row today? Do any session as one of the others: same effort, adjusted time (a ride runs about 1.5 times as long as the run it replaces), with cautions for a sport you may not be used to and a flag if swaps start to pile up.
- Missed a few days, a week, or more? It tells you what to keep, what to skip, and can push your plan back.
- After the race, enter your time: it becomes your new benchmark, and the app suggests recovery and a different next challenge.
- Follow your own plan instead: upload the template, any spreadsheet (.xlsx or .csv), or a plan written as a table in a document (.docx, or a Google Doc downloaded as Markdown). Run, bike, swim, brick, and strength all work. Add a Workout steps column in Intervals.icu workout text and those sessions arrive in Intervals.icu (and on your watch) as structured workouts.
- Converting a plan you already have? The upload screen walks through the options, easiest first: upload it as is, rename a few headers, copy it into the template, or use the built-in prompt to have an AI assistant convert it.

**Goes where you train**

- Follow any workout in a big-print, one-step-at-a-time view on your phone, propped on the treadmill or rower. No watch or pairing needed.
- Add sessions to your calendar, save a PDF, or download an Excel file you can edit and upload again.
- Save a backup file to move your plan to a new phone, or share your plan setup with a friend.
- Download structured workouts for your watch (`.fit` for Garmin, Coros, and Intervals.icu; `.zwo` for TrainingPeaks and Zwift), or send your plan straight to your Intervals.icu calendar. From Intervals.icu, planned workouts can reach Garmin, Coros, Suunto, Wahoo, and newer Amazfit watches, and Apple Watch through a sync app like Watchletic. Fitbit and Pixel Watch don't accept outside workouts yet.

## How plans are built

The short version, in the order a plan comes together. The full rules, a glossary, and the plans and research they come from are in [RULES.md](RULES.md).

1. **What does it ask you?** Goal race, experience, recent weekly volume, timeline, current fitness, run days, and strength.
2. **Where are you starting?** Experience sets the starting point and the options. New runners who can't run 30 minutes yet start with run-walk (Couch to 5K style), get plain-language workouts, and ease into strength. Runners who have trained before can lengthen weekday runs; runners who train regularly can also pick a build style.
3. **What are you training for?** Paces come from a recent race or time trial, and your goal time is rated on track, ambitious, or big stretch. Plans of 10+ weeks include check-in time trials that update your paces, heart-rate zones, and goal check as your fitness changes. The race distance changes the workouts, not the mileage: volume follows you.
4. **How much time do you have?** Plans run base → build → peak → taper. With a race date, the plan length counts the week that holds race day, and setup shows that same number. Volume holds for a few weeks, then steps up (usually 10–20%), with cutback weeks. Short timelines step faster and say so. If the usual peak won't fit your days and pace, the plan peaks at what fits and tells you why.
5. **What fills each week?** Hard days are hard and easy days are truly easy. Long runs top out around 2.5 hours (3 hours for a couple of marathon dress rehearsals). At every level, no long run jumps more than about 10% past your longest of the past month, and no weekday run is as long as the long run. Strength goes on hard days, never the day before the long run.
6. **What happens when life gets in the way?** Moves, easier days, and missed training are handled without making up lost work.
7. **What about indoor rowing?** The same flow with rows instead of runs. Volume is in minutes, paces are 500 m splits from your benchmark (converted with Paul's Law), zones follow the GB Rowing Team matrix with a stroke rate for each, most rowing is easy, long rows are capped and split into pieces for anyone with past back pain, and strength fills the bone-loading gap rowing leaves.
8. **What about cycling?** Volume is in hours, targets follow Coggan's power zones with heart rate, effort, and cadence alongside, every goal builds FTP first and gets specific in the last weeks, hard sessions go indoors, and a bike fit card and strength cover the injury and bone-health gaps.

Expert mode turns off the safety caps for people who know what they're doing.

## Getting workouts onto your watch

| You use | Do this |
| --- | --- |
| **Intervals.icu** (recommended for Garmin) | In the plan view, open **Send to Intervals.icu**, paste your API key (Intervals.icu → Settings → Developer Settings), and send. Turn on "Upload planned workouts" in Intervals.icu's Garmin settings and the next week reaches your watch at each sync. Sending again updates the same workouts; **Remove sent** deletes only what this app added. |
| **Garmin, no Intervals.icu** | Tap **Watch files (.fit)**, unzip, and copy the files to the watch's `GARMIN/NewFiles` folder over USB, or import them in Garmin Connect on the web where it offers import. |
| **TrainingPeaks** | Tap **TrainingPeaks/Zwift (.zwo)**, unzip, then in your Workout Library open a folder's menu → **Import Workout** and select the files. TrainingPeaks can sync them to Garmin. |
| **Zwift** | Copy the `.zwo` files into `Documents/Zwift/Workouts/<your Zwift ID>`. |
| **Coros, Polar, others** | Use the app's workout import with the `.fit` files. |

Watch files are made for generated run workouts, with pace or heart-rate targets for each step. Uploaded plans go to Intervals.icu and your calendar with their full text, but don't get step-by-step watch files.

## Privacy

Everything you enter, and every file you upload, stays on your device. There's no account, no tracking, and no server receiving your data. Clearing your browser data clears your plan, so save a backup now and then (Export & sync → Keep your plan safe). Adding the app to your Home Screen also helps, since browsers can clear saved data for websites you haven't visited in a while.

Backup files never include your Intervals.icu API key. A shared plan link carries only your plan setup (race, dates, run days, and strength choices), not your fitness, goal time, heart rate, or check-ins.

When a new version is published, the app shows a banner. Updating keeps your plan, and the app saves a copy on your device first in case anything goes wrong.

If you use **Send to Intervals.icu**, your API key is saved only on your device and sent only to intervals.icu. The key gives full access to your Intervals.icu account, so tap **Forget my key** when you're done on a shared device. If you lose a device, regenerate the key in Intervals.icu (Settings → Developer Settings); that cuts off the old one everywhere.

The page has a content security policy that lets it connect only to itself and intervals.icu, and it loads no outside code. Text from uploaded files, backups, and shared links is always checked and escaped before it's shown, and oversized or damaged files are turned away with a message.

**Erase everything on this device** (on the first screen under "Is my data private?", and in Export & sync) removes your plan, answers, check-ins, automatic backup, and Intervals.icu key. Use it on shared or borrowed devices. It doesn't touch backup files you saved or workouts already sent to Intervals.icu.

Found a security or privacy problem? Please report it privately, not in a public issue. See [SECURITY.md](SECURITY.md).

## Feedback

Found something confusing, broken, or missing? [Send feedback](https://github.com/ZBTmaniac/training-block-builder/issues/new?template=feedback.yml) (needs a free GitHub account). Feedback posts are public, so leave out personal details.

## Accessibility

The app works with screen readers and a keyboard, and has a color-blind friendly palette (Whole plan → Display). Every color also has a text label, and the PDF is text only.

## Not medical advice

This tool builds plans from widely used coaching principles. It doesn't know your health history. Listen to your body, and check with a professional if something hurts or you have a medical condition.

---

<details>
<summary><b>For developers</b></summary>

It's a single-page web app with no build step and no dependencies.

| File | What it is |
| --- | --- |
| `index.html` | The whole app: markup, styles, and script |
| `bb-sw.js` | Service worker that caches the app for offline use |
| `bb-manifest.json` | Name, colors, and icons for "Add to Home Screen" |
| `bb-icon-*.png`, `apple-touch-icon.png`, `favicon.ico` | Icons |
| `RULES.md` | How plans are built, with references |

**Updating:** the app loads fresh from the network when online, so a merged change shows on the next open. Still bump `CACHE` in `bb-sw.js` (for example `block-builder-v15` → `v16`) and `APP_VERSION` in `index.html` so the offline copy and the version shown in the app stay in step.

**Workflow:** changes go on a branch, get opened as a pull request, and are merged into `main`. GitHub Pages publishes `main` automatically.

**Paid plans:** the repo contains no paid plan content. Plans people upload stay on their own devices.

</details>

## Testing changes

Every pull request runs `tests/run_tests.py` on GitHub. It builds about 2,800 running, rowing, cycling, duathlon, and triathlon plans in a real browser and checks that nothing crashes, no plan text says "undefined", races land on race day, watch files open in a FIT parser, and the setup flow clicks through on a phone-sized screen. It also compares every plan with `tests/baseline.json`, so a change to one sport can't quietly change another. `tests/hostile.py` feeds in uploads, backups, share links, and Intervals.icu replies built to break the page, and checks the privacy buttons.

The page's content security policy allows its one script by hash, so **after any edit to `index.html`, run `python tests/csp.py --fix`**. The tests fail until you do, because a stale hash would stop the app from running.

To run it yourself: `pip install playwright fitparse`, `python -m playwright install chromium`, then `python tests/run_tests.py`. If a change to plans is intended, run `python tests/run_tests.py --update` and commit the new baseline with it.
