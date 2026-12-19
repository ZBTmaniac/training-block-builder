"""Training Block Builder test suite.

Builds thousands of plans in a real browser (Playwright + Chromium) and checks them.

  python tests/run_tests.py            run everything
  python tests/run_tests.py --update   accept today's plans as the new baseline (after an intended change)

After editing index.html, run python tests/csp.py --fix so the page's security policy allows the new script.

Three kinds of checks:
  1. Rules that must always hold (no crashes, no "undefined" in text, race on race day,
     watch files that a real FIT parser can read, the main flows click through).
  2. A baseline of every sampled plan. Any change to a plan shows up as a difference, so
     changes to one sport can't quietly change another. If the change was intended, rerun
     with --update and commit tests/baseline.json.
  3. Hostile input (tests/hostile.py): uploads, backups, share links, and Intervals.icu replies
     built to inject HTML, plus oversized files and the privacy buttons.
"""
import asyncio, base64, functools, http.server, io, json, os, sys, threading
from playwright.async_api import async_playwright
import csp, hostile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
BASELINE = os.path.join(HERE, 'baseline.json')
UPDATE = '--update' in sys.argv
FIXED_NOW = '2026-12-01T12:00:00'   # plans and "today" never depend on the real date

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def serve():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}/index.html'

with open(os.path.join(HERE, 'sweep.js')) as f: SWEEP_JS = f.read()

failures = []
def fail(msg): failures.append(msg); print('  FAIL', msg)

async def fresh(browser, url):
    pg = await browser.new_page(viewport={'width': 390, 'height': 844})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    # the content security policy must never block the app itself
    pg.on('console', lambda m: errs.append(m.text) if 'Content Security Policy' in m.text and 'example.com' not in m.text else None)
    await pg.clock.install(time=FIXED_NOW)
    await pg.goto(url); await pg.evaluate('localStorage.clear()'); await pg.reload()
    pg.set_default_timeout(900000)
    return pg, errs

async def sweep(browser, url):
    print('Plan sweep (running, rowing, cycling, duathlon, triathlon)')
    pg, errs = await fresh(browser, url)
    r = await pg.evaluate(SWEEP_JS)
    for sport, n in r['counts'].items(): print(f'  {sport}: {n} plans')
    for k, v in r['issues'].items(): fail(f'{k} ({v}): ' + ' | '.join(r['ex'][k]))
    import fitparse
    bad = 0
    for sport, files in r['fits'].items():
        want = {'run': 'running', 'row': 'rowing', 'bike': 'cycling', 'du_run': 'running', 'du_bike': 'cycling', 'tri_run': 'running', 'tri_bike': 'cycling'}[sport]
        for b64 in files:
            try:
                ff = fitparse.FitFile(io.BytesIO(base64.b64decode(b64)))
                sp = [m.get_value('sport') for m in ff.get_messages('workout')]
                list(ff.get_messages('workout_step'))
                if sp != [want]: bad += 1
            except Exception: bad += 1
        print(f'  {sport}: {len(files)} watch files parsed')
    if bad: fail(f'{bad} watch files failed to parse or had the wrong sport')
    if errs: fail('page errors: ' + ' | '.join(errs[:3]))
    await pg.close()
    return r['hashes']

