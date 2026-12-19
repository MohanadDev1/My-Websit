// Only animate elements already entering the viewport. Nothing starts hidden.
(() => {
  const motion = matchMedia('(prefers-reduced-motion: no-preference)');
  const fine = matchMedia('(hover: hover) and (pointer: fine)');
  const active = new Set();
  const ease = 'cubic-bezier(.18,.8,.22,1)';
  const hero = document.querySelector('.hero');
  const portrait = document.querySelector('.visual');

  function play(node, frames, duration, delay = 0) {
    if (!node || !node.animate || !motion.matches) return;
    const effect = node.animate(frames, {duration, delay, easing: ease, fill: 'backwards'});
    active.add(effect);
    effect.oncancel = effect.onfinish = () => active.delete(effect);
  }

  function enter(node, delay = 0) {
    play(node, [{opacity: 0.1, translate: '0 23px'}, {opacity: 1, translate: '0 0'}], 620, delay);
  }

  if (!location.hash || location.hash === '#home') {
    document.querySelectorAll('.bio > *, .intro > *').forEach((node, i) => enter(node, i * 65));
    play(portrait, [
      {opacity: .3, transform: 'perspective(1000px) rotateY(-14deg) translateY(22px) scale(.91)'},
      {opacity: 1, transform: 'perspective(1000px) rotateY(0deg) translateY(0) scale(1)'}
    ], 850);
    play(document.querySelector('.symbol'), [
      {opacity: 0, scale: '.45', rotate: '-36deg'},
      {opacity: 1, scale: '1.1', rotate: '5deg', offset: .68},
      {opacity: 1, scale: '1', rotate: '0deg'}
    ], 810, 280);
  }

  if ('IntersectionObserver' in window && motion.matches) {
    const observer = new IntersectionObserver(entries => {
      let order = 0;
      for (const {target, isIntersecting} of entries) {
        if (!isIntersecting) continue;
        observer.unobserve(target);
        if (!motion.matches || target.contains(document.activeElement)) continue;
        if (target.matches('.shots')) {
          target.querySelectorAll('img').forEach((image, i) => {
            const side = i ? 1 : -1;
            play(image, [
              {translate: (-side * 22) + '% 34%', rotate: (-side * 15) + 'deg'},
              {translate: '0% 0%', rotate: '0deg'}
            ], 950, i * 115);
          });
        } else {
          enter(target, Math.min(order++ * 80, 160));
          if (target.matches('.pair article,.jadeed')) target.classList.add('arrived');
        }
      }
    }, {rootMargin: '0px 0px -4% 0px', threshold: .04});
    document.querySelectorAll('.headline,.featured .copy,.shots,.jadeed,.pair article,.about>div,.about dl,.skills article,.contact>div,.step>div,.step>a,.end,.roles,.timeline li,.example>div')
      .forEach(node => observer.observe(node));
    motion.addEventListener('change', () => observer.disconnect(), {once: true});
  }

  // No idle animation loop. Coalesce pointer events into one paint per frame.
  function track(area, layer, depth) {
    let pending = 0;
    const reset = () => {
      cancelAnimationFrame(pending);
      pending = 0;
      ['--dx','--dy','--spot-x','--spot-y'].forEach(name => layer.style.removeProperty(name));
    };
    area.addEventListener('pointermove', e => {
      if (!motion.matches || !fine.matches || e.pointerType === 'touch' || pending) return;
      pending = requestAnimationFrame(() => {
        pending = 0;
        const box = area.getBoundingClientRect();
        const x = (e.clientX - box.left) / box.width;
        const y = (e.clientY - box.top) / box.height;
        layer.style.setProperty('--dx', ((x - .5) * depth).toFixed(2) + 'px');
        layer.style.setProperty('--dy', ((y - .5) * depth).toFixed(2) + 'px');
        layer.style.setProperty('--spot-x', (100 * x).toFixed(1) + '%');
        layer.style.setProperty('--spot-y', (100 * y).toFixed(1) + '%');
      });
    }, {passive: true});
    area.addEventListener('pointerleave', reset);
    area.addEventListener('pointercancel', reset);
    fine.addEventListener('change', reset);
    motion.addEventListener('change', reset);
  }
  if (portrait) track(hero, portrait, 28);
  document.querySelectorAll('.pair article, .shots').forEach(card => track(card, card, 16));
  motion.addEventListener('change', () => {
    if (!motion.matches) active.forEach(effect => effect.cancel());
  });
})();
