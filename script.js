const root = document.documentElement;
const find = selector => document.querySelector(selector);
const theme = find('#theme');
const menu = find('#menu');
const nav = find('#nav');
const copy = find('#copy');
const arabic = root.lang === 'ar';

function changeTheme(light) {
  root.classList.toggle('light', light);
  theme.setAttribute('aria-pressed', String(light));
}
changeTheme(root.classList.contains('light'));
theme.hidden = menu.hidden = false;
root.classList.add('interactive');
theme.onclick = () => {
  const light = !root.classList.contains('light');
  const apply = () => {
    changeTheme(light);
    try { localStorage.setItem('mh-theme', light ? 'light' : 'dark'); } catch {}
  };
  if (!document.startViewTransition || !matchMedia('(prefers-reduced-motion: no-preference)').matches) {
    apply();
    return;
  }
  const rect = theme.getBoundingClientRect();
  root.style.setProperty('--switch-x', rect.left + rect.width / 2 + 'px');
  root.style.setProperty('--switch-y', rect.top + rect.height / 2 + 'px');
  document.startViewTransition(apply);
};
function setMenu(open) {
  nav.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
  if (open) nav.querySelector('a').focus({preventScroll: true});
}
menu.onclick = () => setMenu(!nav.classList.contains('open'));
document.addEventListener('click', event => {
  if (!menu.contains(event.target)) setMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && nav.classList.contains('open')) {
    setMenu(false);
    menu.focus();
  }
});
document.addEventListener('focusin', event => {
  if (!event.target.closest('header')) setMenu(false);
});
const lang = find('#lang');
const target = lang.getAttribute('href');
const links = [...nav.querySelectorAll('a[href^="#"]')];
let current;
function highlight() {
  let active = links.filter(link => find(link.hash).getBoundingClientRect().top < window.innerHeight * .35).pop();
  if (window.scrollY + window.innerHeight >= root.scrollHeight - 2) active = links.at(-1);
  if (active !== current) {
    current?.removeAttribute('aria-current');
    active?.setAttribute('aria-current', 'location');
    current = active;
  }
}
if (links.length) {
  highlight();
  window.addEventListener('scroll',highlight,{passive:true});
  window.addEventListener('resize',highlight);
}
// Keep the equivalent section when switching between Arabic and English.
function syncLanguage() {
  const id = location.hash.slice(1);
  lang.setAttribute('href', target + (id && document.getElementById(id) ? location.hash : ''));
}
syncLanguage();
window.addEventListener('hashchange', syncLanguage);
if (copy && navigator.clipboard?.writeText) {
  copy.hidden = false;
  copy.onclick = async () => {
    try {
      await navigator.clipboard.writeText(find('.address bdi').textContent);
      find('#status').textContent = arabic ? 'تم نسخ البريد' : 'Email copied';
    } catch {
      find('#status').textContent = arabic ? 'حدّد عنوان البريد وانسخه يدويًا' : 'Select the email and copy it manually';
    }
  };
}
find('#year').textContent = new Date().getFullYear();
