// What every page shares, whatever the project: the open page in the navigation, the phone navigation, help,
// notes, menus and the question before leaving. Take it as it is, after the file that draws the navigation.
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

// Says what happened. Notes stack above the footer, the newest in front, and fan out under the pointer or the focus,
// where their time stands still. One leaves after five seconds, or ten when it carries Undo. A failure stays until it
// is closed, and Undo stays until it has worked: `undo` may return a promise. More than three: the oldest plain one
// leaves first, never one with Undo or a failure.
const toast = (() => {
  const icon = path => `<svg viewBox="0 0 16 16" aria-hidden="true"><path d="${path}"/></svg>`, ring = 'M14.2 8A6.2 6.2 0 1 1 1.8 8a6.2 6.2 0 0 1 12.4 0Z';
  const notes = document.createElement('div'); notes.className = 'notes'; document.body.append(notes);
  function leave(note) { note.classList.add('gone'); setTimeout(() => { note.remove(); stack(); }, 200); stack(); }  // it goes the way it came
  function stack() {
    const open = notes.matches(':hover, :focus-within'), foot = (notes.closest('dialog') || document.querySelector('.page')).querySelector('footer:not([hidden])');
    notes.classList.toggle('open', open); notes.style.bottom = (foot ? foot.offsetHeight : 0) + 16 + 'px'; let up = 0;
    const live = [...notes.children].filter(n => !n.classList.contains('gone')); if (live[0]) live[0].style.height = '';
    const front = live[0]?.offsetHeight;
    live.forEach((n, i) => {
      n.style.height = i && !open ? front + 'px' : ''; n.classList.toggle('behind', !open && i > 0);
      n.style.setProperty('--y', (open ? -up : -i * 8) + 'px'); n.style.setProperty('--s', open ? 1 : 1 - i * .04);
      n.style.zIndex = 9 - i; n.classList.toggle('deep', !open && i > 2); up += n.offsetHeight + 8;
    });
  }
  for (const e of ['pointerenter', 'pointerleave', 'focusin', 'focusout']) notes.addEventListener(e, () => setTimeout(stack));
  addEventListener('resize', stack);
  setInterval(() => {
    if (!notes.children.length) return;
    stack();  // a footer that comes in later lifts the notes, or they would cover its buttons
    if (!document.hidden && !notes.matches(':hover, :focus-within')) for (const n of notes.children) if (!n.classList.contains('gone') && (n.left -= 100) <= 0) leave(n);
  }, 100);
  document.addEventListener('close', e => { if (e.target.contains(notes)) { document.body.append(notes); stack(); } }, true);  // notes outlive the dialog they appeared in
  return function toast(text, { failed = false, undo } = {}) {
    const place = document.querySelector('dialog[open]') || document.body;  // a dialog covers what is outside it
    if (notes.parentElement != place) place.append(notes);
    notes.insertAdjacentHTML('afterbegin', `<div class="toast ${failed ? 'failed' : ''}" role="${failed ? 'alert' : 'status'}">${icon(ring + (failed ? 'M6 6l4 4M10 6l-4 4' : 'M5.5 8.2l1.8 1.8 3.4-3.8'))}<span></span><button type="button" class="bare icon" aria-label="Close note">${icon('m4 4 8 8M12 4l-8 8')}</button></div>`);
    const note = notes.firstChild, words = note.querySelector('span'); let busy = false;
    words.textContent = text; note.lastChild.onclick = () => leave(note); note.left = failed ? Infinity : undo ? 10000 : 5000; note.keep = failed || !!undo;
    if (undo) {
      words.insertAdjacentHTML('afterend', '<button type="button">Undo</button>');
      words.nextSibling.onclick = async () => {
        if (busy) return;
        busy = true; note.left = Infinity;
        try { await undo(); leave(note); }
        catch { busy = false; note.left = Infinity; note.classList.add('failed'); note.querySelector('path').setAttribute('d', ring + 'M6 6l4 4M10 6l-4 4'); words.textContent = `${text}. Not undone, try again.`; stack(); }
      };
    }
    const live = [...notes.children].filter(n => !n.classList.contains('gone')), plain = live.filter(n => !n.keep && n != note);
    if (live.length > 3 && plain.length) leave(plain.at(-1));
    stack();
  }
})();