FLOWS = {
 'run': [('click', '[data-name="distance"][data-val="Half"]'), ('click', '#next'),
         ('click', '[data-name="experience"][data-val="some"]'), ('fill', '[data-field="volume"]', '20'), ('click', '#next'),
         ('click', '[data-name="timeline"][data-val="length"]'), ('select', '[data-field="weeks"]', '12'), ('click', '#next'),
         ('click', '[data-name="benchKind"][data-val="none"]'), ('click', '#next'),
         ('click', '[data-name="days"][data-val="5"]'), ('click', '#next'),
         ('click', '[data-name="strength"][data-val="2"]'), ('click', '[data-name="equipment"][data-val="db"]'), ('click', '#next'), ('click', '#next')],
 'row': [('click', '[data-name="sport"][data-val="row"]'), ('click', '[data-name="distance"][data-val="R5k"]'), ('click', '#next'),
         ('click', '[data-name="rowExp"][data-val="some"]'), ('fill', '[data-field="rowVolume"]', '90'), ('click', '[data-name="rowBack"][data-val="yes"]'), ('click', '#next'),
         ('click', '[data-name="timeline"][data-val="length"]'), ('select', '[data-field="weeks"]', '12'), ('click', '#next'),
         ('select', '[data-field="rowBenchDist"]', '2,000 m'), ('fill', '[data-time="rowBenchTime"][data-part="m"]', '8'), ('fill', '[data-time="rowBenchTime"][data-part="s"]', '40'), ('click', '#next'),
         ('click', '[data-name="days"][data-val="4"]'), ('click', '#next'),
         ('click', '[data-name="strength"][data-val="2"]'), ('click', '[data-name="equipment"][data-val="db"]'), ('click', '#next'), ('click', '#next')],
 'du': [('click', '[data-name="sport"][data-val="multi"]'), ('click', '[data-name="distance"][data-val="DSprint"]'), ('click', '#next'),
        ('click', '[data-name="duExp"][data-val="new"]'), ('click', '[data-name="duCan"][data-val="yes"]'), ('fill', '[data-field="duVolume"]', '3'), ('click', '#next'),
        ('click', '[data-name="timeline"][data-val="length"]'), ('select', '[data-field="weeks"]', '12'), ('click', '#next'),
        ('click', '[data-name="benchKind"][data-val="none"]'), ('click', '[data-name="bikeGear"][data-val="feel"]'), ('click', '#next'),
        ('click', '[data-name="days"][data-val="5"]'), ('click', '#next'),
        ('click', '[data-name="strength"][data-val="1"]'), ('click', '[data-name="equipment"][data-val="bw"]'), ('click', '#next'), ('click', '#next')],
 'tri': [('click', '[data-name="sport"][data-val="multi"]'), ('click', '[data-name="multiType"][data-val="tri"]'), ('click', '[data-name="distance"][data-val="TOly"]'), ('click', '#next'),
         ('click', '[data-name="duExp"][data-val="some"]'), ('click', '[data-name="triPool"][data-val="25y"]'), ('click', '[data-name="triSwimCan"][data-val="no"]'),
         ('fill', '[data-field="triSwimDist"]', '300'), ('click', '[data-name="triCoach"][data-val="no"]'), ('click', '[data-name="triOpen"][data-val="open"]'), ('click', '[data-name="triOpenDone"][data-val="no"]'),
         ('click', '[data-name="triCan"][data-val="yes"]'), ('fill', '[data-field="duVolume"]', '5'), ('click', '#next'),
         ('click', '[data-name="timeline"][data-val="length"]'), ('select', '[data-field="weeks"]', '16'), ('click', '#next'),
         ('click', '[data-name="benchKind"][data-val="none"]'), ('click', '[data-name="bikeGear"][data-val="trainer"]'), ('fill', '[data-field="bikeFtpVal"]', '210'), ('click', '#next'),
         ('click', '[data-name="days"][data-val="6"]'), ('click', '#next'),
         ('click', '[data-name="strength"][data-val="1"]'), ('click', '[data-name="equipment"][data-val="bw"]'), ('click', '#next'), ('click', '#next')],
 # under 100 without stopping: confirm on the setup screen, then again on its own page, before the plan is built
 'tri-under-100': [('click', '[data-name="sport"][data-val="multi"]'), ('click', '[data-name="multiType"][data-val="tri"]'), ('click', '[data-name="distance"][data-val="TSprint"]'), ('click', '#next'),
         ('click', '[data-name="duExp"][data-val="new"]'), ('click', '[data-name="triPool"][data-val="25m"]'), ('click', '[data-name="triSwimCan"][data-val="no"]'),
         ('fill', '[data-field="triSwimDist"]', '25'), ('click', '[data-name="triCoach"][data-val="no"]'), ('click', '[data-name="triOpen"][data-val="pool"]'),
         ('click', '[data-name="triCan"][data-val="yes"]'), ('fill', '[data-field="duVolume"]', '1'), ('click', '#next'), ('expect_err', 'Confirm you want'),
         ('click', '[data-name="triSwimOk"][data-val="yes"]'), ('click', '#next'),
         ('click', '[data-name="timeline"][data-val="length"]'), ('select', '[data-field="weeks"]', '12'), ('click', '#next'),
         ('click', '[data-name="benchKind"][data-val="none"]'), ('click', '[data-name="bikeGear"][data-val="feel"]'), ('click', '#next'),
         ('click', '[data-name="days"][data-val="5"]'), ('click', '#next'),
         ('click', '[data-name="strength"][data-val="0"]'), ('click', '#next'), ('click', '#next'),
         ('expect_text', 'Before you start swimming'), ('click', '#ackbox'), ('click', '#next')],
 'du-below-minimum': [('click', '[data-name="sport"][data-val="multi"]'), ('click', '[data-name="distance"][data-val="DSprint"]'), ('click', '#next'),
        ('click', '[data-name="duExp"][data-val="new"]'), ('click', '[data-name="duCan"][data-val="no"]'), ('fill', '[data-field="duVolume"]', '1'), ('click', '#next'),
        ('click', '[data-name="timeline"][data-val="length"]'), ('select', '[data-field="weeks"]', '12'), ('click', '#next'),
        ('click', '[data-name="benchKind"][data-val="none"]'), ('click', '[data-name="bikeGear"][data-val="feel"]'), ('click', '#next'),
        ('click', '[data-name="days"][data-val="5"]'), ('click', '#next'),
        ('click', '[data-name="strength"][data-val="0"]'), ('click', '#next'), ('click', '#next')],
 'bike': [('click', '[data-name="sport"][data-val="bike"]'), ('click', '[data-name="distance"][data-val="BGravel"]'), ('click', '[data-name="bikeEventHrs"][data-val="5"]'), ('click', '#next'),
          ('click', '[data-name="bikeExp"][data-val="some"]'), ('fill', '[data-field="bikeVolume"]', '4'), ('fill', '[data-field="bikeLong"]', '2'), ('click', '#next'),
          ('click', '[data-name="timeline"][data-val="length"]'), ('select', '[data-field="weeks"]', '12'), ('click', '#next'),
          ('click', '[data-name="bikeGear"][data-val="trainer"]'), ('select', '[data-field="bikeFtpSrc"]', 't20'), ('fill', '[data-field="bikeFtpVal"]', '240'), ('click', '#next'),
          ('click', '[data-name="days"][data-val="5"]'), ('click', '#next'),
          ('click', '[data-name="strength"][data-val="2"]'), ('click', '[data-name="equipment"][data-val="db"]'), ('click', '#next'), ('click', '#next')],
}

