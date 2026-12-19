# How Training Block Builder builds plans

These rules drive the generated plans and the checks on uploaded plans. They come from widely used training plans and coaching books, plus published research where we use specific numbers. References are at the end, and unfamiliar terms are in the [Glossary](#glossary).

The guiding principle: **flag, don't forbid.** When something looks risky or ambitious, the app explains why and suggests fixes, and you always get the plan you choose. That includes the multisport starting points: below them, the app recommends a shorter race or a single-sport plan first, then builds the plan you picked. Expert mode turns the safety caps off entirely.

The rules follow the order a plan is built in:

1. [What does it ask you?](#1-what-does-it-ask-you)
2. [Where are you starting?](#2-where-are-you-starting)
3. [What are you training for?](#3-what-are-you-training-for)
4. [How much time do you have?](#4-how-much-time-do-you-have)
5. [What fills each week?](#5-what-fills-each-week)
6. [What happens when life gets in the way?](#6-what-happens-when-life-gets-in-the-way)
7. [What about uploaded and multisport plans?](#7-what-about-uploaded-and-multisport-plans)
8. [What about indoor rowing?](#8-what-about-indoor-rowing)
9. [What about cycling?](#9-what-about-cycling)
10. [What about masters athletes?](#10-what-about-masters-athletes)
11. [What about duathlon?](#11-what-about-duathlon)
12. [What about triathlon?](#12-what-about-triathlon)
13. [How is your data kept private?](#13-how-is-your-data-kept-private)
14. [Glossary](#glossary)
15. [References](#references)

---

## 1. What does it ask you?

- **Goal:** race distance (5K, 10K, half, marathon) and an optional goal time.
- **Experience:** new to running, trained before, or train regularly. For new runners and anyone below the plan's starting floor: how long you can run right now without stopping.
- **Recent volume:** weekly miles or kilometers.
- **Timeline:** a race date or a plan length, and a start date. Race-date plans also ask about race-day weather. A race-date plan runs from the start date through the week that holds race day, so a Monday start with a race 12 weeks later on a Monday makes a 13-week plan. Setup, the review screen, and the plan all show that same number of weeks.
- **Current fitness:** a recent race or time trial, or a best guess (labeled as such). Optional threshold heart rate, tested or a watch estimate.
- **Your week:** run days (3–6; 3 is flagged), long run day and hard workout day.
- **Strength:** days per week and equipment.
- **Units:** miles or kilometers.

## 2. Where are you starting?

Experience sets how plans start, how fast they build, and how many options you see.

| | New to running | Trained before | Train regularly |
| --- | --- | --- | --- |
| Run-walk start if you can't run 30 minutes yet | Yes | Yes, if below the starting floor | Yes, if below the starting floor |
| Workout wording | Plain language, effort out of 10, minutes shown | Standard | Standard |
| Strength start | 1 light session a week for the first month | As chosen | As chosen |
| Weekday run limit | 70 minutes | 70, 80, or 90 minutes | 70, 80, or 90 minutes |
| Build style | Steady | Steady | Steady, Daniels, or Aggressive |
| Goal-check improvement range (12 weeks) | 5–10% | 3–6% | 1–3% |

### New runners: the run-walk start

- New runners, and anyone whose weekly volume is below the plan's starting floor, are asked how long they can run without stopping. A best guess is enough; an optional quick check is offered (5 minutes of brisk walking, then run at a talking pace until you need to walk).
- Under 30 minutes gets a run-walk phase first, in the style of Couch to 5K: three sessions a week with a rest day between each, run and walk intervals that lengthen each week (1 min run / 1.5 min walk up to 30 minutes continuous), a 5-minute walk to warm up and cool down, and an optional easy walk on a 4th day.
- Where you start depends on your answer: "not yet" and "under 5 minutes" start at the beginning, 5–15 minutes skips a few weeks, 15–25 minutes skips more. Any week can be repeated with one tap if it felt hard.
- If enough weeks remain after reaching 30 minutes, the regular plan takes over from about 3 × 30 minutes a week. If not, the whole plan is run-walk and ends with the race (walk breaks welcome) or, without a race date, a finish run (your first 5K, or 30 minutes non-stop). A race date that's too close compresses the progression and says so.
- Running words (easy, effort scale, strides, tempo, intervals, float, long run, cutback, taper, run-walk) are explained in the plan. Reading them is required before the plan is built only when it continues past run-walk.
- New runners get plain-language workouts (effort out of 10 instead of RPE, "pickups" instead of strides, minutes alongside distance) and lighter strength: one session a week for the first month, starting around 6 out of 10, technique first.

## 3. What are you training for?

### Distance changes the workouts, not the volume

- Volume is set by the runner, not the race distance. A 5K plan for an experienced runner can have as much running as a half marathon plan.
- 5K: VO2 intervals and fast reps, with threshold supporting. 10K: threshold-led, with VO2 supporting. Half and marathon: threshold and tempo work, then race-pace work in the peak phase.

### Paces and heart rate

- A recent race or time trial is converted to a 5K equivalent (Riegel's formula), and training paces are set from it in the style of Daniels' VDOT tables.
- Heart-rate targets are percentages of threshold heart rate. Short, fast reps use pace or effort instead, because heart rate lags on short intervals.

### Goal check

1. Project the benchmark to the goal distance: projected = benchmark time × (goal distance ÷ benchmark distance)^1.06 (Riegel).
2. Expected improvement by race day comes from your experience level (see the table above) for a 12-week plan. Shorter plans scale down in proportion; longer plans scale up to 1.5× at 24 weeks, flagged as less certain.
3. Projected range: fast end = projected × (1 − high %), slow end = projected × (1 − low %).
4. Rating: at or slower than the fast end is on track; up to 5% faster is ambitious; faster than that is a big stretch.

The check shows live on the benchmark screen and again on the plan. Big-stretch goals use projected pace for race-pace workouts, so nobody does reps at a pace they can't hold.

### Check-ins

- Plans of 10 weeks or more get a check-in about every 8 weeks, starting around week 6, in place of that week's quality session. They prefer cutback weeks and never fall in the last 3 weeks.
- The check-in is a 30-minute solo time trial: distance covered sets your paces, and average heart rate over the last 20 minutes sets threshold HR. A tune-up race works too (5K or 10K for any plan; also a half for half and marathon plans). Races of 10K or longer can set threshold HR; a 5K runs too high.
- Entering a result updates paces, heart-rate zones, and the goal check for the rest of the plan. The goal check then counts only the weeks left. Weekly volume doesn't change.
- A result reflects your fitness and the conditions on test day. Heat, cold, and humidity all shift heart rate and pace, so a threshold HR set in summer can push you too hard in cool weather, and one set in winter can slow you down too much in the heat. Test in conditions like the ones you train in, and retest when the season changes or workouts start to feel too hard or too easy.

## 4. How much time do you have?

### Phases

- Base → build → peak → taper.
- Base is about a third to half of a half or full marathon plan, longer when your current volume is far below what the plan needs, shorter when you're already there.
- Taper: 5K about a week, 10K 7–10 days, half 1–2 weeks, marathon 2–3 weeks.
- Intensity by phase: base is strides and hills with at most one light session; build adds real quality work; peak is race-specific (half-marathon pace, or goal-pace miles inside marathon long runs); taper keeps short touches of race pace.

### Weekly volume

- Starts at your recent volume, with a small floor for new runners.
- **Steady build (default):** hold a level for about 3 weeks, cut back the 4th, then step up as much as about 20% (after Daniels' approach: hold volume 3–4 weeks, then add about a mile per run). Low starting volumes use the bigger steps; most plans step 10–15%.
- Timelines too short for that hold for 2 weeks with no cutbacks, still stepping at most about 20%. If the plan's usual peak still can't be reached, the plan peaks lower and says so.
- **Daniels build** (train regularly only): hold 3 weeks, then add about a mile per run day, up to 10 a week. No planned cutbacks.
- **Aggressive build** (train regularly only, asks for confirmation): step every 2 weeks by up to 30%, no cutbacks.

### When the usual peak won't fit

- Peak volume is time-aware: if your run days can't fit the usual peak within the long-run and weekday run limits at your easy pace, the plan peaks at what fits and suggests adding a run day.
- Runners who have trained before can raise the weekday run limit to 80 or 90 minutes. The extra is spread across easy runs (and the easy parts of workout days) rather than added to one run; recovery runs and the long run don't change.
- If you already run more than your days and limits can hold, weekday runs go up to 90 minutes so the plan doesn't cut your volume.
- Marathon plans stop for a "know what you're signing up for" page only when the peak lands more than about 15% under the usual peak **and** a different choice of days, weeks, or weekday limit would fix it. When pace is the limit (even 6 days can't fit the usual mileage), the plan is built around time on your feet and says so in a note instead.

## 5. What fills each week?

### Two rules at every level

These can't be changed outside expert mode:

- No long run more than about 10% past the longest run of the past 4 weeks.
- No weekday run as long as the long run.

A 2025 study of about 5,200 runners found single-run jumps past the longest run of the past 30 days were the clearest injury predictor, more than week-to-week increases.

### Day layouts (half and marathon)

| Days | Layout |
| --- | --- |
| 3 (flagged) | Quality · tempo · long run |
| 4 | Quality · easy · tempo · long run |
| 5 | Quality · easy · tempo · long run · recovery |
| 6 | Easy · quality · easy (medium-long for marathon) · tempo · long run · recovery |

New runners get easier versions of the quality days. When marathon long runs carry goal-pace work in the peak phase, one of the other hard days is dialed down.

### Long runs

- Built toward a distance-specific peak, then capped: the lesser of about 25–30% of the week and 150 minutes, with a 20-mile ceiling (after Daniels). 5K and 10K long runs are shorter (60–90 minutes by experience) and stretch with a longer weekday run limit.
- Slower marathoners with 16+ weeks and a starting long run of about 6 miles take two dress-rehearsal long runs to 3 hours or 16 miles; every other long run stays under about 2.5 hours (informed by the Hansons approach of capping the long run and leaning on weekly volume).
- A long run over about 40% of the week is flagged, with fixes: add a short run, add a midweek medium-long run, run-walk, or a longer plan.
- Long runs are hard because of the distance, not the pace. Dress rehearsals practice race fueling, kit, and goal-pace segments.

### Other runs

- No run under about 20–30 minutes; floors are set in time, not distance.
- Weekday runs are capped at the weekday run limit (70 minutes by default; 45 for recovery runs). On 5–6 day plans, extra volume goes into one midweek medium-long run (up to 70% of the long run or 90 minutes).
- Main sets are kept to about 60% of the day's distance so warm-up and cool-down fit.

### Workouts

- Hard days are very hard with very easy recoveries; easy days are truly easy, with strides for leg speed without fatigue.
- Tempo days default to float sets: threshold reps with a short float at steady pace instead of a full stop. Cruise intervals (Daniels) are used for 5K/10K threshold work.
- Race-pace work in long, continuous blocks is costly, so total race-pace volume is capped and broken into reps first.

### Strength

- Heavy, low-rep lifting plus jumps. Research on distance runners supports this: heavy resistance training and plyometrics improve running economy, with heavy loads and longer programs (10+ weeks) showing the larger effects.
- Templates by equipment: bodyweight, dumbbells/kettlebells, or barbell. A heavy day, a moderate day, and on 3-day plans a power day. Peak and taper drop to one maintenance session; no jumps in the last 10 days.
- Placed on hard run days, at least 48 hours apart, never the day before the long run. Strength backs off in the run plan's cutback weeks.
- Progression is by effort (RPE): when every set feels easier than its target, add load.
- Choosing no strength or bodyweight only shows a short note on why lifting matters. Any lifting is better than none.

### Race-day heat

- Warm or hot races get heat-adaptation work (easy runs in the warmest part of the day, or a post-run sauna or hot bath) in the two weeks before race week, warm-race practice on the last long runs, and a race-day pace adjustment.
- Expected slowdown is estimated at roughly 4–4.5 seconds per mile for each °C above about 15°C (59°F) for mid-pack marathoners, scaled down for shorter races. Most heat adaptation happens within 7–14 days.
- Overdressing to simulate heat isn't recommended.

## 6. What happens when life gets in the way?

### Moving or easing a day

- Any day's session can move to another day in the same week (it swaps with what's there, and strength moves with it).
- A hard workout can be swapped for an easy run of the same distance. It isn't made up later.
- After a move, back-to-back hard days and strength the day before the long run are flagged.
- Changes are saved by date and carry into calendar, Excel, watch files, and Intervals.icu.

### Days you can't train

- Add dates you're away during setup (on "When is it?") or any time from the plan. Each range can be up to 60 days.
- Sessions on those days drop out and aren't made up later, the same rule as missed training: one good week beats one crammed week.
- If the long session falls on an away day, it moves to the nearest open day that same week, but only to a day with no hard session on either side. If no day fits, it's skipped. Two hard days in a row cost more than one missed long session.
- Race day never moves. If it's inside your away dates, it stays and is flagged.

### Doing a session as another sport

- Any easy, long, or workout day (not a race, test, or check-in) can be done as a run, ride, or row instead, for injury, weather, travel, or a broken machine. The plan carries on as written afterward.
- **Easy and long days** keep the effort and change the time. A ride takes about 1.5 times as long as the run or row it replaces, which usually works out to 3 to 4 times the distance; runs and rows swap minute for minute; a ride becomes a run or row about two-thirds as long. Into a sport you may not be used to, easy days stop at 60 minutes of running or 45 of rowing, and long days at 90 and 60.
- **Workouts** keep their shape and effort by time: the same warm-up, the same number of reps and rests at the same effort out of 10. Distance reps are converted to time at your planned pace. Into running or rowing, reps are dropped until the session fits those same limits.
- Targets are effort and breathing, not pace, power, or heart rate, because those don't carry across sports (heart rate usually runs lower on a bike at the same effort). Swapped days get no watch file.
- Cautions: rowing needs the stroke first (with links to Concept2's technique pages) and is hard on your back without it; running adds impact, so anyone not running lately keeps it short and easy or mixes in walking; hard rides go indoors or on a traffic-free route.
- **How much is too much:** when more than half of a week's sessions are swapped, or swaps run four weeks in a row, the swapped days are flagged. Research supports replacing 20 to 50% of running with cycling for a few weeks with no clear loss in VO2 max or race times, but not swapping everything, and not for months, because running economy and your legs' tolerance for impact come only from running.

### After the race

- Enter your finish time and it becomes your new benchmark.
- Recovery before hard training: 5K, 3–5 easy days; 10K, about a week; half marathon, 1–2 weeks; marathon, 3–4 weeks.
- The next-plan options lead with a different distance, since training in seasons and mixing distances helps people stay fresh and keep coming back. Choosing another marathon right away is allowed, with a note that back-to-back marathon builds raise the risk of injury and burnout.
- The new plan starts after recovery, from about 70% of your peak volume.

### Missed training

- A few days: carry on. About a week: carry on, swap in the missed week's most important session (long run > quality > tempo), and don't add the missed miles. Sick, hurt, or 2+ weeks: step back before stepping up.
- Push back: plan-length plans shift later; race-date plans rebuild from next week at a lower volume, keeping the full taper.

### Race week

- A race-week guide covers fueling, pacing, what to wear, and race-day logistics.
- Carb loading for the marathon: about 10–12 g of carbs per kg of body weight a day for the last 36–48 hours, mostly by swapping fat, fiber, and protein for carbs rather than eating more. For a half, a carb-focused last day or so; for a 5K or 10K, a normal carb-based dinner.
- In-race fueling: 30–60 g of carbs an hour by default, and up to about 90 g only if you've practiced it.
- Pacing: target pace (your goal, or the middle of your projected range when the goal is a big stretch) with even-pace splits for a flat course, a slightly slower first mile or two, and links to course-specific pace tools.

## 7. What about uploaded and multisport plans?

- Two sessions a day at most; a brick counts as one.
- Two hard endurance sessions on one day are flagged unless it's a brick.
- Heavy legs pair with the easiest, lowest-impact session. Strength the day before a long or quality run is flagged; the day before a long ride or brick is fine.
- Weekend stacking (long ride or brick, then long run) is expected.
- A week with no rest day or easy-swim day is flagged.
- High-volume weeks (about 8+ endurance sessions or 10+ hours) should keep strength to 1–2 short sessions.

---

## 8. What about indoor rowing?

Rowing plans use the same flow, phases, check-ins, strength, edits, and exports as running plans, with rows in place of runs. They're built for the rowing machine (ergometer) only. Anything not covered here works the same as for running.

### What does it ask you?

- **Goal:** 1,000 m, 2,000 m, 5,000 m, half marathon (21,097 m), marathon (42,195 m), or "stay in shape" with no race. Rowing half and full marathons are the same distances as running ones.
- **Experience** (new, rowed before, rows regularly) and **recent rowing per week, in minutes.** Count rowing only: fitness from other sports helps your engine, but your back and technique still need time to adapt.
- **Low back pain in the past year.** Back pain is the most common rowing injury, and past back pain is its strongest predictor, roughly doubling the odds of new pain. A yes changes one thing: long rows come in pieces (below).
- **A benchmark:** any full-effort piece from 500 m to a marathon, or skip to train by effort and stroke rate. New rowers are told to skip the all-out test until their technique settles.
- **Rowing days:** 3, 4, or 5 (Concept2's plans use 3–4). Half and full marathon plans on 3 days get a note, since Concept2's plans for those use 4.

### How are paces set?

- Your result is converted to a 2,000 m split (time per 500 m) with **Paul's Law**: the split slows about 5 seconds each time the distance doubles. Relative to 2,000 m, that's about −10 s for 500 m, −5 s for 1,000 m, +6.6 s for 5,000 m, +17 s for a half marathon, and +22 s for a marathon. It assumes a balance of speed and endurance, so it's a starting point; check-in tests correct it.
- Training zones follow the GB Rowing Team training matrix, which sets each zone as a share of 2,000 m speed, cross-checked against Concept2's plans. For a 2:00 split, targets are (seconds per 500 m slower than 2k pace):

| Zone | What it is | Offset at a 2:00 split | Stroke rate | Effort |
|---|---|---|---|---|
| UT2 | Easy, conversational; most of your rowing | +22 to +30 | 18–20 | 2–3 of 10 |
| UT1 | Steady, a few words at a time | +14 to +20 | 20–22 | 4 |
| AT | Threshold, comfortably hard | +7 to +12 | 24–26 | 5–6 |
| TR | Near 2,000 m pace | 0 to +4 | 28–30 | 7–8 |
| AN | Short and fast | −6 to −2 | 30–34 | 9 |

- Offsets scale with your split (a 2:30 split gets offsets 25% larger), so each zone stays the same share of your speed.
- Race pace for your goal distance comes from Paul's Law, with a stroke-rate range for each: 30–34 spm (1,000 m), 28–32 (2,000 m), 24–28 (5,000 m), 22–26 (half), and 20–24 (marathon).
- Every target shows watts next to the split. On air rowers like the Concept2, watts come straight from the split (watts = 2.80 ÷ (seconds per meter)³), so they're the same target in different units. Other machines may calculate watts differently.
- **Heart rate (optional):** with a max heart rate, easy and steady targets add a heart-rate range: UT2 60–70%, UT1 70–80%, and AT 80–85% of max, in line with Concept2's max-HR-based zones and common masters rowing guidance. Short, hard pieces (TR, AN, race pace) don't get one, because heart rate lags on them.
- **No age-based max.** Formulas like 220 − age or Tanaka's 208 − 0.7 × age are population averages that miss by about 11 to 12 beats for a typical person, enough to put an easy row in the wrong zone. The max comes only from a number you've actually seen, or from the highest heart rate you enter on a check-in test (labeled as such; your true max may be a few beats higher, which keeps easy rows easy).
- **Without a max, the talk test.** Easy rows say "you can talk in full sentences," steady rows "short phrases," and threshold "only a few words at a time." The point where talking first gets hard lines up closely with the ventilatory threshold on both treadmills and bikes, and the talk test holds up as a way to set training intensity. It needs no equipment and no all-out test.
- Every target shows a stroke rate. Heart rate lags on short pieces, and stroke rate is how rowers keep easy rows easy. Without a benchmark, targets are effort plus stroke rate.

### What fills each week?

- **Volume is in minutes.** Plans start at your recent minutes, with a floor of 60 (new), 90 (rowed before), or 120 (regular). They build toward a peak by goal and experience, using the same step-up ramp, cutback weeks, and 20% cap as running plans:

| Goal | New | Rowed before | Regular |
|---|---|---|---|
| 1,000 m | 120 | 160 | 210 |
| 2,000 m | 130 | 180 | 240 |
| 5,000 m | 140 | 190 | 250 |
| Stay in shape | 120 | 160 | 210 |
| Half marathon | 180 | 230 | 300 |
| Marathon | 220 | 280 | 360 |

- **Most rowing is easy (UT2).** About 80% of rowing volume at low intensity is the norm in rowing training. New rowers get one hard session a week; everyone else gets two (one is a steadier UT1 or short-speed day).
- **Hard sessions** follow Concept2's 2k, 5k, half, and marathon plans, the Pete Plan, and the GB matrix example sessions: threshold intervals (like 3–5 × 5 min), then repeats (500 m, 1,000 m, 1,500 m, 2,000 m), then race-pace work (like 8 × 500 m at 2k pace, 2 × 2,500 m at 5k pace, or 2 × 25 min at marathon pace). The rest between reps is easy paddling. If a slow split would stretch a session past about 75 minutes, reps are trimmed.
- **Long rows** take a share of the week (40% on 3 days, down to about 25% on 6), grow no more than about 10% past your longest row of the past month, and top out at 35–60 minutes for 1,000 m to 5,000 m, 70–90 for the half, and 100–150 for the marathon, by experience. Elite programs cap low-intensity sessions around 90–100 minutes, and longer ergometer sessions are a back-pain risk, so marathon plans rely on steady weeks and fueling practice rather than full-length rows.
- **Back-pain history:** long rows over 40 minutes are split into pieces of 30 minutes or less, with a 2-minute stand-and-stretch between. Everyone gets the note that form fades with fatigue (that's when lumbar flexion increases), and to finish with easy paddling if form slips.
- **Other rows** are capped at 60 minutes and are never as long as the long row. Every other week, easy rows add rate play (1 minute at 24 spm every 5 minutes, same easy effort), adapted from the stroke-rate changes in Concept2's beginner plan.
- **Technique comes first.** Rowing form matters more for injury than running form does, because back strain climbs when the stroke sequence breaks down. Every hard session's warm-up includes the pick drill (arms only, arms and body, half slide, full slide), every easy row carries a weekly form cue from Concept2's common-errors guide and British Rowing's technique model, and hard sessions say to end the set when form breaks down. Plans show a "How to row well" card in weeks 1–2 and in Whole plan, with links to Concept2 and British Rowing technique videos and a suggestion to film yourself from the side.
- **Damper:** 3–5, or a drag factor of about 110–130. Damper sets how heavy each stroke feels, not how hard the workout is.

### What about strength?

Rowing isn't weight-bearing or high-impact, so it loads bones less than walking, running, jumping, or lifting. Strength days (the same templates as running, with jumps and loaded single-leg work) fill that gap and protect the back. British Rowing and rowing strength coaches recommend about 2 sessions a week for club and masters rowers. The rules from section 5 apply, plus: never on the long-row day or the day before it. With past back pain, the heavy day suggests the swap for the main lift until it feels solid.

### Check-ins, race week, and after

- Plans of 10+ weeks get a test every ~8 weeks: 2,000 m for 1,000 m and 2,000 m goals, 5,000 m for the rest (less all-out, and better for newer and older rowers). Enter any distance; it's converted with Paul's Law.
- Plans with no race end with a test (2,000 m or 5,000 m).
- Race week: rest the day before, a short easy row with 3 × 30 s at race pace two days out. The race guide covers setup (damper, straps, monitor), fueling (carbs from about 75–90 minutes, as for running), and even pacing with a target split and checkpoints.
- After the race, your time becomes the new benchmark. Recovery is shorter than after a run of the same length (rowing has little impact): a few days after 1,000–2,000 m, about a week after 5,000 m or a half, and 2–3 weeks after a marathon.

### Watch files and Intervals.icu

Any session can also be followed in the app's big-print view: one step at a time with the target, a timer, and the screen kept on, for any rower or treadmill with no device pairing.

Rows export as .fit workouts with sport set to indoor rowing and split targets as speed ranges. Intervals.icu receives them as Rowing workouts. Garmin support for rowing workouts varies by watch, and the Concept2 PM5 can't read .fit files (build them in ErgData or on the monitor). There's no .zwo export for rowing.

---

## 9. What about cycling?

Cycling plans use the same flow, phases, check-ins, strength, edits, and exports, with rides in place of runs. They're indoor-first: hard sessions are written for a trainer or indoor bike, and long rides are fine outdoors.

### What does it ask you?

- **Goal:** raise my FTP (no event), century or gran fondo, gravel event, time trial, or criterium or road race. For centuries and gravel events, about how many hours you expect to ride (2 to 8+); that sets how long the long rides get.
- **Experience** (new, some structure, trains regularly), **recent hours per week**, and **longest recent ride**.
- **Setup:** smart trainer, indoor bike that shows watts, power meter, heart rate only, or nothing. Every target lists watts (% FTP), heart rate (% threshold HR), effort out of 10, and cadence, so a plan works on any setup; the setup only decides which leads.
- **FTP,** entered directly or from a test: 95% of a 20-minute test's average, 75% of a ramp test's best minute, or 90% of an 8-minute test. Optional **threshold heart rate** from a 30-minute solo effort (average of the last 20 minutes). No FTP? Targets show % FTP and effort until the first test.

### How are targets set?

Zones follow Coggan's power levels, with threshold-HR ranges from the same model:

| Zone | % FTP | % threshold HR | Effort | Cadence |
|---|---|---|---|---|
| Recovery | 45–55 | under 68 | 1–2 | 85–95 |
| Endurance | 60–72 | 69–83 | 3 | 85–95 |
| Tempo | 76–87 | 84–90 | 5 | 85–95 |
| Sweet spot | 88–94 | 89–94 | 6 | 85–95 |
| Threshold | 95–100 | 95–100 | 7 | 90–100 |
| VO2 max | 106–120 | (lags; go by power or feel) | 8–9 | 95–105 |
| Anaerobic | 125–150 | (lags) | 9–10 | 100+ |

- **Spin bikes** estimate watts from cadence and resistance, and riders report errors of 10–20%. Plans on those bikes say to set FTP with a test on the same bike and treat the numbers as relative.
- **Heart rate** lags on short efforts, so intervals under about 3 minutes go by effort and cadence.

### What fills each week?

- **Volume is in time.** Plans start at your recent hours, with a floor of 2 (new), 3 (some structure), or 5 hours (regular), and build with the same ramp, cutback weeks, and 20% cap as running plans. Peaks, in hours a week (new / some / regular): FTP and time trial 3.5 / 5.5 / 8; crit 4 / 6 / 8.5; century and gravel 6.5 / 8 / 10, plus an hour for events of 6+ hours. Beginner century plans typically build from about 4 to 8 hours a week.
- **Mostly easy.** One or two harder sessions a week (new riders get one). Time-crunched riders at 6–8 hours need no more than that. Polarized versus pyramidal is contested, so plans take the middle: mostly endurance, with sweet spot, threshold, and VO2 max work.
- **One engine, specific finish.** Base and build raise FTP for every goal: sweet spot and tempo in base, threshold and VO2 max in build. The peak phase gets specific: time trials extend threshold time (2 × 20 min, 3 × 15 min); crits add repeated surges (sets of 30/30s, sprints); gravel adds long sweet spot and tempo, plus tempo in the last hour of long rides to train durability; centuries add long tempo and sweet spot, with fueling practice.
- **Long rides** take a share of the week (40% on 3 days down to about 25% on 6, up to 55% for event plans), grow by about 15 minutes or 10% a week, whichever is more, from your longest recent ride, and top out at 2–3 hours for FTP, time-trial, and crit plans, or about 80% of your expected event time for centuries and gravel (at most 5–5.5 hours). Beginner century guidance is at least one 4-hour ride 2–3 weeks out.
- **Other rides** are capped at 90 minutes and are never as long as the long ride. Every other week, endurance rides add a cadence drill (1 minute at 100–110 rpm every 10 minutes).
- **Indoors or out:** hard workouts should be done indoors unless you have a route with no car traffic and few interruptions. Long rides are fine outdoors if you prefer; just ride safely.

### Bike fit, strength, and fueling

- **Bike fit is cycling's form.** Knee pain is the most common overuse injury in cyclists, with saddle height, saddle position, cadence, and foot position among the factors. Plans show an "Is your bike set up right?" card in weeks 1–2 and in Whole plan: saddle height for a 25–35 degree knee bend, the heel check, signs of too high or too low, one change at a time, and links to saddle-height guides.
- **Strength matters more for riders than runners.** Road cycling doesn't build bone, and studies find low bone density in many long-time riders. Masters cyclists who lifted or did impact work lost less bone over 7 years. Strength uses the same templates as running (loaded leg work and jumps), never on the long-ride day or the day before it.
- **Fueling:** 30–60 g of carbs an hour for rides of 1–2.5 hours, up to 90 g beyond that, practiced on long rides.

### Tests, race week, and exports

- Plans of 10+ weeks get a check-in test every ~8 weeks: the 20-minute FTP test with a power setup, or the 30-minute threshold HR test without. Enter any test type; it's converted to FTP. Plans with no event end with a test.
- Race week: openers the day before (a short ride with 3 × 1 min at threshold and 2 sprints), rest two days before. The race guide covers a bike check, fueling, and pacing by goal (centuries start easy and keep climbs below threshold early; gravel rides sweet spot on climbs and saves efforts for the second half; time trials hold 95–100% FTP and no more than about 105% in the first 5 minutes; crits stay near the front and save their matches).
- Exports: .zwo workouts with power as a share of FTP (Zwift, TrainingPeaks, and others use the FTP you set there), .fit workouts with watt or heart-rate targets for bike computers, and Intervals.icu events written in its workout syntax (% FTP and cadence), so Intervals.icu builds the structured workout from your own FTP there.

---
## 10. What about masters athletes?

Every sport offers an optional masters version for ages 50 and up. It's off unless the person enters an age of 50+ and picks it. It follows Joe Friel's *Fast After 50*, the best-known published method for masters endurance athletes, which Uphill Athlete and others also coach.

- **Two hard days a week:** the hard workout and the long session (long run, row, or ride), with at least two easy or rest days between them (Friel's "5+2" week). The second quality session becomes an easy one, and the days screen asks for two days between the long day and the hard day.
- **The hard work stays.** Friel's central point is that older athletes lose fitness by swapping intensity for easy volume; the remaining hard sessions keep their full intensity.
- **A lighter week every third week** instead of every fourth. Friel's 9-day plans recover after about 16 days of training; on 7-day weeks, every third week is the equivalent. On short timelines the climb is capped rather than dropping cutback weeks.
- **Strength is pushed harder.** Strength and sprint training maintained shin-bone strength over 10 years in masters athletes, so the strength screen's warning for zero lifting days is stronger.
- **Recovery and protein:** masters athletes recover more slowly after muscle-damaging exercise, but not after easy exercise, and post-exercise protein supports that repair. Plans say so in their notes.
- **Not included:** Friel's 9-day weeks. Every export (calendar, Intervals.icu, the weekly view) runs on 7-day weeks, and 5+2 with more frequent recovery weeks is Friel's own 7-day alternative. Slower ramp rates for older runners were considered but left out for lack of a published standard.

---

## 11. What about duathlon?

Duathlon is run, bike, run. The plans follow the structure of free, published duathlon plans and guides rather than our own coaching choices. Where a source is a paid plan, we used only its public description (sessions per week, weekly hours, and who it's for), not its workouts.

### What does it ask you?

- **Distance:** sprint (about 5 km run, 20 km bike, 2.5 km run) or standard (about 10 km, 40 km, 5 km). Longer duathlons aren't offered.
- **Level:** beginner, intermediate, or advanced, described by the entry requirements published plans list: beginner plans assume you can ride 40–50 minutes and run 30–40; intermediate plans start from riding an hour; advanced plans ask for a year of racing and 6–8 weeks of consistent training.
- **The starting point:** can you run 30 minutes and ride 45 minutes, each without stopping? If not, the app recommends a running plan (which starts with run-walk) or a cycling plan first, with buttons for both. If you go ahead, it still builds the duathlon plan: runs start at 20 minutes instead of 30, walk breaks are fine, and the plan notes say so. (Until version 0.20, this was a hard stop.)
- A running result for paces, your bike setup and FTP for ride targets, training days (4 to 6), long ride day, and hard run day.

### What fills each week?

- About three runs and two or three rides, with at least one rest day. That matches published plans: three rides and three runs, or three rides and four runs counting bricks, with one or two days off.
- **Hard run:** hills and fartlek in the base phase, then reps at 10K effort (220 Triathlon's 1 km repeats with a short jog), then race-specific work: short sharp reps for sprint, tempo reps for standard. Kept to about 75 minutes.
- **Hard ride:** tempo with short threshold surges in the base phase (220's 3 × [12 min moderate, 3 min vigorous]).
- **Bricks:** from the build phase, the hard ride becomes a brick once a week: a ride straight into a run. Beginners do a tempo ride and a short, controlled run off the bike; others do threshold work into a run at race effort; the peak phase uses brick repeats (220's 10 minutes on the bike and 6 minutes running, several rounds).
- **Race rehearsal:** in the peak phase the long ride becomes the whole run, bike, run sequence at a controlled race effort, every other week (once for beginners). Plans without a race finish with a practice duathlon.
- **Long ride:** easy endurance, building from your longest recent ride and capped by distance and level.
- **Runs grow slowly:** the longest run starts at the entry point for your level (30, 45, or 55 minutes) and grows about 5 minutes a week, up to 60 minutes for sprint and 80 for standard. Riding carries more of the early volume.
- **Pacing:** run 1 is hard but sustainable (about 8 out of 10 for sprint, 7 for standard); the bike is ridden so you can still run (threshold for sprint, sweet spot for standard); the first 500–800 m of run 2 always feel awkward.
- Weekly volume uses the same step-up ramp as the other sports, with cutback weeks and a short taper. Day before the race: openers, a short ride with two 3-minute efforts.
- Watch files cover single-sport days with the right sport; bricks, rehearsals, and race day are text only.

---

## 12. What about triathlon?

Triathlon is swim, bike, run, at sprint or Olympic distance only. Plans follow free, published plans: Lance Watson's 8-week beginner sprint plan for *Triathlete*, Taren Gesell's beginner sprint plan, Gale Bernhardt's 12-week swim plans, and 220 Triathlon's Olympic plans. For paid plans (USA Triathlon, Thrive Triathlon, and Bernhardt's TrainingPeaks plans) we used only the public description: weeks, hours, and who the plan is for. Rides, runs, and bricks are the duathlon sessions for the same bike and run distance.

### Why is the app careful about the swim?

- **Most triathlon deaths happen in the swim.** 90 of 135 deaths and cardiac arrests in U.S. triathlons from 1985 to 2016 were in the swim, the rate rose with age, and USA Triathlon's own review found deaths "were not confined to inexperienced triathletes" (Harris et al., 2017; USA Triathlon, 2012).
- So picking triathlon shows a caution first: swimming is technique-heavy and lessons or a coach make a big difference (USA Triathlon, U.S. Masters Swimming); open water carries real risk; and see a doctor for a physical focused on heart health, which the notes stress more from age 50.
- We present lessons and coaching as what coaching bodies advise, not as research: we found no study that measures their effect on triathlon swims.
- Where to send people: U.S. Masters Swimming's adult learn-to-swim instructor search. Total Immersion's free course was left out because it needs a 25 m swim to start.

### What does it ask you?

- **Distance:** sprint (750 m swim, 20 km bike, 5 km run) or Olympic (1,500 m, 40 km, 10 km), the World Triathlon standard distances. Race swims vary, so you can enter your race's swim in meters.
- **Level:** beginner, intermediate, or advanced, worded like duathlon. A beginner picking Olympic sees a recommendation to do a sprint first: published plans do take beginners to an Olympic, but over 16 weeks or more (Thrive, 220 Triathlon).
- **Pool:** 25 yards, 25 meters, or 50 meters. Swims are written in that unit.
- **The swim check** (decided December 19, 2026):
  1. "Can you complete your goal race's swim distance today?" Yes: the usual plan.
  2. Not yet: how far can you comfortably swim without stopping?
  3. At or above the race's minimum but short of its distance: a plan that starts lighter and builds the swim. Minimums: 100 yards or meters for sprint (Watson's starting point) and 400 m for Olympic (Thrive's). Building the swim inside the plan is published practice: Bernhardt's Olympic swim plan goes from 50 to 1,500 in 12 weeks.
  4. Under Olympic's 400 m but 100 or more: the app recommends a sprint for comfort and safety, then builds the Olympic plan if you go ahead.
  5. Under 100: the app strongly suggests a swim coach or adult lessons and asks you to confirm twice, once on the setup screen and once on its own page before the plan is built. It still builds the plan, with very short swims. The published floor is Bernhardt's 50; nothing published starts lower.
- **"I have a swim coach":** swim days become "swim with your coach" sessions with no set workout.
- **Open water:** is the race swim in open water, and have you swum in open water before? If the race is open water (or you're not sure) and you haven't, the plan adds open-water swims with a buddy near the end, because race day must not be your first open-water swim (USA Triathlon).
- **Riding and running:** can you ride 20 minutes and run 10 (sprint, Watson), or ride 60 and run or run-walk 30 (Olympic, Thrive), each without stopping? If not, the app recommends a sprint or a single-sport plan first, then builds the plan with shorter starts and walk breaks.
- **Weeks:** sprint plans flag fewer than 8 weeks (Watson), Olympic fewer than 12 (USA Triathlon), and Olympic for beginners fewer than 16 (Thrive, 220 Triathlon). A flag, not a stop.
- Then the same as duathlon: recent hours, longest ride, a running result, your bike setup, training days (5 or 6), long ride day, and hard run day.

### What fills each week?

- **Two swims a week**, the number published plans agree on for a first race (Bernhardt, USA Triathlon coach Marty Gaal, USA Triathlon's sprint guide), spaced apart, the first usually the day after the long ride.
- **5 days:** two swims, the long ride, the hard run, and the hard ride that becomes a brick: one standalone run and a brick run, rising to two runs, as in Watson's plan. **6 days** add an easy or long run. Expert mode allows 3 to 7; on 7, a third, easy swim.
- At least one rest day, a lighter week every fourth week (every third for masters), and a short taper, like the other sports.
- **Bricks** from the build phase, a ride straight into a run (Watson from about week 4; Gesell weekly in the last 4 to 6 weeks). Beginners do an easy-to-tempo ride and a short, controlled run.
- **Hard run:** the duathlon hard run. Beginners, and anyone below the riding and running starting point, run easy with strides in the base phase instead.
- **Long ride and runs:** like duathlon. Runs start at 20, 30, or 45 minutes for sprint (30, 45, or 55 for Olympic) by level, 10 below the starting point, and grow about 5 minutes a week.
- **Masters:** the hard ride becomes an easy ride, or an easy brick from the build phase, so the week keeps Friel's two hard days.
- **Peak weekly time** by level: sprint about 3.75, 5.5, and 7 hours; Olympic about 6, 8, and 10 hours (Bernhardt's beginner sprint tops out at 3.75 hours, USA Triathlon's and Thrive's beginner Olympic at about 6, 220's Olympic at 6 to 8). Weeks start from at least 2.5 hours for beginners, as Bernhardt's beginner sprint plan does.

### What fills a swim?

- **Shape:** warm-up, drills, a main set of repeats with short rests, and an easy cool-down (Gaal's beginner session).
- **Technique and speed swim:** drills (catch-up and 6-kick switch from USA Triathlon, one-arm from Active.com), kick, and 50s or 100s at 6–7 out of 10 (5 for beginners in the base phase), with 15–30 seconds' rest. Open-water racers swap kick for sighting practice from the build phase.
- **Endurance swim:** repeats at 4–5 out of 10. Repeats are at most half of what you can swim without stopping, so they grow as you do; that estimate grows about a third a week from your answer, which matches Bernhardt's 50 to 1,500 in 12 weeks. Late in the build and in the peak, it includes a straight swim toward your race distance (Bernhardt's steady straight swims). Plans without a race finish with a swim of the race distance.
- **How much:** the endurance swim grows from your starting point toward about twice the sprint distance (USA Triathlon: be able to swim about twice the race distance in the pool) or up to 2,000–3,000 for Olympic (Bernhardt: one swim that builds toward 1,500–2,000), by no more than about 10% or 100 a week. Swim volume and shoulder pain go together, and big jumps are the thing to avoid (Feijen et al., 2020). Under 100, steps are 50.
- **Effort:** out of 10, with breathing as the guide, as Bernhardt sets beginner zones. Every swim keeps its effort, with or without paces.
- **CSS paces (optional):** anyone who can swim 400 without stopping can enter their CSS (Critical Swim Speed) per 100, or a 400 and a 200 time trial from the same session. CSS per 100 is the 400 time minus the 200 time, divided by 2: the slope of the two-point critical-speed line (Wakayoshi et al., 1992; Scott, Burden, and Dekerle, 2023). Swims then add paces with zones about 5 seconds per 100 apart (TrainingPeaks): hard repeats at CSS (TrainingPeaks' and 220 Triathlon's CSS sets), beginners' base-phase repeats 5 seconds slower, steady and straight swims 10 slower, easy swims 15 slower. CSS from a 200 and a 400 tends to run a little fast (Scott et al.), so effort out of 10 still comes first. Not offered with a swim coach, who sets the swims.
- **CSS tests:** plans of 10 weeks or more test CSS partway through (about 45% of the way in; at about 40% and 70% from 16 weeks, so 4 to 8 weeks apart, as retest guidance suggests), once the swim estimate reaches 400 and never for people who started under 100. The test replaces that week's technique swim and follows the published protocol: a warm-up with build-ups, a 400 time trial, 5 to 8 minutes easy, then a 200 time trial. Entering the times on that day updates every swim pace in the plan.
- **Whole lengths only:** repeats are multiples of 50 in a 50 m pool, and 25s only in 25 yard or meter pools. Distances stay in your pool's unit; a 25 m length is about 9% longer than 25 yards.
- **No paddles:** regular paddle use was the clearest shoulder-injury risk in amateur triathletes (Schorn et al., 2018).
- **Open-water swims:** 20 to 40 minutes with a buddy, never alone (a lifeguard isn't a buddy), a bright cap and tow buoy, walking in slowly because cold water shock lasts 1 to 3 minutes, floating on your back if in trouble, sighting, and swimming parallel to shore (U.S. Masters Swimming, USA Triathlon, Royal Life Saving Society UK). They replace the technique swim in up to three of the last weeks before the taper.

### Race week and exports

- Race week: openers the day before, rest two days before, as in duathlon. The race guide adds the swim: start at the back or side, how cold water feels, how to signal for help and rest on a kayak without being disqualified, and wetsuit rules (USA Triathlon: allowed at 78°F or below, no age-group awards up to 84°F, banned above; World Triathlon age-group: banned at 22°C and above for swims up to 1,500 m).
- Bike and run pacing match the duathlon of the same distance.
- Watch files cover ride and run days. Swims, bricks, and race day are text only; Intervals.icu gets swims as Swim events with their planned time.

---

## 13. How is your data kept private?

These aren't training rules, but they decide what the app will accept and what it will contact. They follow OWASP's guidance on cross-site scripting, file uploads, and browser storage.

### What stays on the device?

- Everything: answers, plans, check-ins, uploaded files, and the Intervals.icu key are saved only in this browser. There's no account, server, tracking, or outside code.
- The page carries a content security policy that lets it run only its own script and connect only to itself (to check for updates) and intervals.icu. GitHub Pages can't send security headers, so the policy lives in a `<meta>` tag.

### What does the app accept from outside?

Four things reach the page from outside: uploaded files and pasted tables, restored backups, shared setup links, and Intervals.icu replies.

- **All outside text is escaped** before it's shown, so it can never act as part of the page.
- **Uploads:** files over 5 MB, sheets over 2,500 rows, more than 5,000 sessions, or spreadsheets that unpack to more than 25 MB are turned away with a message. Damaged spreadsheets and Word files get a message instead of an error.
- **Backups and share links:** only fields the app knows are kept, each must have the expected shape (dates as dates, numbers as numbers, settings from a short list or without markup characters), and anything else falls back to its default. A backup must still build a plan, or it's refused and the current plan is kept. Backups over 5 MB are refused.
- **Intervals.icu:** replies are never shown, only the app's own status messages. A backup can bring back only workout IDs this app creates, so "Remove sent" can never delete anything else from your calendar.
- If what's saved on the device is ever damaged, the app offers to restore a backup or erase everything instead of showing a blank page.

### How is the Intervals.icu key handled?

- It's saved only on the device, sent only to intervals.icu, and never put in backups, exports, or share links.
- **Forget my key** removes it from the device. Intervals.icu gives each account one key, and regenerating it in Developer Settings cuts off every app that uses the old one, so do that if a device is lost.

### How do you erase everything?

**Erase everything on this device** (on the first screen and in Export & sync) removes the plan, answers, check-ins, automatic backup, and Intervals.icu key. It doesn't touch backup files or downloads you saved, workouts already sent to Intervals.icu, or other websites' data. It's meant for shared and borrowed devices.

### Feedback is public

Feedback posts are public GitHub issues. The app says so next to every feedback link. Security problems go through GitHub's private report form instead (see `SECURITY.md`).

## Glossary

The app explains workout terms in plain words inside every plan (Whole plan → Running words). These are the terms used in this document.

**Phases and structure**

- **Base, build, peak, taper:** the four phases of a plan. Base builds volume with easy running; build adds harder workouts; peak is the most race-specific training; taper cuts volume so you start the race fresh.
- **Volume:** how much you run in a week, in miles or kilometers.
- **Starting floor:** the smallest weekly volume a plan for that distance starts from. Below it, new runners get the run-walk start.
- **Step-up:** an increase in weekly volume after holding a level for a few weeks.
- **Cutback week:** a lighter week every few weeks so your body can absorb the training.
- **Build style:** how fast volume steps up (Steady, Daniels, or Aggressive).
- **Weekday run limit:** the longest a non-long run can be (70, 80, or 90 minutes).
- **Expert mode:** turns off the volume, distance, and time safety caps.

**Runs and workouts**

- **Easy run:** slow enough to talk in full sentences. Most of a plan is easy running.
- **Recovery run:** shorter and slower than easy, the day after a hard session.
- **Long run:** the week's longest run, at easy pace.
- **Medium-long run:** a midweek run longer than other weekday runs but shorter than the long run, used on 5–6 day plans.
- **Dress rehearsal:** a marathon long run that practices race-day fueling, kit, and goal pace.
- **Strides:** about 20 seconds quick and relaxed, with full recovery. Builds leg speed without fatigue.
- **Tempo / threshold:** comfortably hard, about the effort you could hold for an hour. You can say a few words but not hold a conversation.
- **Cruise intervals:** threshold-pace reps with short rests (Daniels).
- **Float:** a recovery at steady pace between reps, instead of stopping.
- **VO2 intervals:** hard reps of about 2–5 minutes, near 5K effort or a bit faster.
- **Fartlek:** unstructured speed play: faster for a minute or two, then easy, repeated.
- **Run-walk:** planned run and walk intervals. A way to build up, and a legitimate way to race.
- **Brick:** a bike session followed straight away by a run (multisport plans).

**Effort, pace, and heart rate**

- **Effort (RPE):** rate of perceived exertion, how hard something feels from 1 to 10.
- **Benchmark:** the recent race or time trial your paces come from.
- **Riegel formula:** a standard way to predict a time at one distance from a time at another.
- **VDOT:** Jack Daniels' fitness score, which maps a race time to training paces.
- **Threshold heart rate (LTHR):** the heart rate you can hold for about an hour of hard running. Heart-rate zones are percentages of it.
- **Goal check:** compares your goal time to your projected race-day range and rates it on track, ambitious, or big stretch.
- **Heat adaptation:** training in warmth so your body copes better with a hot race.
- **Split (rowing):** time to row 500 m at your current speed, like 2:10/500m. Lower is faster.
- **Stroke rate (spm):** rowing strokes per minute.
- **2k + 20:** a rowing target 20 seconds per 500 m slower than your 2,000 m split.
- **UT2, UT1, AT, TR, AN:** rowing training zones, from easy (UT2) to short and fast (AN). See section 8.
- **Damper and drag factor:** the rowing machine lever that sets how heavy each stroke feels, and the monitor's measurement of it. Neither sets how hard the workout is.
- **FTP (cycling):** functional threshold power, roughly the most power you could hold for an hour.
- **Sweet spot (cycling):** just under threshold, about 88–94% of FTP.
- **Durability (cycling):** how much of your power you keep after hours of riding.
- **Openers:** a short ride the day before a race with a few hard efforts.
- **Paul's Law:** a rowing rule of thumb that your 500 m split slows about 5 seconds each time the distance doubles.

---

## References

### Plans and books we drew structure from

- Jack Daniels, *Daniels' Running Formula* — VDOT pace tables, cruise intervals, long-run limits, holding volume before increasing it.
- Luke Humphrey and Keith and Kevin Hanson, *Hansons Marathon Method* — 16-mile long-run cap, six days with three key sessions.
- Hal Higdon's training programs (5K, 10K, half, and marathon; novice to advanced) — beginner structure and volumes.
- Greg McMillan, McMillan Running 5K and 10K plans — volume and long-run prerequisites by level.
- Pete Pfitzinger and Philip Latter, *Faster Road Racing* — 5K to half marathon volumes and medium-long runs.
- Brad Hudson and Matt Fitzgerald, *Run Faster from the 5K to the Marathon* — short-race training structure.
- NHS Couch to 5K and Jeff Galloway's run-walk method — run-walk progressions for new runners.

### Specific numbers

- Long-run guideline: [Canadian Running](https://runningmagazine.ca/?p=99607)
- Hansons method overview: [Marathon Handbook](https://marathonhandbook.com/hansons-marathon-method/); beginner plan volumes: [Final Surge](https://site.finalsurge.com/RPlan/CITYOFOAKS/CITYOAKS/443); long-run rationale: [Athletics Weekly](https://athleticsweekly.com/?p=45900)
- Plan volumes: [Higdon Marathon Novice 1](https://trainingpeaks.com/training-plans/running/marathon/tp-139218/hal-higdon-marathon-novice-1), [Higdon 5K Novice](https://trainingpeaks.com/training-plans/running/5km/tp-15910/hal-higdon-5k-novice), [Higdon 10K Intermediate](https://trainingpeaks.com/training-plans/running/10km/tp-15908/hal-higdon-10k-intermediate), [Higdon 10K Advanced](https://www.trainingpeaks.com/training-plans/running/10km/tp-4372/hal-higdons-10-k-advanced), [McMillan 5K plans](https://www.mcmillanrunning.com/tp_plans/5km), [Pfitzinger 8K–10K excerpt](https://canada.humankinetics.com/blogs/excerpt/training-for-an-8k-or-10k-race)
- Long-run share of weekly volume: [RunnersConnect](https://runnersconnect.net/?p=66988)
- Strength and running economy: [Heavy resistance vs plyometric training, Sports Medicine – Open (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9653533/); [Strength training methods and running economy, Sports Medicine (2024)](https://link.springer.com/article/10.1007/s40279-023-01978-y); [Strength training for distance runners, Sports Medicine (2018)](https://link.springer.com/article/10.1007/s40279-017-0835-7)
- Heat: [How much does heat slow your race pace, Outside](https://www.outsideonline.com/health/running/racing/race-strategy/how-much-does-heat-slow-your-race-pace/); [Heat and running speed, Marathon Handbook](https://marathonhandbook.com/heres-how-much-the-heat-it-affects-your-running-speed/); [Heat acclimation for endurance performance, Sports Medicine](https://pubmed.ncbi.nlm.nih.gov/25380791/)
- Single-run spikes and injury: [Frandsen et al., "How much running is too much?", British Journal of Sports Medicine (2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12421110/)
- Carbohydrate loading and race fueling: ["Nutrition strategies for the marathon: fuel for training and racing," Sports Medicine (2007)](https://pubmed.ncbi.nlm.nih.gov/17465604/); [review of carbohydrate guidelines for endurance athletes, Sports Medicine (2022)](https://link.springer.com/10.1007/s40279-022-01757-1)
- Race-time equivalents: Peter Riegel, "Athletic Records and Human Endurance," *American Scientist* (1981)

### Indoor rowing

- Concept2 training plans: [plan list](https://www.concept2.com/training/plans), [2,000 m 12-week](https://concept2.com/training/plans/2k-erg-test-12-week), [500 m](https://www.concept2.com/training/plans/500m-erg-test), [half marathon](https://www.concept2.com/training/plans/half-marathon-row-training-plan), [marathon](https://www.concept2.com/training/plans/marathon-row-training-plan); 5,000 m plan as published by the [US Marine Corps](https://www.fitness.marines.mil/Portals/211/Docs/PFT_CFT/PFT_CFT%20Standards/Training%20for%205K%20Rowing%20Ergometer%20Test.pdf)
- Pete Plan (beginner 24-week): 3 core sessions a week plus optional ones, steady pieces and intervals like 8 × 500 m and 4 × 1,500 m ([plan file](https://gist.github.com/Nickstr/634a04fe0b4af7050751bb8145cb91d0))
- Training zones: [GB Rowing Team training matrix](https://plus.britishrowing.org/wp-content/uploads/2023/01/GBRowingTeam_TrainingMatrix.pdf)
- Paul's Law: [Concept2 forum explanation and offsets](https://c2forum.com/viewtopic.php?p=80673); [calculator and caveats](https://danwork.blogspot.com/p/pauls-law.html)
- Damper and drag factor: [Concept2, Damper Setting 101](https://concept2.com/training/articles/damper-setting); [Concept2, What damper setting should I use?](https://concept2.com/blog/what-damper-setting-should-i-use)
- Low back pain: [Wilson et al., "Ergometer training volume and previous injury predict back pain in rowing," BJSM (2014)](https://bjsm.bmj.com/content/48/21/1534); [Ng et al., prevalence and incidence in international rowers, BJSM (2015)](https://pubmed.ncbi.nlm.nih.gov/25645115/); [Athy et al., scoping review, IJSPT (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9897042/); [Ze et al., systematic review and meta-analysis, BMC Sports Science, Medicine and Rehabilitation (2025)](https://doaj.org/article/7ee9ecf9850d4490ba8f49c2112eccd7); [rowing biomechanics and back pain, systematic review](https://spiral.imperial.ac.uk/entities/publication/931bb764-59d6-4c80-aad7-684dd8486972)
- Strength for rowers: [British Rowing, strength training for masters rowers](https://plus.britishrowing.org/2025/01/27/strength-training-for-masters-rowers/); [British Rowing, sessions per week for club rowers](https://plus.britishrowing.org/?p=10644); [Rowing Stronger, how often rowers should lift](https://rowingstronger.substack.com/p/faq-how-often-should-rowers-strength)
- Heart rate: [Concept2, heart rate training with your erg](https://www.concept2.com/blog/heart-rate-training-with-your-concept2-erg); [Faster Masters Rowing, UT2, threshold, and VO2 max zones](https://fastermastersrowing.com/masters-rowing-training-basics/); why there's no age formula: [Tanaka, Monahan, and Seals, age-predicted maximal heart rate revisited, JACC (2001)](https://pubmed.ncbi.nlm.nih.gov/11153730/) and [the error of max-HR prediction equations (PMC3935487)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3935487/)
- Talk test: [Persinger et al., consistency of the talk test for exercise prescription, MSSE (2004)](https://paulogentil.com/pdf/Consistency%20of%20the%20talk%20test%20for%20exercise%20prescription.pdf); [the talk test and the ventilatory and lactate thresholds, J Sports Sci (2011)](https://pubmed.ncbi.nlm.nih.gov/21774751/); [the talk test and ventilatory thresholds in well-trained cyclists, JSCR (2013)](https://pubmed.ncbi.nlm.nih.gov/23007491/); [evidence that the talk test can regulate exercise intensity, JSCR (2015)](https://pubmed.ncbi.nlm.nih.gov/25536539/)
- Technique: [Concept2, indoor rowing technique](https://www.concept2.com/training/rowing-technique); [Concept2, common errors](https://www.concept2.com/training/improve-your-rowing-technique); [British Rowing technique](https://www.britishrowing.org/indoor-rowing/go-row-indoor/how-to-indoor-row/british-rowing-technique/); [Inside Indoor, how to indoor row](https://insideindoor.com/how-to/how-to-indoor-row/)
- Rowing and bone: [Concept2, indoor rowing and bone health](https://www.concept2.com.au/files/pdf/us/training/training_indoor_rowing_and_osteoporosis.pdf); [non-weightbearing exercise and lumbar spine density in postmenopausal women](https://pure.psu.edu/en/publications/non-weightbearing-exercise-may-increase-lumbar-spine-bone-mineral/)

### Cycling

- Power zones: [Andrew Coggan, power training levels (TrainingPeaks)](https://www.trainingpeaks.com/learn/articles/power-training-levels/); [Garmin coaching guide, zones as % threshold power and HR](https://www.garmin.com/en-GB/blog/cycling-training-zones-guide/)
- FTP tests: [CTS, 20-minute, 8-minute, and ramp tests](https://trainright.com/ftp-tests-how-to-perform-20-minute-8-minute-and-ramp-tests/); [Kolie Moore, the physiology of FTP and limits of the 20-minute test](https://www.trainingpeaks.com/blog/the-physiology-of-ftp-and-new-testing-protocols/); [Cyclingnews, 95% of 20-minute power](https://www.cyclingnews.com/features/understanding-ftp-and-how-to-perform-your-own-test-indoors)
- Threshold heart rate: [30-minute field test (Active.com)](https://www.active.com/cycling/articles/cyclists-how-to-do-your-own-performance-testing); [Joe Friel's quick guide to setting zones](https://www.trainingpeaks.com/learn/articles/joe-friel-s-quick-guide-to-setting-zones/)
- Spin-bike power: [Slowtwitch forum, Peloton calibration reports](https://forum.slowtwitch.com/t/peloton-calibration/799613)
- Intensity mix: [Rouvy, polarized vs pyramidal vs sweet spot](https://rouvy.com/blog/polarized-training-cycling); [BikeRadar, polarised training for time-crunched cyclists](https://www.bikeradar.com/advice/fitness-and-training/polarised-cycling-training)
- Volume and long rides: [TrainingPeaks, best century plans](https://www.trainingpeaks.com/blog/best-cycling-training-plans-for-centuries-and-grand-fondos/); [Performance Bike, training for your first century](https://performancebike.com/training-for-your-first-century/cp1403); [TrainingPeaks, safe CTL ramp rates](https://www.trainingpeaks.com/blog/track-triathlon-training-trainingpeaks)
- Goal-specific work: [TrainerRoad, 40k TT specialty](https://www.trainerroad.com/blog/specialty-blocks-40k-tt/); [TrainingPeaks, criterium training](https://trainingpeaks.com/blog/youre-training-too-hard-for-criteriums-heres-why); [FasCat, race-specific intervals](https://fascatcoaching.com/tips/race-specific-cycling-intervals); [FasCat, gravel training](https://fascatcoaching.com/tips/gravel-training/); [Rouvy, how to train for gravel](https://rouvy.com/en/blog/how-to-train-for-gravel)
- Bike fit and knee pain: [Bini and Flores-Bini, systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC5973630); [biomechanics and knee injury risk, systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC5717478); [Cycling Weekly, saddle height guide](https://www.cyclingweekly.com/fitness/bike-fit/set-saddle-height-how-to-25379); [BikeRadar, saddle height](https://www.bikeradar.com/advice/fitness-and-training/how-to-get-your-seat-height-right); [Cycling UK, saddle height video](https://www.cyclinguk.org/article/video-guide-how-set-correct-saddle-height)
- Bone: [Olmedillas et al., cycling and bone health, systematic review (BMC Medicine 2012)](https://pubmed.ncbi.nlm.nih.gov/23256921/); [Nichols and Rauh, 7-year changes in masters cyclists (JSCR 2011)](https://pubmed.ncbi.nlm.nih.gov/20581701/)
- Fueling: [University of Utah Health, cycling nutrition](https://healthcare.utah.edu/healthfeed/2026/05/cycling-eating-endurance); [CTS, what to eat on rides of any length](https://trainright.com/what-to-eat-and-drink-during-bike-rides-of-any-length/)

### Masters athletes

- [Joe Friel, *Fast After 50*, on 9-day and 7-day microcycles](https://www.goodreads.com/author_blog_posts/5157824-aging-other-base-period-training-and-microcycles); [Friel's Fast After 50 plans (16 days of training, then 3–4 days of recovery)](https://www.trainingpeaks.com/training-plans/triathlon/half-ironman/tp-132767/half-distance-triathlon-build-peak-plan-fast-after-50-9-day-weeks-13hpw-bike-pow)
- [Uphill Athlete, the 5+2 framework for masters athletes](https://uphillathlete.com/?p=109191); [Uphill Athlete, Fast After 50 and the aerobic base](https://uphillathlete.com/?p=108933)
- [Borges et al., age-related changes in performance and recovery in masters athletes, J Aging Phys Act (2016)](https://researchcommons.waikato.ac.nz/entities/publication/43c52ed0-3e7e-4f32-98fa-ccd16580054b)
- [Doering et al., post-exercise protein for masters endurance athletes, IJSNEM (2016)](https://pubmed.ncbi.nlm.nih.gov/26402439/)
- [Suominen et al., strength and sprint training counteracts bone aging, 10-year follow-up, JBMR Plus (2021)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8260815/)
- [McKean et al., musculoskeletal injury in masters runners, Clin J Sport Med (2006)](https://pubmed.ncbi.nlm.nih.gov/16603885/)

### Cross-sport swaps

- [cycling vs running training for running fitness and performance, systematic review and meta-analysis, Frontiers in Sports and Active Living (2026)](https://www.frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2026.1843803/full)
- [Mutton et al., run vs combined cycle/run training on VO2 max and running performance, MSSE (1993)](https://coachsci.sdsu.edu/csa/vol11/mutton.htm)
- [transfer of training effects between cycling, running, and swimming, Sports Med (1994)](https://pubmed.ncbi.nlm.nih.gov/7871294/)
- How much time to ride in place of a run: [Rouvy, does cycling help with running](https://rouvy.com/blog/does-cycling-help-with-running); limits of the research: [Roadman Cycling, can cycling replace a long run](https://roadmancycling.com/blog/cycling-replace-long-run-marathon)

### Data privacy

- [OWASP, Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html): escape outside text before putting it in a page.
- [OWASP, File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html): limit file size and type, and treat file contents as untrusted.
- [OWASP, HTML5 Security Cheat Sheet: local storage](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html#local-storage): treat saved data as untrusted, and don't share an origin's storage carelessly.
- [MDN, Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP), including setting it with a `<meta>` tag and allowing an inline script by its hash.
- [Intervals.icu forum, API access](https://forum.intervals.icu/t/api-access-to-intervals-icu/609): the key is created, cleared, and regenerated in Settings, Developer Settings.
- [GitHub Docs, Security hardening for GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions): pin actions to a full commit SHA and give workflows the least permissions they need.

### Duathlon

- [220 Triathlon, free 8-week duathlon training plan](https://www.220triathlon.com/training/training-plans/free-8-week-duathlon-training-plan) and [the plan PDF](https://www.220triathlon.com/wp-content/uploads/sites/4/2025/08/220_Trainingplan_18_8WeekDuathlon.pdf)
- [220 Triathlon, how to train for a duathlon: sample week and first-run pacing](https://220triathlon.com/?p=6083); [12-step guide to mastering duathlon](https://www.220triathlon.com/training/12-step-guide-to-mastering-duathlon/)
- Session counts, hours, and entry requirements from published plan descriptions: [beginner sprint duathlon (3 bike, 4 run including bricks, 2 rest days; ride 40–50 and run 30–40 minutes to start)](https://www.trainingpeaks.com/training-plans/other/duathlon/tp-580079/beginner-sprint-duathlon-22-week-plan-free-coach-email-access-hr-based-reusable-with-sc); [intermediate standard duathlon (3 rides, 3 runs, a day off; ride an hour to start)](https://www.trainingpeaks.com/training-plans/other/duathlon/tp-155268/myprocoach-intermediate-duathlon-10-40-5km-5-8-hrs-wk-free-email-access-to-coach); [advanced standard duathlon (a year of racing, 6–8 weeks of consistent training)](https://www.trainingpeaks.com/training-plans/other/duathlon/tp-636/duathlon-10k-40k-5k-intermediate-plan-8-10-hrs-wk); [beginner standard duathlon (3–4 rides and 3–4 runs a week)](https://www.trainingpeaks.com/training-plans/other/duathlon/tp-396395/beginner-8-weeks-duathlon-standard-3-6-hours-per-week)
- Bricks: [USA Triathlon, bike-run brick training](https://usatriathlon.org/member-resources/bike-run-brick-training); [TrainingPeaks, using brick workouts](https://trainingpeaks.com/blog/using-brick-workouts-in-triathlon-training)

### Triathlon

- Plans: [Lance Watson, 8-week sprint triathlon plan for beginners, Triathlete](https://www.triathlete.com/training/getting-started/8-week-sprint-triathlon-training-plan-beginners); [Taren Gesell, a beginner's sprint triathlon training plan, Active.com](https://www.active.com/triathlon/articles/a-beginners-sprint-triathlon-training-plan); [Gale Bernhardt, 12-week swim plan for Olympic-distance triathlons](https://www.active.com/triathlon/articles/12-week-swim-workout-plan-for-olympic-distance-triathlons-881389) and [for sprint triathlons](https://www.active.com/swimming/articles/12-week-swim-workout-plan-for-sprint-triathlons); [Bernhardt, how to jump from sprint to Olympic](https://www.active.com/triathlon/articles/how-to-jump-from-sprint-to-olympic-distance-triathlons); [220 Triathlon, free beginner plans](https://www.220triathlon.com/training/training-plans/training-plan-for-triathlon-beginners), [3-month Olympic plan](https://www.220triathlon.com/wp-content/uploads/sites/4/2025/08/220_Trainingplan_02_3MonthOlympic.pdf), and [6-month Olympic plan for beginners](https://www.220triathlon.com/training/training-plans/free-six-month-olympic-distance-triathlon-training-plan-for-beginners); [BeginnerTriathlete.com plans](https://beginnertriathlete.com/mobile/trainingplans-list.html)
- Paid plans, public descriptions only: [Bernhardt, beginner sprint](https://trainingpeaks.com/training-plans/triathlon/sprint/tp-74/triathlon-sprint-triathlon-race-plan-beginner-2-5-to-3-75-hrs-wk) and [beginner Olympic](https://www.trainingpeaks.com/training-plans/triathlon/olympic/tp-80/triathlon-olympic-triathlon-race-plan-beginner-2-75-to-7-0-hrs-wk); [USA Triathlon, beginner sprint](https://trainingpeaks.com/training-plans/triathlon/sprint/tp-51412/usa-triathlon-sprint-distance-beginner-12-week-plan) and [beginner Olympic](https://www.trainingpeaks.com/training-plans/triathlon/olympic/tp-51411/usat-olympic-distance-beginner-12-week-plan); [Thrive Triathlon, my first Olympic](https://www.trainingpeaks.com/training-plans/triathlon/olympic/tp-696852/my-first-olympic-triathlon-16-week-beginner-plan-about-6-hours-a-week-strength-i)
- Swim training: [Marty Gaal, how often should I be swimming, USA Triathlon](https://www.usatriathlon.org/articles/training-tips/how-often-should-i-be-swimming); [training for a sprint triathlon: swimming tips, USA Triathlon](https://www.usatriathlon.org/articles/training-tips/training-for-a-sprint-triathlon-swimming-tips-to-get-you-race-ready); [refining your swim stroke, USA Triathlon](https://www.usatriathlon.org/training-tips/refining-your-swim-stroke); [open-water training for triathletes, USA Triathlon](https://www.usatriathlon.org/articles/training-tips/the-what-why-and-how-of-open-water-swimming-training-for-triathletes); [novice swim training for triathletes, U.S. Masters Swimming](https://www.usms.org/fitness-and-training/triathlon/triathlon-guide/-/media/USMS/PDFs/eBooks/Novice%20Swim%20Training%20for%20Triathletes); [a beginner's guide to swim training and zones, TrainingPeaks](https://www.trainingpeaks.com/blog/a-beginners-guide-to-swim-training/)
- Safety: [Harris et al., death and cardiac arrest in U.S. triathlon participants, 1985–2016 (summary)](https://www.healio.com/news/cardiology/20170918/death-cardiac-arrest-not-rare-during-triathlons); [USA Triathlon fatality incidents study (2012)](https://law.marquette.edu/assets/sports-law/pdf/USATFinalReport_24OCT12.pdf); [Moon et al., deaths in triathletes and immersion pulmonary oedema](https://pmc.ncbi.nlm.nih.gov/articles/PMC5117085); [U.S. Masters Swimming, open-water safety tips](https://www.usms.org/fitness-and-training/articles-and-videos/articles/safety-tips-for-open-water-swimming); [USA Triathlon, feel good about open-water swimming](https://usatriathlon.org/articles/training-tips/feel-good-about-open-water-swimming); [Royal Life Saving Society UK, safer open-water swimming](https://www.rlss.org.uk/top-tips-for-safer-open-water-swimming)
- CSS: [TrainingPeaks, how to use Critical Swim Speed](https://trainingpeaks.com/blog/how-to-use-critical-swim-speed-training) (test and CSS sets); [220 Triathlon, how to set your swim training benchmark](https://www.220triathlon.com/training/swim-training/how-to-set-your-swim-training-benchmark) (test and progression); [Scott, Burden, and Dekerle, stroke-specific swimming critical speed testing, J Hum Kinet (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10875687/) (200 m and 400 m critical speed, its reliability, and its tendency to run fast); [Topend Sports, critical swim speed](https://www.topendsports.com/testing/tests/critical-swim-speed.htm) (Wakayoshi et al. 1992 and retesting every 4–8 weeks)
- Wetsuits and distances: [USA Triathlon wetsuit rules](https://help.usatriathlon.org/can-i-wear-a-wet-suit-for-the-swim); [World Triathlon competition rules 2024](https://www.triathlon.org/uploads/docs/World-Triathlon_Competition-Rules_2024_20240416.pdf)
- Shoulders: [Schorn et al., shoulder injuries in amateur triathletes, PLoS ONE (2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5983428/); [Feijen et al., swim volume and shoulder pain, J Athl Train (2020)](https://pubmed.ncbi.nlm.nih.gov/31935141/)
- Learning to swim: [U.S. Masters Swimming, learn to swim](https://www.usms.org/learntoswim) and [find an adult instructor](https://www.usms.org/alts/altsinstrsearch.php)