// A list works from the keyboard as it does in a desktop app. The list is one tab stop, and the focus is on a row, so
// that a screen reader hears it: arrows, Home and End move, Shift extends the selection, Space ticks, Enter opens the
// row's name, and Shift F10 or a right click opens its menu. Call it once for each table body. Escape goes one step
// back: help, menu and dialog close themselves, then the selection clears, then the search.
function listKeys(body) {
  const rows = () => [...body.children].filter(r => !r.matches('.fold')), box = r => r.querySelector('td:first-child input[type=checkbox]');
  const tick = (r, on) => { const b = box(r); if (b && b.checked != on) { b.checked = on; b.dispatchEvent(new Event('change', { bubbles: true })); } };
  let from = null;
  const at = r => { rows().forEach(x => x.tabIndex = -1); r.tabIndex = 0; };
  const ready = () => { body.querySelectorAll('a, button, input').forEach(e => e.tabIndex = -1); if (rows()[0] && !rows().some(r => r.tabIndex == 0)) at(rows()[0]); };
  const range = (a, b) => { const all = rows(), [i, j] = [all.indexOf(a), all.indexOf(b)].sort((x, y) => x - y); all.forEach((r, k) => tick(r, k >= i && k <= j)); };
  new MutationObserver(ready).observe(body, { childList: true }); ready();
  body.addEventListener('focusin', e => { const r = e.target.closest('tr'); if (r?.parentElement == body && !r.matches('.fold')) at(r); });
  body.addEventListener('keydown', e => {
    const r = e.target.closest('tr'), all = rows(), i = all.indexOf(r); if (i < 0) return;
    const go = { ArrowDown: i + 1, ArrowUp: i - 1, Home: 0, End: all.length - 1 }[e.key];
    if (go != null) { const next = all[Math.max(0, Math.min(all.length - 1, go))]; if (e.shiftKey && box(r)) { from ??= r; range(from, next); } else from = null; next.focus(); }
    else if (e.target != r) return;
    else if (e.key == ' ' && box(r)) tick(r, !box(r).checked);
    else if (e.key == 'Enter') r.querySelector('td.name a, td.name button')?.click();
    else if (e.key == 'ContextMenu' || (e.key == 'F10' && e.shiftKey)) r.querySelector('[popovertarget]')?.click();
    else if (e.key == 'Escape') { const search = document.querySelector('input[type=search]'), ticked = all.filter(x => box(x)?.checked); if (ticked.length) { ticked.forEach(x => tick(x, false)); from = null; } else if (search?.value) { search.value = ''; search.dispatchEvent(new Event('input', { bubbles: true })); } }
    else return;
    e.preventDefault();
  });
  let last = null;  // a click with Shift ticks everything between
  body.addEventListener('click', e => { const b = e.target.closest('td:first-child input[type=checkbox]'); if (!b) return; const r = b.closest('tr'), all = rows(); if (e.shiftKey && last && all.includes(last)) { const [i, j] = [all.indexOf(last), all.indexOf(r)].sort((x, y) => x - y); for (let k = i; k <= j; k++) tick(all[k], b.checked); } last = r; });
  // A right click on a link, or on text someone has selected, keeps the browser's own menu.
  body.addEventListener('contextmenu', e => { const r = e.target.closest('tr'), dots = r?.querySelector('[popovertarget]'); if (!dots || e.target.closest('a, input') || !getSelection().isCollapsed) return; e.preventDefault(); r.focus(); pointer = { x: e.clientX, y: e.clientY }; opener = dots; const menu = document.getElementById(dots.getAttribute('popovertarget')); menu.hidePopover(); setTimeout(() => menu.showPopover({ source: dots })); });
}
// Lets a person drag the left edge of a side panel: from 480 wide until only the navigation is free, 800 to start. A
// double click goes back to 800, arrows move it from the keyboard, and the width is remembered under `name`.
function resizable(panel, name) {
  panel.insertAdjacentHTML('beforeend', '<div class="edge" role="separator" tabindex="0" aria-orientation="vertical" aria-label="Width of the panel" aria-valuemin="480"></div>');
  const edge = panel.lastElementChild, most = () => innerWidth - (document.querySelector('.side')?.offsetWidth || 0), key = 'panel-width:' + name;
  const set = (width, keep = true) => {
    width = Math.round(Math.max(480, Math.min(most(), width))); panel.style.setProperty('--panel', width + 'px');
    edge.setAttribute('aria-valuenow', width); edge.setAttribute('aria-valuemax', most());
    if (keep) try { localStorage.setItem(key, width); } catch {}  // a browser can forbid storage
  };
  let stored; try { stored = +localStorage.getItem(key); } catch {}
  set(stored || 800, false);
  edge.onpointerdown = e => { edge.setPointerCapture(e.pointerId); edge.classList.add('held'); };
  edge.onpointermove = e => { if (edge.hasPointerCapture(e.pointerId)) set(innerWidth - e.clientX); };
  edge.onpointerup = edge.onpointercancel = () => edge.classList.remove('held');
  edge.ondblclick = () => set(800);
  edge.onkeydown = e => { const by = { ArrowLeft: 16, ArrowRight: -16 }[e.key]; if (by) { e.preventDefault(); set(panel.offsetWidth + by * (e.shiftKey ? 4 : 1)); } };
}