async def flows(browser, url):
    print('Click-through flows on a phone-sized screen')
    for sport, steps in FLOWS.items():
        pg, errs = await fresh(browser, url)
        pg.set_default_timeout(5000)
        try:
            for st in steps:
                if st[0] == 'click': await pg.click(st[1])
                elif st[0] == 'fill': await pg.fill(st[1], st[2])
                elif st[0] == 'select': await pg.select_option(st[1], st[2])
                elif st[0] == 'expect_err':
                    t = await pg.text_content('#err')
                    if st[1] not in (t or ''): fail(f'{sport}: expected the message "{st[1]}", got "{t}"')
                elif st[0] == 'expect_text':
                    if st[1] not in (await pg.text_content('#screen') or ''): fail(f'{sport}: expected the page "{st[1]}"')
            await pg.wait_for_selector('details.day', timeout=5000)
            # every tab renders, the first workout opens in the big-print view, and it closes again
            for tab in ['plan', 'take', 'week']: await pg.evaluate(f"setTab('{tab}')")
            i = await pg.evaluate("P.weeks[0].days.findIndex(d => d.struct && d.struct.length)")
            await pg.evaluate(f"document.getElementById('d{i}').open = true")
            await pg.click(f'[data-follow="{i}"]'); await pg.click('[data-f="next"]'); await pg.click('[data-f="close"]')
            if await pg.is_visible('#follow'): fail(f'{sport}: big-print view did not close')
            # the page fits the phone width
            w = await pg.evaluate('document.documentElement.scrollWidth')
            if w > 392: fail(f'{sport}: page is {w}px wide on a 390px screen')
            print(f'  {sport}: ok')
        except Exception as e:
            fail(f'{sport} flow: {e}'.split('\n')[0])
        if errs: fail(f'{sport} flow page errors: ' + ' | '.join(errs[:3]))
        await pg.close()

