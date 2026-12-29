// The navigation and icons every page shares, written once: a page only names itself in <html data-page>.
document.querySelector('.app').insertAdjacentHTML('beforebegin', `<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="i-leaf" viewBox="0 0 20 20"><path d="M4 16C4 8 8 4 16 4c0 8-4 12-12 12Zm0 0 6-6"/></symbol>
  <symbol id="i-home" viewBox="0 0 16 16"><path d="M2.5 7 8 2.5 13.5 7v6.5h-4V10h-3v3.5h-4Z"/></symbol>
  <symbol id="i-order" viewBox="0 0 16 16"><path d="M3 2.5h10v11l-2-1.2-1.5 1.2L8 12.3l-1.5 1.2L5 12.3l-2 1.2ZM5.5 6h5M5.5 8.7h5"/></symbol>
  <symbol id="i-people" viewBox="0 0 16 16"><circle cx="6" cy="5.5" r="2.5"/><path d="M1.5 13.5c0-2.5 2-4 4.5-4s4.5 1.5 4.5 4M10.5 3.3a2.5 2.5 0 0 1 0 4.4M12.3 9.9c1.4.6 2.2 1.9 2.2 3.6"/></symbol>
  <symbol id="i-percent" viewBox="0 0 16 16"><path d="m12.5 3.5-9 9"/><circle cx="4.5" cy="4.5" r="1.7"/><circle cx="11.5" cy="11.5" r="1.7"/></symbol>
  <symbol id="i-box" viewBox="0 0 16 16"><path d="M8 1.8 13.5 4.8v6.4L8 14.2l-5.5-3V4.8ZM2.5 4.8 8 7.9l5.5-3.1M8 7.9v6.3"/></symbol>
  <symbol id="i-folder" viewBox="0 0 16 16"><path d="M2 12.5v-9h4l1.5 2H14v7Z"/></symbol>
  <symbol id="i-truck" viewBox="0 0 16 16"><path d="M1.5 3.5h8v7.5h-8ZM9.5 6h3l2 2.5V11h-5"/><circle cx="4.5" cy="12" r="1.3"/><circle cx="11.8" cy="12" r="1.3"/></symbol>
  <symbol id="i-count" viewBox="0 0 16 16"><path d="M3 3h10v10.5H3ZM6 1.8h4V4H6ZM5.7 8.7l1.6 1.5 3-3.2"/></symbol>
  <symbol id="i-chart" viewBox="0 0 16 16"><path d="M2.5 2.5v11h11M5.5 11V8M8.5 11V5M11.5 11V7"/></symbol>
  <symbol id="i-gear" viewBox="0 0 16 16"><path d="M2 4.5h7M12.5 4.5H14M2 11.5h1.5M7 11.5h7"/><circle cx="10.7" cy="4.5" r="1.8"/><circle cx="5.2" cy="11.5" r="1.8"/></symbol>
  <symbol id="i-search" viewBox="0 0 16 16"><circle cx="7" cy="7" r="4.5"/><path d="m10.5 10.5 3 3"/></symbol>
  <symbol id="i-down" viewBox="0 0 16 16"><path d="m4 6 4 4 4-4"/></symbol>
  <symbol id="i-up" viewBox="0 0 16 16"><path d="M8 13V3M4 7l4-4 4 4"/></symbol>
  <symbol id="i-desc" viewBox="0 0 16 16"><path d="M8 3v10M4 9l4 4 4-4"/></symbol>
  <symbol id="i-left" viewBox="0 0 16 16"><path d="m10 4-4 4 4 4"/></symbol>
  <symbol id="i-right" viewBox="0 0 16 16"><path d="m6 4 4 4-4 4"/></symbol>
  <symbol id="i-plus" viewBox="0 0 16 16"><path d="M8 3v10M3 8h10"/></symbol>
  <symbol id="i-dots" viewBox="0 0 16 16"><path d="M3 8h.01M8 8h.01M13 8h.01" stroke-width="2.2"/></symbol>
  <symbol id="i-updown" viewBox="0 0 16 16"><path d="m5 6 3-3 3 3M5 10l3 3 3-3"/></symbol>
  <symbol id="i-menu" viewBox="0 0 16 16"><path d="M2.5 4.5h11M2.5 8h11M2.5 11.5h11"/></symbol>
  <symbol id="i-help" viewBox="0 0 16 16"><circle cx="8" cy="8" r="6.2"/><path d="M6.3 6.4c0-1 .7-1.6 1.7-1.6s1.7.6 1.7 1.5c0 1.2-1.7 1.3-1.7 2.5M8 11.1h.01"/></symbol>
  <symbol id="i-warn" viewBox="0 0 16 16"><path d="M8 2.2 14.5 13.5h-13ZM8 6.5v3.3M8 11.6h.01"/></symbol>
  <symbol id="i-date" viewBox="0 0 16 16"><path d="M2.5 3.5h11v10h-11ZM2.5 6.5h11M5.5 2v3M10.5 2v3"/></symbol>
  <symbol id="i-close" viewBox="0 0 16 16"><path d="m4 4 8 8M12 4l-8 8"/></symbol>
</svg>
`);
document.querySelector('.app').insertAdjacentHTML('afterbegin', `
  <div class="side">
    <div class="bar brand"><svg><use href="#i-leaf"/></svg>Fernhill Supply</div>
    <nav aria-label="Main">
      <a href="#"><svg><use href="#i-home"/></svg>Home</a>
      <h2>Selling</h2>
      <a href="record.html"><svg><use href="#i-order"/></svg>Orders<span class="n">18</span></a>
      <a href="#"><svg><use href="#i-people"/></svg>Customers</a>
      <a href="dialog.html"><svg><use href="#i-percent"/></svg>Discounts</a>
      <h2>Catalog</h2>
      <a href="list.html"><svg><use href="#i-box"/></svg>Products</a>
      <a href="#"><svg><use href="#i-folder"/></svg>Categories</a>
      <a href="panel.html"><svg><use href="#i-truck"/></svg>Suppliers</a>
      <a href="#"><svg><use href="#i-count"/></svg>Stock counts</a>
      <h2>Business</h2>
      <a href="#"><svg><use href="#i-chart"/></svg>Reports</a>
      <a href="settings.html"><svg><use href="#i-gear"/></svg>Settings</a>
    </nav>
    <div class="bar foot account"><div>Robin Vale<small>Store manager</small></div><button class="bare icon push" style="margin-right:-8px" aria-label="Account menu"><svg><use href="#i-updown"/></svg></button></div>
  </div>
`);
for (const link of document.querySelectorAll('.side nav a'))  // the link's own text, without a count beside it
  if ([...link.childNodes].some(n => n.nodeType == 3 && n.data.trim() == document.documentElement.dataset.page)) link.setAttribute('aria-current', 'page');

