// Runs inside the app page. Builds a sample of plans for each sport, checks rules that must
// always hold, and returns a fingerprint of each plan for the baseline comparison.
() => {
  const out = {counts: {}, issues: {}, ex: {}, hashes: {}, fits: {run: [], row: [], bike: [], du_run: [], du_bike: [], tri_run: [], tri_bike: []}};
  const add = (k, d) => { out.issues[k] = (out.issues[k] || 0) + 1; (out.ex[k] = out.ex[k] || []).length < 3 && out.ex[k].push(d); };
  const hash = s => { let h = 2166136261; for (let i = 0; i < s.length; i++){ h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return (h >>> 0).toString(36); };
  const START = '2026-12-14';
  const raceOn = wks => iso(addDays(parseDate(START), (wks - 1) * 7 + 5));
  const b64 = u8 => { let s = ''; for (let i = 0; i < u8.length; i++) s += String.fromCharCode(u8[i]); return btoa(s); };

  function check(sport, tag, setup){
    for (const k in A) delete A[k];
    Object.assign(A, JSON.parse(JSON.stringify(DEFAULTS)), {startDate: START, longDay: 'Sat', qualityDay: 'Tue', strength: 2, equipment: 'db',
      built: true, ackTough: false, glossaryOk: true, tuneStyle: 'steady', tuneCap: 70, rwRepeats: [], checkins: [], swaps: [], eased: []}, setup);
    out.counts[sport] = (out.counts[sport] || 0) + 1;
    let p, notes, evs;
    try { p = applyEdits(buildPlanAll()); P = p; notes = noteList(); } catch (e){ add(`${sport}: plan threw`, `${tag}: ${e.message}`); return; }
    if (!p.weeks.length) add(`${sport}: no weeks`, tag);
    p.weeks.forEach((W, i) => {
      if (!isFinite(W.total)) add(`${sport}: week total not a number`, `${tag} w${i + 1}`);
      W.days.forEach(d => {
        if (!isFinite(d.miles || 0) || !isFinite(d.mins || 0)) add(`${sport}: day size not a number`, `${tag} w${i + 1}`);
        const txt = JSON.stringify([d.title, d.sub, d.steps, d.hint, d.liftSteps]);
        if (/undefined|NaN/.test(txt)) add(`${sport}: "undefined" or "NaN" in plan text`, `${tag} w${i + 1}: ${txt.slice(0, 160)}`);
        if (d.lift && W.days[W.days.indexOf(d) + 1] && W.days[W.days.indexOf(d) + 1].role === 'L') add(`${sport}: strength the day before the long session`, `${tag} w${i + 1}`);
      });
    });
    if (isMasters()){
      const dist = (x, y) => { const g = Math.abs(x - y); return Math.min(g, 7 - g); };
      p.weeks.forEach((W, i) => {
        if (W.days.some(d => d.role === 'RACE') || W.phase === 'runwalk') return;
        if (W.days.some(d => d.role === 'T')) add(`${sport} masters: more than two hard days`, `${tag} w${i + 1}`);
        const q = W.days.findIndex(d => d.role === 'Q'), l = W.days.findIndex(d => d.role === 'L');
        if (q >= 0 && l >= 0 && dist(q, l) < 3) add(`${sport} masters: under two easy days between hard days`, `${tag} w${i + 1}`);
      });
      const cuts = p.weeks.map((W, i) => W.cut ? i + 1 : 0).filter(Boolean);
      if (cuts.some(w => w % 3 !== 0)) add(`${sport} masters: cutback not every third week`, `${tag}: ${cuts.join(',')}`);
    }
    if (A.timeline === 'race' && !['RFit', 'BFit'].includes(A.distance)){
      const r = p.weeks.flatMap(W => W.days).filter(d => d.role === 'RACE');
      if (r.length !== 1 || iso(r[0].date) !== A.raceDate) add(`${sport}: race not on race day`, tag);
    }
    try { evs = icuEvents(400); } catch (e){ add(`${sport}: Intervals.icu export threw`, `${tag}: ${e.message}`); }
    try {
      const ws = watchSessions(false);
      ws.forEach(w => withDay(w.d, () => { const f = fitWorkout(w.name, w.d.struct), key = sport === 'du' || sport === 'tri' ? sport + (w.d.sport === 'Ride' ? '_bike' : '_run') : sport;
        if (out.fits[key].length < 12 && out.counts[sport] % 7 === 1) out.fits[key].push(b64(f)); }));
      if (sport !== 'row') ws.forEach(w => withDay(w.d, () => { isBike() ? zwoBike(w.name, '', w.d.struct) : zwoWorkout(w.name, '', w.d.struct); }));
    } catch (e){ add(`${sport}: watch export threw`, `${tag}: ${e.message}`); }
    const finger = JSON.stringify([p.weeks.map(W => [W.phase, W.total, W.days.map(d => [iso(d.date), d.role, d.kind, d.title, d.sub, d.miles, d.mins, d.steps, d.struct, d.lift, d.liftSteps])]),
      notes, (evs || []).map(e => [e.start_date_local, e.type, e.name, e.description])]);
    out.hashes[`${sport} ${tag}`] = hash(finger);
  }

  // Running
  for (const D of ['5K', '10K', 'Half', 'Full'])
  for (const lvl of ['new', 'some', 'regular'])
  for (const vol of [0, 12, 30])
  for (const bench of [null, '24'])
  for (const days of [3, 5])
  for (const [tl, wks] of [['length', 8], ['length', 16], ['race', 12]])
    check('run', `${D} ${lvl} ${vol}mi ${bench ? bench + ':00 5K' : 'nobench'} ${days}d ${tl}${wks}`, {sport: 'run', units: 'mi', distance: D, experience: lvl, volume: String(vol), days,
      timeline: tl, weeks: wks, raceDate: raceOn(wks), benchKind: bench ? 'race' : 'none', benchDist: '5K', benchTime: {h: '', m: bench || '', s: '00'},
      goalTime: {h: '', m: '', s: ''}, canRun: (lvl === 'new' || vol < FLOOR[D]) ? (vol === 0 ? 'none' : '30') : '', lthr: bench ? '170' : ''});

  // Rowing
  for (const D of ['R1k', 'R2k', 'R5k', 'RHalf', 'RFull', 'RFit'])
  for (const lvl of ['new', 'some', 'regular'])
  for (const vol of [0, 150])
  for (const bench of [null, ['2,000 m', '8', '30']])
  for (const back of ['no', 'yes'])
  for (const days of [3, 5])
  for (const [tl, wks] of [['length', 8], ['race', 14]])
    check('row', `${D} ${lvl} ${vol}min ${bench ? '2k 8:30' : 'nobench'} back=${back} ${days}d ${tl}${wks}`, {sport: 'row', distance: D, rowExp: lvl, rowVolume: String(vol), rowBack: back, days,
      timeline: D === 'RFit' ? 'length' : tl, weeks: wks, raceDate: raceOn(wks), rowBenchKind: bench ? 'race' : 'none', rowBenchDist: bench ? bench[0] : '2,000 m',
      rowBenchTime: bench ? {h: '', m: bench[1], s: bench[2]} : {h: '', m: '', s: ''}});

  // Rowing with a max heart rate, with and without a benchmark
  for (const D of ['R2k', 'RHalf', 'RFit'])
  for (const bench of [null, ['5,000 m', '22', '00']])
  for (const days of [3, 4])
    check('row', `HR180 ${D} ${bench ? '5k 22:00' : 'nobench'} ${days}d length12`, {sport: 'row', distance: D, rowExp: 'some', rowVolume: '120', rowBack: 'no', days, rowMaxHr: '180',
      timeline: 'length', weeks: 12, rowBenchKind: bench ? 'race' : 'none', rowBenchDist: bench ? bench[0] : '2,000 m', rowBenchTime: bench ? {h: '', m: bench[1], s: bench[2]} : {h: '', m: '', s: ''}});

  // Cross-sport swaps: every swappable day in weeks 2 and 5 done as each other sport
  const swapAll = (to, weeks) => { const x = {}; const p0 = applyEdits(buildPlanAll()); P = p0;
    weeks.forEach(w => p0.weeks[w] && p0.weeks[w].days.forEach(d => { if (canXS(d) && srcSport(d) !== to) x[iso(d.date)] = to; })); return x; };
  for (const [sport, setup] of [['run', {distance: 'Half', experience: 'some', volume: '20', benchKind: 'race', benchDist: '5K', benchTime: {h: '', m: '24', s: '00'}, goalTime: {h: '', m: '', s: ''}, lthr: '170', canRun: ''}],
    ['row', {distance: 'R5k', rowExp: 'some', rowVolume: '120', rowBack: 'no', rowBenchKind: 'race', rowBenchDist: '2,000 m', rowBenchTime: {h: '', m: '8', s: '30'}}],
    ['bike', {distance: 'BGravel', bikeExp: 'some', bikeVolume: '5', bikeLong: '2', bikeGear: 'trainer', bikeFtpSrc: 'known', bikeFtpVal: '230', bikeLthr: '', bikeEventHrs: 5}]])
  for (const to of ['Run', 'Ride', 'Row']){
    if ({run: 'Run', row: 'Row', bike: 'Ride'}[sport] === to) continue;
    const base = Object.assign({sport, units: 'mi', days: 5, timeline: 'length', weeks: 12, startDate: START, longDay: 'Sat', qualityDay: 'Tue', strength: 2, equipment: 'db', checkins: [], swaps: [], eased: []}, setup);
    for (const k in A) delete A[k]; Object.assign(A, JSON.parse(JSON.stringify(DEFAULTS)), JSON.parse(JSON.stringify(base)));
    const xs = swapAll(to, [1, 4]);
    if (!Object.keys(xs).length) add(`${sport}: nothing could be swapped to ${to}`, sport);
    check(sport, `swaps to ${to} weeks 2 and 5`, Object.assign({}, base, {xsport: xs}));
    const W = P.weeks[1];
    if (!W.days.some(d => d.swappedTo === to)) add(`${sport}: swaps to ${to} not applied`, sport);
    if (!W.days.some(d => d.swappedTo && d.warn)) add(`${sport}: no warning when most of a week is swapped`, `${sport} to ${to}`);
    if (W.days.some(d => d.swappedTo && (d.struct || d.miles))) add(`${sport}: swapped day kept watch steps or miles`, `${sport} to ${to}`);
  }

  // Cycling
  for (const D of ['BFit', 'BLong', 'BGravel', 'BTT', 'BCrit'])
  for (const lvl of ['new', 'some', 'regular'])
  for (const vol of [0, 5])
  for (const gear of [['trainer', 't20', '230', ''], ['spin', 'none', '', ''], ['hr', 'known', '', '165']])
  for (const days of [3, 5])
  for (const [tl, wks] of [['length', 8], ['race', 14]])
    check('bike', `${D} ${lvl} ${vol}h ${gear[0]} ${days}d ${tl}${wks}`, {sport: 'bike', distance: D, bikeExp: lvl, bikeVolume: String(vol), bikeLong: vol ? '2' : '', days,
      bikeGear: gear[0], bikeFtpSrc: gear[1], bikeFtpVal: gear[2], bikeLthr: gear[3], bikeEventHrs: BIKE_D[D].event ? 5 : null,
      timeline: D === 'BFit' ? 'length' : tl, weeks: wks, raceDate: raceOn(wks)});

  // Duathlon
  for (const D of ['DSprint', 'DStd'])
  for (const lvl of ['new', 'some', 'regular'])
  for (const vol of [0, 5])
  for (const days of [4, 5, 6])
  for (const gear of [['trainer', 'known', '220'], ['feel', 'known', '']])
  for (const bench of [null, '24'])
  for (const [tl, wks] of [['length', 8], ['length', 14], ['race', 12]]){
    const tag = `${D} ${lvl} ${vol}h ${days}d ${gear[0]} ${bench ? 'bench' : 'nobench'} ${tl}${wks}`;
    check('du', tag, {sport: 'multi', multiType: 'du', distance: D, duExp: lvl, duCan: 'yes', duVolume: String(vol), duLong: vol ? '1.5' : '', days, units: 'mi',
      bikeGear: gear[0], bikeFtpSrc: gear[1], bikeFtpVal: gear[2], bikeLthr: '', benchKind: bench ? 'race' : 'none', benchDist: '5K', benchTime: {h: '', m: bench || '', s: bench ? '00' : ''},
      goalTime: {h: '', m: '', s: ''}, lthr: '', timeline: tl, weeks: wks, raceDate: raceOn(wks)});
    const all = P.weeks.flatMap(W => W.days), cap = DU_RUNCAP[D];
    if (all.some(d => d.role !== 'off' && !['Run', 'Ride', 'Brick'].includes(d.sport))) add('du: session without a sport', tag);
    if (all.some(d => d.sport === 'Brick' && d.struct)) add('du: brick has watch steps', tag);
    if (all.some(d => d.sport === 'Run' && d.role === 'E' && d.mins > cap.long + 2)) add('du: easy run over the distance cap', tag);
    if (all.some(d => d.sport === 'Run' && d.role === 'Q' && d.mins > 75)) add('du: hard run over 75 min', tag);
    if (P.weeks[0].days.some(d => d.sport === 'Run' && d.role === 'E' && d.mins > DU_RUN0[lvl] + 1)) add('du: first-week run above the entry point', tag);
    if (tl === 'race' && !all.some(d => d.role === 'RACE' && d.sport === 'Brick')) add('du: no race-day brick', tag);
    if (P.weeks.some(W => W.phase !== 'base' && W.phase !== 'taper' && W.days.some(d => d.role === 'T') && !W.days.some(d => d.sport === 'Brick'))) add('du: build or peak week without a brick', tag);
  }

  // Duathlon below the starting point: a warning, never a refusal, and the runs start shorter
  for (const D of ['DSprint', 'DStd'])
  for (const lvl of ['new', 'some']){
    const tag = `${D} ${lvl} cannot-yet length12`;
    check('du', tag, {sport: 'multi', multiType: 'du', distance: D, duExp: lvl, duCan: 'no', duVolume: '1', duLong: '', days: 5, units: 'mi', bikeGear: 'feel', benchKind: 'none',
      benchTime: {h: '', m: '', s: ''}, goalTime: {h: '', m: '', s: ''}, lthr: '', timeline: 'length', weeks: 12});
    if (duStartCheck()) add('du: below the minimum still refuses a plan', tag);
    if (P.weeks[0].days.some(d => d.sport === 'Run' && d.role === 'E' && d.mins > 21)) add('du: below the minimum, first-week run over 20 min', tag);
    if (!noteList().some(t => /starting point/.test(t))) add('du: below the minimum without a note', tag);
  }

  // Triathlon: every swim answer, pool, coach, open water, and the ride and run starting point
  for (const D of ['TSprint', 'TOly'])
  for (const lvl of ['new', 'some', 'regular'])
  for (const swim of [['yes', ''], ['no', '0'], ['no', '150'], ['no', '600']])
  for (const pool of ['25y', '50m'])
  for (const days of [5, 6])
  for (const [coach, open, done, can] of [['no', 'open', 'no', 'yes'], ['yes', 'pool', null, 'no'], ['no', 'unsure', 'yes', 'yes']])
  for (const [tl, wks] of [['length', 8], ['length', 16], ['race', 12]]){
    const tag = `${D} ${lvl} swim=${swim[0] === 'yes' ? 'race' : swim[1]} ${pool} ${days}d coach=${coach} ${open}/${done} can=${can} ${tl}${wks}`;
    check('tri', tag, {sport: 'multi', multiType: 'tri', distance: D, duExp: lvl, duVolume: lvl === 'new' ? '2' : '6', duLong: lvl === 'new' ? '' : '1.5', days, units: 'mi',
      triPool: pool, triSwimCan: swim[0], triSwimDist: swim[1], triSwimOk: 'yes', triCoach: coach, triOpen: open, triOpenDone: done, triCan: can,
      bikeGear: lvl === 'new' ? 'feel' : 'trainer', bikeFtpSrc: 'known', bikeFtpVal: lvl === 'new' ? '' : '220', bikeLthr: '', benchKind: lvl === 'new' ? 'none' : 'race', benchDist: '5K',
      benchTime: {h: '', m: lvl === 'new' ? '' : '24', s: lvl === 'new' ? '' : '00'}, goalTime: {h: '', m: '', s: ''}, lthr: '', timeline: tl, weeks: wks, raceDate: raceOn(wks)});
    const all = P.weeks.flatMap(W => W.days), u = pool === '25y' ? 'yd' : 'm';
    if (all.some(d => d.role !== 'off' && !['Swim', 'Run', 'Ride', 'Brick'].includes(d.sport))) add('tri: session without a sport', tag);
    if (all.some(d => (d.sport === 'Brick' || d.sport === 'Swim') && d.struct)) add('tri: swim or brick has watch steps', tag);
    const train = P.weeks.filter((W, i) => !(tl === 'race' && i === P.N - 1));
    if (train.some(W => W.days.filter(d => d.sport === 'Swim').length < 2)) add('tri: a training week with fewer than 2 swims', tag);
    if (train.some(W => !W.days.some(d => d.role === 'off'))) add('tri: a week with no rest day', tag);
    if (coach === 'yes' && all.some(d => d.sport === 'Swim' && d.kind !== 'C')) add('tri: coach chosen but a set swim workout', tag);
    if (coach === 'no' && all.some(d => d.sport === 'Swim' && d.kind !== 'OW' && (!d.swimDist || !d.sub.includes(` ${u} `)))) add('tri: swim without a distance in the pool unit', tag);
    if (all.some(d => d.sport === 'Swim' && d.swimDist && (d.steps || []).some(t => /× (\d+) /.test(t) && pool === '50m' && +t.match(/× (\d+) /)[1] % 50))) add('tri: a repeat that is not whole lengths of a 50 m pool', tag);
    const ow = all.filter(d => d.kind === 'OW').length;
    if (open !== 'pool' && done === 'no' && coach === 'no' && wks >= 12 && !ow) add('tri: never swum open water but no open-water swims', tag);
    if ((done !== 'no' || coach === 'yes') && ow) add('tri: open-water swims added when not needed', tag);
    if (tl === 'race' && !all.some(d => d.role === 'RACE' && d.sport === 'Brick')) add('tri: no race day', tag);
    if (P.weeks.some(W => W.phase !== 'base' && W.phase !== 'taper' && !W.days.some(d => d.sport === 'Brick'))) add('tri: build or peak week without a brick', tag);
    const sw = P.weeks.map(W => Math.max(0, ...W.days.map(d => d.kind === 'CHK' ? 0 : d.swimDist || 0)));
    sw.forEach((x, i) => { if (i && P.weeks[i].phase !== 'taper' && x > sw.slice(0, i).reduce((a, b) => Math.max(a, b), 0) * 1.25 + 300) add('tri: swim session jumped too fast', `${tag} w${i + 1}`); });
    if (swim[0] === 'no' && +swim[1] < 100 && coach === 'no' && !noteList().some(t => /coach or adult lessons/.test(t))) add('tri: under 100 without the coach or lessons advice', tag);
    if (!noteList().some(t => /heart health/.test(t))) add('tri: no heart-check advice', tag);
  }

  // Triathlon swim paces from CSS: entered directly, from test times, and from a check-in on the plan's test day
  for (const D of ['TSprint', 'TOly'])
  for (const pool of ['25y', '25m'])
  for (const [src, css, t4, t2] of [['know', {h: '', m: '1', s: '55'}, null, null], ['test', null, {h: '', m: '8', s: '20'}, {h: '', m: '3', s: '56'}], ['none', null, null, null]])
  for (const wks of [8, 12, 16]){
    const tag = `css ${D} ${pool} ${src} length${wks}`, blank = {h: '', m: '', s: ''};
    const setup = {sport: 'multi', multiType: 'tri', distance: D, duExp: 'some', duVolume: '6', duLong: '1.5', days: 6, units: 'mi', triPool: pool, triSwimCan: 'yes', triSwimDist: '',
      triCoach: 'no', triOpen: 'pool', triCan: 'yes', triCssSrc: src, triCss: css || blank, tri400: t4 || blank, tri200: t2 || blank, bikeGear: 'feel', benchKind: 'none',
      benchTime: blank, goalTime: blank, lthr: '', timeline: 'length', weeks: wks};
    check('tri', tag, setup);
    const all = P.weeks.flatMap(W => W.days), tests = all.filter(d => d.kind === 'CHK');
    if (src === 'know' && !all.some(d => (d.steps || []).some(t => t.includes('1:55 per 100')))) add('tri: known CSS not shown as a pace', tag);
    if (src === 'test' && !all.some(d => (d.steps || []).some(t => t.includes('2:12 per 100')))) add('tri: CSS from test times not shown as a pace', tag);
    if (src === 'none' && all.some(d => d.kind !== 'CHK' && (d.steps || []).some(t => / per 100 /.test(t)))) add('tri: swim paces without a CSS', tag);
    if (tests.length !== (wks >= 16 ? 2 : wks >= 10 ? 1 : 0)) add('tri: wrong number of CSS tests', `${tag}: ${tests.length}`);
    if (tests.some(d => d.sport !== 'Swim' || !/400/.test(d.steps.join(' ')))) add('tri: CSS test is not a swim with a 400', tag);
    if (tests.length){
      check('tri', tag + ' checked-in', Object.assign({}, setup, {checkins: [{date: iso(tests[0].date), css: 100, label: 'test'}]}));
      if (!P.weeks.flatMap(W => W.days).some(d => (d.steps || []).some(t => t.includes('1:40 per 100')))) add('tri: CSS check-in did not update swim paces', tag);
    }
  }

  // Triathlon masters (Friel's 5+2): the hard ride becomes easy, two days between the hard run and the long ride
  for (const D of ['TSprint', 'TOly'])
  for (const days of [5, 6])
  for (const [tl, wks] of [['length', 12], ['race', 16]])
    check('tri', `masters ${D} ${days}d ${tl}${wks}`, {sport: 'multi', multiType: 'tri', distance: D, duExp: 'some', duVolume: '5', duLong: '1.5', days, qualityDay: 'Wed', age: '58', masters: 'yes', units: 'mi',
      triPool: '25m', triSwimCan: 'yes', triSwimDist: '', triCoach: 'no', triOpen: 'pool', triCan: 'yes', bikeGear: 'feel', benchKind: 'none', benchTime: {h: '', m: '', s: ''}, goalTime: {h: '', m: '', s: ''}, lthr: '',
      timeline: tl, weeks: wks, raceDate: raceOn(wks)});

  // Away days: Fri–Sun of week 2 in every sport. Those days drop; the long session moves only to a day with no hard neighbor
  for (const [sport, setup] of [['run', {distance: 'Half', experience: 'some', volume: '20', benchKind: 'none', canRun: ''}],
    ['row', {distance: 'R5k', rowExp: 'some', rowVolume: '120', rowBack: 'no', rowBenchKind: 'none'}],
    ['bike', {distance: 'BGravel', bikeExp: 'some', bikeVolume: '5', bikeGear: 'trainer', bikeFtpSrc: 'known', bikeFtpVal: '230', bikeEventHrs: 5}],
    ['du', {sport: 'multi', multiType: 'du', distance: 'DStd', duExp: 'some', duCan: 'yes', duVolume: '5', bikeGear: 'feel', benchKind: 'none'}],
    ['tri', {sport: 'multi', multiType: 'tri', distance: 'TOly', duExp: 'some', duVolume: '5', triPool: '25m', triSwimCan: 'yes', triCoach: 'no', triOpen: 'pool', triCan: 'yes', bikeGear: 'feel', benchKind: 'none'}]])
  for (const days of [4, 5]){
    const away = [iso(addDays(parseDate(START), 11)), iso(addDays(parseDate(START), 13))];
    check(sport, `away ${days}d`, Object.assign({sport, days, units: 'mi', timeline: 'length', weeks: 12, away: [away], goalTime: {h: '', m: '', s: ''}, benchTime: {h: '', m: '', s: ''}}, setup));
    const W = P.weeks[1], hard = d => d && ['Q', 'T', 'RACE'].includes(d.role);
    if (!W.days.slice(4).every(d => d.away && !d.mins && !d.miles)) add(`${sport}: away days still have sessions`, `${days}d`);
    W.days.forEach((d, i) => { if (d.awayMoved && (hard(W.days[i - 1]) || hard(W.days[i + 1]))) add(`${sport}: moved long session next to a hard day`, `${days}d`); });
  }

  // Masters versions (opt-in, ages 50+), with the long day and hard day set close together on purpose
  for (const [sport, D, extra] of [['run', 'Half', {experience: 'some', volume: '20', canRun: ''}], ['run', 'Full', {experience: 'regular', volume: '30', canRun: ''}], ['run', '5K', {experience: 'new', volume: '10', canRun: '30'}],
    ['row', 'R5k', {rowExp: 'some', rowVolume: '120', rowBack: 'no'}], ['row', 'RFull', {rowExp: 'regular', rowVolume: '200', rowBack: 'yes'}],
    ['bike', 'BLong', {bikeExp: 'some', bikeVolume: '4', bikeGear: 'trainer', bikeFtpSrc: 'known', bikeFtpVal: '200', bikeEventHrs: 5}], ['bike', 'BCrit', {bikeExp: 'regular', bikeVolume: '6', bikeGear: 'pm', bikeFtpSrc: 'known', bikeFtpVal: '250'}]])
  for (const days of [3, 4, 5, 6])
  for (const qd of ['Tue', 'Thu'])
  for (const [tl, wks] of [['length', 12], ['race', 16]])
    check(sport, `masters ${D} ${days}d hard=${qd} ${tl}${wks}`, Object.assign({sport, distance: D, days, qualityDay: qd, age: '58', masters: 'yes', units: 'mi',
      timeline: tl, weeks: wks, raceDate: raceOn(wks), benchKind: 'none', benchDist: '5K', benchTime: {h: '', m: '', s: ''}, goalTime: {h: '', m: '', s: ''}, lthr: '',
      rowBenchKind: 'none', rowBenchDist: '2,000 m', rowBenchTime: {h: '', m: '', s: ''}}, extra));

  return out;
}
