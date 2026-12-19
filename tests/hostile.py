"""Hostile-input checks: everything that reaches the page from outside.

Outside input means uploaded files and pasted tables, restored backups, shared setup links, and
Intervals.icu responses. Each check feeds in text built to break out of the page's HTML, and then
looks for any element it managed to create. It also checks that bad or oversized files get a clear
message, that the privacy buttons erase what they say, and that the content security policy blocks
other sites. run_tests.py calls run(); it isn't meant to be run on its own.
"""
import io, json, zipfile

# Breaks out of text, double-quoted attributes, and single-quoted attributes. Any element carrying
# data-pwn in the page means the text was put in as HTML instead of being escaped.
PWN = '"><img src=x data-pwn=1>\'<b data-pwn=2>'
FOUND = "() => [...document.querySelectorAll('[data-pwn]')].map(e => e.tagName + ' in #' + ((e.closest('[id]') || {}).id || '?'))"
CSVQ = PWN.replace('"', '""')

# Opens every tab, every day, the print view, and every setup screen, collecting anything injected.
TOUR = r"""() => {
  const out = new Set(), errs = [];
  const look = where => document.querySelectorAll('[data-pwn]').forEach(e => out.add(where + ': ' + e.tagName + ' in #' + ((e.closest('[id]') || {}).id || '?')));
  const step = (where, f) => { try { f(); look(where); } catch(e){ errs.push(where + ': ' + e.message); } };
  if (A.built){
    step('plan', () => showPlan());
    for (const t of ['week', 'plan', 'take']) step(t, () => { setTab(t); document.querySelectorAll('details').forEach(d => d.open = true); });
    for (let w = 1; w < Math.min(P.N, 3); w++) step('week ' + (w + 1), () => { wk = w; drawPlan(); document.querySelectorAll('details').forEach(d => d.open = true); });
    step('print', () => { const p = window.print; window.print = () => {}; try { exportPDF(); } finally { window.print = p; } });
  }
  return {found: [...out], errs};
}"""

SCREENS_TOUR = r"""() => {
  const out = new Set(), errs = [];
  $('plan').hidden = true; $('quiz').hidden = false;
  for (idx = 0; idx < SCREENS.length; idx++){
    try { render(); document.querySelectorAll('[data-pwn]').forEach(e => out.add('screen ' + idx + ': ' + e.tagName)); }
    catch(e){ errs.push('screen ' + idx + ': ' + e.message); }
  }
  idx = 0;
  return {found: [...out], errs};
}"""

BUILT = {'run': dict(distance='Half', experience='some', volume='20', benchKind='none'),
         'row': dict(distance='R5k', rowExp='some', rowVolume='90', rowBack='yes'),
         'bike': dict(distance='BGravel', bikeExp='some', bikeVolume='4', bikeLong='2', bikeEventHrs=5, bikeGear='trainer', bikeFtpSrc='t20', bikeFtpVal='240'),
         'multi': dict(distance='DSprint', duExp='new', duCan='yes', duVolume='3', bikeGear='feel', benchKind='none')}
COMMON = dict(timeline='length', weeks=12, startDate='2026-11-30', days=5, strength=2, equipment='db', built=True)

def hostile_answers(base_date):
    """One hostile value for every saved answer, shaped like the real thing where it has a shape."""
    shaped = {
        'checkins': [{'date': base_date, 'label': PWN, 'effect': PWN, 't5k': PWN, 'ftp': PWN, 'lthr': PWN, 'p2': PWN}],
        'away': [[PWN, PWN]], 'swaps': [[PWN, PWN]], 'eased': [PWN], 'xsport': {PWN: PWN, base_date: PWN}, 'rwRepeats': [PWN],
        'raceResult': {'secs': PWN, 'date': PWN}, 'benchTime': {'h': PWN, 'm': PWN, 's': PWN}, 'goalTime': {'h': PWN, 'm': PWN, 's': PWN},
        'rowBenchTime': {'h': PWN, 'm': PWN, 's': PWN}, 'weeks': PWN, 'custom': {'sessions': [{'title': PWN, 'sport': PWN, 'week': PWN}]},
    }
    return shaped