// Text from data goes through esc() before it is put into a page's HTML.
const esc = text => String(text).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);

// On a narrow window a button in the header opens the navigation; a press outside it or Escape closes it.
const app = document.querySelector('.app');
app.querySelector('header').insertAdjacentHTML('afterbegin', '<button type="button" class="bare icon menu" aria-expanded="false" aria-label="Navigation"><svg><use href="#i-menu"/></svg></button>');
function navigation(open) {
  if (open == app.classList.contains('nav-open')) return;
  app.classList.toggle('nav-open', open);
  const button = app.querySelector('.menu'); button.setAttribute('aria-expanded', open);
  (open ? app.querySelector('.side nav a') : button).focus();
}
app.addEventListener('click', e => navigation(!!e.target.closest('.menu') || (app.classList.contains('nav-open') && !!e.target.closest('.side'))));
app.addEventListener('keydown', e => e.key == 'Escape' && navigation(false));

// Escape closes an open [?]; leaving it lets it open again.
document.addEventListener('keydown', e => e.key == 'Escape' && document.querySelectorAll('.help:is(:hover, :focus-within)').forEach(h => h.classList.add('shut')));
for (const help of document.querySelectorAll('.help'))
  for (const leave of ['pointerleave', 'focusout']) help.addEventListener(leave, () => help.classList.remove('shut'));

// Says what happened, in place of the note before it. A success leaves after five seconds, or ten when it
// carries Undo, but not while someone is on it. A failure stays until it is closed, and Undo stays until it
// has worked: `undo` may return a promise.
function toast(text, { failed = false, undo } = {}) {
  let busy = false, keep = false;
  document.querySelector('.toast')?.remove();
  const place = document.activeElement.closest('dialog[open]') || document.querySelector('dialog[open]') || document.body;  // a dialog covers what is outside it
  place.insertAdjacentHTML('beforeend', `<div class="toast ${failed ? 'failed' : ''}" role="${failed ? 'alert' : 'status'}"><span></span></div>`);
  const note = document.querySelector('.toast'), foot = (place == document.body ? document.querySelector('.page') : place).querySelector('footer:not([hidden])');
  note.firstChild.textContent = text; note.style.bottom = (foot ? foot.offsetHeight : 0) + 16 + 'px';
  if (failed || undo) {
    note.insertAdjacentHTML('beforeend', `<button type="button">${undo ? 'Undo' : 'Close'}</button>`);
    note.lastChild.onclick = async () => {
      if (busy) return;
      busy = true;
      try { await undo?.(); note.remove(); }
      catch { busy = false; keep = true; note.classList.add('failed'); note.firstChild.textContent = 'Not undone. Try again.'; }
    };
  }
  const leave = () => keep ? 0 : busy || note.matches(':hover, :focus-within') ? setTimeout(leave, 1000) : note.remove();
  if (!failed) setTimeout(leave, undo ? 10000 : 5000);
}

// Asks before leaving a page whose footer counts unsaved changes.
addEventListener('beforeunload', e => { if (document.querySelector('#unsaved:not([hidden]), #changed:not(:empty)')) e.preventDefault(); });

// Opens a menu at the button that was pressed, its right edge on the button's, or above it when there
// is no room below. One menu can serve every row. The browser closes it on Escape or a press outside.
let opener;
document.addEventListener('click', e => { opener = e.target.closest('[popovertarget]') || opener; }, true);
for (const menu of document.querySelectorAll('.drop')) {
  menu.addEventListener('toggle', () => {
    const b = opener.getBoundingClientRect(), below = b.bottom + 4 + menu.offsetHeight < innerHeight;
    menu.style.top = (below ? b.bottom + 4 : b.top - 4 - menu.offsetHeight) + 'px';
    menu.style.left = Math.max(8, b.right - menu.offsetWidth) + 'px';
  });
  menu.addEventListener('click', () => menu.hidePopover());
}