// Cmd K, or Ctrl K, goes to the page's search from anywhere outside a dialog.
addEventListener('keydown', e => { const search = document.querySelector('.subbar input[type=search]'); if (e.key.toLowerCase() == 'k' && (e.metaKey || e.ctrlKey) && search && !document.querySelector('dialog[open]')) { e.preventDefault(); search.focus(); search.select(); } });

// Runs a button's task, which may take time: a second press does nothing, and after 300 ms a spinner shows, so that
// quick work never flashes one. Returns what the task returns.
async function working(button, task) {
  if (button.dataset.working) return;
  button.dataset.working = 'yes'; const wait = setTimeout(() => button.setAttribute('aria-busy', 'true'), 300);
  try { return await task(); }
  finally { clearTimeout(wait); button.removeAttribute('aria-busy'); delete button.dataset.working; }
}

// Asks before leaving a page whose footer counts unsaved changes.
addEventListener('beforeunload', e => { if (document.querySelector('#unsaved:not([hidden]), #changed:not(:empty)')) e.preventDefault(); });

// Opens a menu at the button that was pressed, its right edge on the button's, or above it when there
// is no room below. One menu can serve every row. The browser closes it on Escape or a press outside.
let opener, pointer = null;  // pointer: where a right click asked for the menu
document.addEventListener('click', e => { opener = e.target.closest('[popovertarget]') || opener; }, true);
for (const menu of document.querySelectorAll('.drop')) {
  menu.addEventListener('toggle', e => {
    document.querySelector('button.on')?.classList.remove('on');
    if (e.newState != 'open') return;
    opener.classList.add('on');  // the button keeps its hover look while its menu is open
    const b = pointer ? { left: pointer.x, right: pointer.x + menu.offsetWidth, top: pointer.y, bottom: pointer.y - 4 } : opener.getBoundingClientRect(); pointer = null;
    const below = b.bottom + 4 + menu.offsetHeight < innerHeight;
    menu.style.top = (below ? b.bottom + 4 : b.top - 4 - menu.offsetHeight) + 'px';
    menu.style.left = Math.max(8, b.right - menu.offsetWidth) + 'px';
  });
  menu.addEventListener('click', () => menu.hidePopover());
}