RACE_WEEKS_JS = """() => {
  // Setup's "That's an N-week plan", the review screen, and the built plan must agree on N,
  // whatever weekday the plan starts on and however many days are left over before race day.
  const bad = [];
  const SETUPS = {
    run: {sport: 'run', units: 'mi', distance: 'Half', experience: 'some', volume: '20', days: 4, benchKind: 'race', benchDist: '5K',
      benchTime: {h: '', m: '24', s: '00'}, goalTime: {h: '', m: '', s: ''}, lthr: '170', canRun: ''},
    row: {sport: 'row', distance: 'R5k', rowExp: 'some', rowVolume: '120', rowBack: 'no', days: 4, rowBenchKind: 'race', rowBenchDist: '2,000 m',
      rowBenchTime: {h: '', m: '8', s: '30'}},
    bike: {sport: 'bike', distance: 'BGravel', bikeExp: 'some', bikeVolume: '5', bikeLong: '2', days: 4, bikeGear: 'trainer', bikeFtpSrc: 'known',
      bikeFtpVal: '230', bikeLthr: '', bikeEventHrs: 5},
    du: {sport: 'multi', multiType: 'du', distance: 'DSprint', duExp: 'some', duCan: 'yes', duVolume: '5', duLong: '1.5', days: 5, units: 'mi',
      bikeGear: 'trainer', bikeFtpSrc: 'known', bikeFtpVal: '220', bikeLthr: '', benchKind: 'race', benchDist: '5K', benchTime: {h: '', m: '24', s: '00'},
      goalTime: {h: '', m: '', s: ''}, lthr: ''},
    tri: {sport: 'multi', multiType: 'tri', distance: 'TOly', duExp: 'some', duVolume: '5', duLong: '1.5', days: 6, units: 'mi', triPool: '25m', triSwimCan: 'no',
      triSwimDist: '500', triCoach: 'no', triOpen: 'open', triOpenDone: 'no', triCan: 'yes', bikeGear: 'trainer', bikeFtpSrc: 'known', bikeFtpVal: '220', bikeLthr: '',
      benchKind: 'none', benchDist: '5K', benchTime: {h: '', m: '', s: ''}, goalTime: {h: '', m: '', s: ''}, lthr: ''},
  };
  for (const sport in SETUPS){
    for (const start of ['2026-12-14', '2026-12-16', '2026-12-20'])
    for (const days of [27, 55, 77, 83, 84, 85, 90, 97]){
      for (const k in A) delete A[k];
      Object.assign(A, JSON.parse(JSON.stringify(DEFAULTS)), JSON.parse(JSON.stringify(SETUPS[sport])), {startDate: start, timeline: 'race',
        raceDate: iso(addDays(parseDate(start), days)), longDay: 'Sat', qualityDay: 'Tue', strength: 2, equipment: 'db',
        built: true, glossaryOk: true, checkins: [], swaps: [], eased: []});
      const tag = `${sport} ${start} +${days}d`;
      let n;
      try { n = applyEdits(buildPlanAll()).weeks.length; } catch (e){ bad.push(`${tag}: plan threw ${e.message}`); continue; }
      const note = (timelineNote().match(/That's a (\\d+)-week plan/) || [])[1];
      const review = (JSON.stringify(reviewRows()).match(/\\((\\d+) wks\\)/) || [])[1];
      if (+note !== n || +review !== n) bad.push(`${tag}: setup says ${note}, review says ${review}, plan has ${n}`);
    }
  }
  return bad;
}"""

