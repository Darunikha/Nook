import { art, esc } from '../lib.js';

const day = (d) => d.toLocaleDateString([], { weekday: 'long', month: 'long', day: 'numeric' });

export function ContinueJourneySection({ locked, session, cafe }) {
  const returning = locked || session || cafe;
  const lead = locked ? 'Your journal is locked. Open it with your password to pick up where you left off.'
    : returning ? 'Your seat is just as you left it.'
      : 'This seat is saved for you. After your first study session, you’ll find it here, ready to pick up again.';
  const studied = session ? `<b>${session.subject ? esc(session.subject) : 'Focus time'}, ${session.minutes} min</b><small>${day(session.date)}</small>` : `<b>${locked ? 'Kept private' : 'None yet'}</b><small>${locked ? 'until you unlock your journal' : 'your first one starts the story'}</small>`;
  const visited = cafe ? `<b>${esc(cafe.name)}</b><small>${esc(cafe.city)}, ${esc(cafe.country)}</small>` : '<b>None yet</b><small>three cafés are open now</small>';
  return `<section class="journey wrap" aria-labelledby="journeyTitle">
    <div class="seat">${art('seat', { ratio: [1100, 800], sizes: '(max-width: 900px) 92vw, 620px', alt: 'A wooden desk by an arched window with coffee, an open notebook and roses' })}</div>
    <div class="journey-text">
      <h2 id="journeyTitle">Continue your journey</h2>
      <p>${lead}</p>
      <dl class="ticket"><div><dt>Last café</dt><dd>${visited}</dd></div><div><dt>Last study session</dt><dd>${studied}</dd></div></dl>
      <div class="actions">${cafe ? `<button type="button" class="button" data-postcard="${cafe.slug}">Return to ${esc(cafe.name)}</button>` : ''}<a class="button${cafe ? ' quiet' : ''}" href="study.html">${locked ? 'Unlock my journal' : session ? 'Back to my desk' : 'Open the Study Space'}</a></div>
    </div>
  </section>`;
}
