// The seedling's Monday letter: pure functions, no DOM, so the wording is easy to check.
const key = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const noon = (d) => { const x = new Date(d); x.setHours(12, 0, 0, 0); return x; };
const shift = (d, n) => { const x = noon(d); x.setDate(x.getDate() + n); return x; };

// the most recent Monday on or before `now`: the day this week's letter arrives
export const mondayOf = (now = new Date()) => shift(now, -((noon(now).getDay() + 6) % 7));

// seven days, Monday to Sunday, of the week before the letter's Monday
export const weekBefore = (monday) => Array.from({ length: 7 }, (_, i) => shift(monday, i - 7));

const plural = (n, one, many = `${one}s`) => `${n} ${n === 1 ? one : many}`;
const hm = (min) => (min >= 60 ? `${Math.floor(min / 60)}h ${String(min % 60).padStart(2, '0')}m` : `${min} min`);
const WEEKDAY = (d) => d.toLocaleDateString([], { weekday: 'long' });

// what happened in those seven days, from the focus log (F) and the goals (G)
export function weekStats(F, G, days) {
  let minutes = 0, sessions = 0, studied = 0, best = null, longest = 0, goalsDone = 0, goalsAll = 0;
  const subjects = {}, moods = {};
  for (const d of days) {
    const f = F.days[key(d)];
    if (f?.sessions) {
      studied += 1;
      minutes += f.minutes;
      sessions += f.sessions;
      if (!best || f.minutes > best.minutes) best = { date: d, minutes: f.minutes };
      for (const [s, m] of Object.entries(f.subjects || {})) subjects[s] = (subjects[s] || 0) + m;
    }
    if (f?.mood) moods[f.mood] = (moods[f.mood] || 0) + 1;
    for (const g of G.days[key(d)] || []) { goalsAll += 1; if (g.done) goalsDone += 1; }
  }
  // longest run of consecutive study days inside the week
  let run = 0;
  for (const d of days) { run = F.days[key(d)]?.sessions ? run + 1 : 0; longest = Math.max(longest, run); }
  const top = Object.entries(subjects).sort((a, b) => b[1] - a[1])[0];
  return { minutes, sessions, studied, best, longest, goalsDone, goalsAll, top: top && { name: top[0], minutes: top[1] }, moods };
}

// how the week went, as a face for the seedling and a stage of growth
export function mood(s, prev) {
  if (!s.studied && !s.goalsDone) return { face: 'sleep', stage: 1 };
  if (s.studied >= 5 || s.minutes >= 600 || (prev && s.minutes > prev.minutes * 1.25 && s.minutes >= 120)) return { face: 'happy', stage: 4 };
  return { face: 'awake', stage: s.studied >= 3 ? 3 : 2 };
}

// the letter itself: a greeting, a few short paragraphs and a sign-off
export function compose(s, prev, { name = '', monday }) {
  const hi = name ? `Dear ${name},` : 'Dear you,';
  const p = [];
  if (!s.studied && !s.goalsDone) {
    p.push('It was a quiet one. I mostly dozed in the window, and that is allowed. Rest is part of growing too.');
    p.push('Whenever you feel like it, one short session is plenty to wake me up. No rush at all.');
  } else {
    const days = plural(s.studied, 'day');
    p.push(s.minutes
      ? `Last week you studied on ${days} and kept me company for ${hm(s.minutes)} across ${plural(s.sessions, 'session')}.`
      : `Last week you ticked off ${plural(s.goalsDone, 'goal')}, even without the timer. I noticed.`);
    if (prev && prev.minutes && s.minutes) {
      const diff = s.minutes - prev.minutes;
      if (Math.abs(diff) < 15) p.push('That is almost exactly the same as the week before. I like how steady you are.');
      else if (diff > 0) p.push(`That is ${hm(diff)} more than the week before. I grew a whole new leaf.`);
      else p.push(`A little less than the week before, and that is okay. Weeks are allowed to be different sizes.`);
    }
    if (s.top) p.push(`Most of your time went to ${s.top.name} (${hm(s.top.minutes)}). I could tell it mattered to you.`);
    if (s.best && s.studied > 1) p.push(`${WEEKDAY(s.best.date)} was your biggest day, with ${hm(s.best.minutes)}.`);
    if (s.longest >= 3) p.push(`You studied ${s.longest} days in a row at one point. That is a lovely little streak.`);
    if (s.goalsAll) p.push(`You finished ${s.goalsDone} of ${plural(s.goalsAll, 'goal')}${s.goalsDone === s.goalsAll ? '. Every single one!' : '. The rest can come with you into this week.'}`);
  }
  p.push(['I will be right here on the desk.', 'Take it one thing at a time.', 'Drink some water, will you?', 'Be kind to yourself this week.'][monday.getDate() % 4]);
  return { hi, p, bye: 'Your seedling', ...mood(s, prev) };
}