FIRST_SCREEN_JS = """() => {
  // The sport is a compact switch, numbered 1, and the goal cards sit below a divider under their own numbered heading,
  // so the two groups don't read as one list. Multisport's race type joins the sport switch, never the goal cards.
  const bad = [], scr = document.getElementById('screen');
  for (const [sp, mt] of [['run'], ['bike'], ['row'], ['multi', 'du'], ['multi', 'tri']]){
    scr.querySelector(`[data-name="sport"][data-val="${sp}"]`).click();
    if (mt) scr.querySelector(`[data-name="multiType"][data-val="${mt}"]`).click();
    const tag = mt || sp, sport = scr.querySelector('[data-name="sport"]').closest('section'), goal = scr.querySelector('[data-name="distance"]').closest('section');
    if (!sport || !goal || sport === goal) bad.push(`${tag}: sport and goal are not separate sections`);
    else {
      if (!/Which sport\\?/.test(sport.querySelector('h3').textContent)) bad.push(`${tag}: no "Which sport?" heading`);
      if (!/^2Which /.test(goal.querySelector('h3').textContent)) bad.push(`${tag}: goal heading is "${goal.querySelector('h3').textContent}"`);
      if (!sport.querySelector('.choices.seg [data-name="sport"]')) bad.push(`${tag}: sport is not a switch`);
      if (goal.querySelector('.choices.seg')) bad.push(`${tag}: goal cards look like the sport switch`);
      if (mt && !sport.querySelector('[data-name="multiType"]')) bad.push(`${tag}: race type is not with the sport`);
      if (!(sport.nextElementSibling && sport.nextElementSibling.matches('hr.split'))) bad.push(`${tag}: no divider between sport and goal`);
    }
    if (document.documentElement.scrollWidth > 392) bad.push(`${tag}: page is ${document.documentElement.scrollWidth}px wide`);
  }
  return bad;
}"""

async def first_screen(browser, url):
    print('First screen keeps sport and goal apart')
    pg, errs = await fresh(browser, url)
    bad = await pg.evaluate(FIRST_SCREEN_JS)
    for b in bad[:5]: fail(f'first screen: {b}')
    if not bad: print('  ok')
    if errs: fail('first screen page errors: ' + ' | '.join(errs[:3]))
    await pg.close()

async def race_weeks(browser, url):
    print('Race-date plan length matches setup')
    pg, errs = await fresh(browser, url)
    bad = await pg.evaluate(RACE_WEEKS_JS)
    for b in bad[:5]: fail(f'race weeks: {b}')
    if not bad: print('  ok')
    if errs: fail('race weeks page errors: ' + ' | '.join(errs[:3]))
    await pg.close()

def compare(hashes):
    print('Baseline comparison')
    if UPDATE or not os.path.exists(BASELINE):
        with open(BASELINE, 'w') as f: json.dump(hashes, f, indent=0, sort_keys=True)
        print(f'  baseline written ({len(hashes)} plans)'); return
    with open(BASELINE) as f: base = json.load(f)
    changed = [k for k in hashes if k in base and base[k] != hashes[k]]
    added = [k for k in hashes if k not in base]; gone = [k for k in base if k not in hashes]
    by = {}
    for k in changed: by.setdefault(k.split(' ')[0], []).append(k)
    for sport, ks in by.items(): fail(f'{len(ks)} {sport} plans changed, e.g. ' + ' | '.join(ks[:3]))
    if added or gone: fail(f'sampled plans differ from the baseline: {len(added)} new, {len(gone)} missing')
    if not changed and not added and not gone: print(f'  {len(hashes)} plans match')
    else: print('  If these changes were intended, run: python tests/run_tests.py --update')

async def main():
    print('Content security policy')
    err = csp.check()
    if err: fail(err)
    else: print('  matches the script')
    url = serve()
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        hashes = await sweep(browser, url)
        await flows(browser, url)
        await first_screen(browser, url)
        await race_weeks(browser, url)
        await hostile.run(browser, url, fresh, fail)
        await browser.close()
    compare(hashes)
    print(f'\n{len(failures)} failure(s)' if failures else '\nAll checks passed')
    sys.exit(1 if failures else 0)

asyncio.run(main())