def upload_plan_csv():
    head = 'Week,Day,Sport,Type,Title,Details,Distance,Duration,Intensity,Workout\n'
    rows = [f'1,Mon,Run,Easy,"{CSVQ}","{CSVQ} | {CSVQ}",5,40,Easy,"{CSVQ}"',
            f'"{CSVQ}",Tue,"{CSVQ}","{CSVQ}","{CSVQ}","{CSVQ}","{CSVQ}","{CSVQ}","{CSVQ}","{CSVQ}"',
            f'2,"{CSVQ}",Run,Easy,a,b,1,1,Easy,',
            f'2,Wed,"{CSVQ}","{CSVQ}","{CSVQ}","{CSVQ}","{CSVQ}","{CSVQ}","{CSVQ}",',
            f'2,Thu,Strength,,"{CSVQ}",,,30,Moderate,']
    strength = 'Week,Session,Exercise,Sets,Load,Notes\n' + f'1,"{CSVQ}","{CSVQ}","{CSVQ}","{CSVQ}","{CSVQ}"\n'
    return (head + '\n'.join(rows) + '\n').encode(), strength

def grid_csv():
    return ('Week,Mon,Tue,Wed,Thu,Fri,Sat,Sun\n' + '\n'.join(
        f'{w},"{CSVQ} 5 miles","Optional run {CSVQ}",Rest,3 miles {CSVQ},Rest,10 miles,Rest' for w in (1, 2))).encode()

def xlsx_with(entries):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, data in entries.items(): z.writestr(name, data)
    return buf.getvalue()

def hostile_xlsx():
    wb = '<?xml version="1.0"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="' + PWN.replace('&', '&amp;').replace('<', '&lt;').replace('"', '&quot;') + '" r:id="rId1"/></sheets></workbook>'
    rels = '<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Target="worksheets/sheet1.xml"/></Relationships>'
    x = PWN.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    cells = lambda vals, r: ''.join(f'<c r="{chr(65 + i)}{r}" t="inlineStr"><is><t>{v}</t></is></c>' for i, v in enumerate(vals))
    sheet = ('<?xml version="1.0"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>'
             + f'<row r="1">{cells(["Week", "Day", "Sport", "Type", "Title", "Details"], 1)}</row>'
             + f'<row r="2">{cells(["1", "Mon", "Run", "Easy", x, x], 2)}</row>'
             + f'<row r="3">{cells([x, "Tue", x, x, x, x], 3)}</row>'
             + '</sheetData></worksheet>')
    return xlsx_with({'xl/workbook.xml': wb, 'xl/_rels/workbook.xml.rels': rels, 'xl/worksheets/sheet1.xml': sheet})

async def upload(pg, name, data, mime='text/csv'):
    await pg.evaluate("showQuiz('upload')")
    await pg.set_input_files('input[type=file]', files=[{'name': name, 'mimeType': mime, 'buffer': data}])
    await pg.wait_for_function("() => !UPF.busy", timeout=20000)

