/* The passport, still blank. Stamps arrive once cafés can be visited. */
export const myCafes = {
  title: 'My Cafés · Nook',
  render: () => `<section class="passport-page wrap">
    <div class="passport">
      <div class="leaf"><h1>My Cafés</h1><p>This is your café passport. Every café you visit will leave a stamp on these pages.</p><p>There are no stamps to collect yet, because the cafés haven’t opened their doors. You can choose where to go first in the meantime.</p><a class="button" href="#/explore">Look at the cafés</a></div>
      <div class="leaf blank" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
    </div>
  </section>`,
};
