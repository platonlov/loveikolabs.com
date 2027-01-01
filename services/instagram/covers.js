// Keep the sample covers still until a visitor chooses another one.
(() => {
  const gallery = document.querySelector('.cd-gallery');
  const deck = gallery.querySelector('.cd-deck');
  const covers = Array.from(deck.querySelectorAll('.cd-cover'));
  const controls = gallery.querySelector('.cd-controls');
  const [previous, next] = controls.querySelectorAll('button');
  let current = 0;

  function move(by) {
    current = (current + by + covers.length) % covers.length;
    covers.forEach((cover, i) => {
      const offset = (i - current + covers.length) % covers.length;
      cover.dataset.position = ['front', 'right', 'left'][offset];
    });
    const title = covers[current].querySelector('.cd-cover-title');
    controls.querySelector('.cd-sr').textContent = title.textContent.trim() + ', ';
    controls.querySelector('b').textContent = String(current + 1).padStart(2, '0');
  }

  previous.addEventListener('click', () => move(-1));
  next.addEventListener('click', () => move(1));
  controls.addEventListener('keydown', (event) => {
    if (event.key === 'ArrowLeft') move(-1);
    if (event.key === 'ArrowRight') move(1);
  });

  let start;
  deck.addEventListener('pointerdown', (event) => {
    if (event.isPrimary && event.button === 0) start = event;
  });
  deck.addEventListener('pointercancel', () => { start = null; });
  deck.addEventListener('pointerup', (event) => {
    if (!start || event.pointerId !== start.pointerId) return;
    const dx = event.clientX - start.clientX;
    const dy = event.clientY - start.clientY;
    const cover = start.target.closest('.cd-cover');
    start = null;
    if (Math.abs(dx) > Math.max(32, Math.abs(dy))) move(dx > 0 ? -1 : 1);
    else if (cover && Math.hypot(dx, dy) < 8 && cover.dataset.position !== 'front') {
      move(cover.dataset.position === 'left' ? -1 : 1);
    }
  });
  controls.hidden = false;
})();