async def run(browser, url, fresh, fail):
    print('Hostile input (uploads, backups, share links, Intervals.icu) and privacy controls')
    violations = []

    async def page():
        pg, errs = await fresh(browser, url)
        pg.set_default_timeout(20000)
        return pg, errs

    async def no_pwn(pg, what):
        found = await pg.evaluate(FOUND)
        if found: fail(f'{what}: outside text was shown as HTML: ' + ', '.join(sorted(set(found))[:4]))

    async def tour(pg, what):
        r = await pg.evaluate(TOUR)
        if r['found']: fail(f'{what}: outside text was shown as HTML: ' + ', '.join(r['found'][:4]))
        if r['errs']: fail(f'{what}: page broke: ' + ' | '.join(r['errs'][:3]))

    # 1. Uploaded files: a row-per-session sheet, a weekly grid, a pasted Markdown table, and an .xlsx
    pg, errs = await page()
    data, strength = upload_plan_csv()
    await upload(pg, PWN + '.csv', data); await no_pwn(pg, 'upload preview')
    await pg.fill('[data-ufield=start]', '2026-11-30'); await pg.dispatch_event('[data-ufield=start]', 'input')
    await pg.click('#next'); await tour(pg, 'uploaded plan')
    await upload(pg, 'grid.csv', grid_csv()); await no_pwn(pg, 'grid preview')
    await pg.click('#next'); await tour(pg, 'uploaded weekly grid')
    md = f'| Week | Day | Sport | Title | Details |\n|---|---|---|---|---|\n| 1 | Mon | Run | {PWN} | {PWN} |\n| {PWN} | Tue | Run | x | y |\n'
    await upload(pg, 'plan.md', md.encode(), 'text/markdown'); await no_pwn(pg, 'Markdown preview')
    await upload(pg, 'plan.xlsx', hostile_xlsx(), 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'); await no_pwn(pg, '.xlsx preview')
    if not await pg.evaluate('!!UP && UP.sessions.length > 0'): fail('hostile .xlsx: the readable row was not read')
    # bad and oversized files are rejected with a clear message
    cases = [
        ('huge.csv', b'Week,Day\n' + b'1,Mon\n' * 900000, 'text/csv', 'too big'),
        ('bomb.xlsx', xlsx_with({'xl/workbook.xml': ' ' * 40_000_000}), 'application/octet-stream', 'too big'),
        ('broken.xlsx', b'PK\x03\x04 not really a zip file at all', 'application/octet-stream', "look like a real"),
        ('far.xlsx', xlsx_with({'xl/workbook.xml': '<workbook xmlns:r="r"><sheets><sheet name="S" r:id="rId1"/></sheets></workbook>',
                                'xl/_rels/workbook.xml.rels': '<Relationships><Relationship Id="rId1" Target="worksheets/s.xml"/></Relationships>',
                                'xl/worksheets/s.xml': '<worksheet><sheetData><row r="999999999"><c r="A999999999"><v>1</v></c></row></sheetData></worksheet>'}), 'application/octet-stream', 'too big'),
        ('plan.pdf', b'%PDF-1.4', 'application/pdf', 'Upload an'),
        ('rows.csv', ('Week,Day\n' + '1,Mon\n' * 2600).encode(), 'text/csv', 'more than 2,500 rows'),
    ]
    for name, data, mime, want in cases:
        await upload(pg, name, data, mime)
        msg = await pg.evaluate('UPF.error')
        if want.lower() not in msg.lower() or await pg.evaluate('!!UP'): fail(f'{name}: expected a clear "{want}" message, got "{msg}"')
    await pg.evaluate("UPF.paste = 'x'.repeat(5000100); handleFile({pasted: true, name: 'Pasted table', text: UPF.paste})")
    await pg.wait_for_function("() => !UPF.busy")
    if 'too big' not in (await pg.evaluate('UPF.error')).lower(): fail('an oversized pasted table was not rejected')
    if errs: fail('upload page errors: ' + ' | '.join(errs[:3]))
    await pg.close()

    # 2. Restored backups: every saved answer, one at a time, for every sport
    pg, errs = await page()
    await pg.evaluate('window.__tour = ' + TOUR); await pg.evaluate('window.__screens = ' + SCREENS_TOUR)
    r = await pg.evaluate(r"""([BUILT, COMMON, H, PWN]) => {
      const tour = window.__tour, problems = [];
      for (const [sport, extra] of Object.entries(BUILT)){
        const good = Object.assign({}, DEFAULTS, COMMON, extra, {sport});
        for (const k of Object.keys(DEFAULTS)){
          A = Object.assign({}, good); save();
          const answers = Object.assign({}, good, {[k]: k in H ? H[k] : PWN});
          const err = applyBackup({app: 'training-block-builder', kind: 'backup', answers});
          const t = tour();
          if (t.found.length) problems.push(`${sport} backup with a hostile "${k}" was shown as HTML: ${t.found[0]}`);
          if (t.errs.length) problems.push(`${sport} backup with a hostile "${k}" broke the page: ${t.errs[0]}`);
          if (!err && typeof A[k] === 'string' && /[<>"]/.test(A[k])) problems.push(`${sport} backup kept markup in "${k}"`);
          const s = window.__screens();
          if (s.found.length || s.errs.length) problems.push(`${sport} setup screens with a hostile "${k}": ${(s.found.concat(s.errs))[0]}`);
        }
      }
      // A backup can't change object prototypes or slip in workouts this app didn't send
      A = Object.assign({}, DEFAULTS); icuSave({});
      const b = JSON.parse('{"app":"training-block-builder","answers":{"__proto__":{"built":true,"polluted":1},"sport":"run"},"icu":{"athlete":"' + PWN.replace(/"/g, '\\"') + '","sent":["tbb-2026-12-01-0","someone-elses-workout"]}}');
      applyBackup(b);
      if (A.polluted || ({}).polluted || Object.getPrototypeOf(A) !== Object.prototype) problems.push('a backup changed an object prototype');
      const icu = icuLoad();
      if ((icu.sent || []).join() !== 'tbb-2026-12-01-0') problems.push('a backup added workout IDs that this app did not send: ' + icu.sent);
      if (icu.athlete) problems.push('a backup set a hostile athlete ID');
      if (applyBackup({app: 'training-block-builder', answers: Object.assign({}, DEFAULTS, {built: true, distance: 'nope', sport: 'run'})}) === '') problems.push('a backup that cannot build a plan was accepted');
      return problems;
    }""", [BUILT, COMMON, hostile_answers('2026-11-30'), PWN])
    for x in r[:8]: fail(x)
    if len(r) > 8: fail(f'...and {len(r) - 8} more backup problems')
    if errs: fail('backup page errors: ' + ' | '.join(errs[:3]))
    # A damaged saved plan shows a way out instead of a blank page
    await pg.evaluate("localStorage.setItem('tbb-answers-v1', JSON.stringify(Object.assign({}, DEFAULTS, {built: true, distance: 'nope'})))")
    await pg.reload()
    if 'couldn' not in (await pg.inner_text('#screen')) or not await pg.is_visible('[data-erase=ask]'): fail('a damaged saved plan did not show the recovery screen')
    await pg.close()

    # 3. Shared setup links with hostile values in every field
    pg, errs = await page()
    import base64
    payload = {k: PWN for k in ['sport', 'bikeExp', 'bikeGear', 'bikeEventHrs', 'rowExp', 'rowBack', 'distance', 'experience', 'units', 'timeline', 'raceDate', 'weeks', 'startDate', 'days', 'longDay', 'qualityDay', 'strength', 'equipment', 'heat']}
    payload['__proto__'] = {'built': True}
    enc = base64.urlsafe_b64encode(json.dumps(payload).encode()).decode().rstrip('=')
    await pg.goto(url + '#setup=' + enc); await pg.wait_for_selector('#screen h1')
    await no_pwn(pg, 'shared link')
    s = await pg.evaluate(SCREENS_TOUR)
    if s['found'] or s['errs']: fail('shared link setup screens: ' + ' | '.join((s['found'] + s['errs'])[:3]))
    if await pg.evaluate("A.built === true || /[<>]/.test(JSON.stringify(A))"): fail('a shared link kept markup or marked the plan built')
    if errs: fail('shared link page errors: ' + ' | '.join(errs[:3]))
    await pg.close()

    # 4. Intervals.icu: hostile error pages are never shown; the key is forgettable; nothing else is reachable
    pg, errs = await page()
    pg.on('console', lambda m: violations.append(m.text) if 'Content Security Policy' in m.text else None)
    await pg.route('https://intervals.icu/**', lambda route: route.fulfill(status=500, content_type='text/html', body=PWN * 3))
    await pg.evaluate("A = Object.assign({}, DEFAULTS, " + json.dumps(dict(COMMON, **BUILT['run'], sport='run')) + "); save(); showPlan(); setTab('take')")
    await pg.fill('#icukey', 'test-key-123'); await pg.click('#icusend')
    await pg.wait_for_function("() => /error/i.test(document.getElementById('icustatus').textContent)")
    await no_pwn(pg, 'Intervals.icu error reply')
    if await pg.evaluate("JSON.stringify(backupData()).includes('test-key-123') || shareLink().includes('test-key-123')"): fail('the Intervals.icu key ended up in a backup or share link')
    if not await pg.is_visible('#icuforget'): fail('"Forget my key" is not shown after a key is saved')
    await pg.click('#icuforget')
    if 'test-key-123' in (await pg.evaluate("JSON.stringify(localStorage)")) or await pg.input_value('#icukey'): fail('"Forget my key" left the key on the device')
    blocked = await pg.evaluate("fetch('https://example.com/').then(() => false, () => true)")
    if not blocked: fail('the content security policy let the page contact another site')
    if not any('example.com' in v for v in violations): fail('no content security policy report for the blocked site')
    if errs: fail('Intervals.icu page errors: ' + ' | '.join(errs[:3]))

    # 5. Erase everything removes only this app's data
    await pg.evaluate("localStorage.setItem('another-app', 'keep me'); icuSave({key: 'k2', sent: ['tbb-2026-12-01-0']}); autoBackup(); drawPlan()")
    await pg.click('#pane-take [data-erase=ask]'); await pg.click('#pane-take [data-erase=ok]')
    left = await pg.evaluate("Object.keys(localStorage).sort().join()")
    if left != 'another-app': fail(f'"Erase everything" left these saved items: {left}')
    if not await pg.is_visible('#quiz'): fail('"Erase everything" did not return to the first screen')
    await pg.close()
    print('  ok' if not violations or all('example.com' in v for v in violations) else '  unexpected policy reports: ' + ' | '.join(violations[:2]))
    return [v for v in violations if 'example.com' not in v]
