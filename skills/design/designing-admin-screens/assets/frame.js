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

// Says what happened, in place of the note before it. A success leaves after five seconds, or ten when it
// carries Undo, but not while someone is on it. A failure stays until it is closed, and Undo stays until it
// has worked: `undo` may return a promise.
function toast(text, { failed = false, undo } = {}) {
  let busy = false, keep = false;
  document.querySelector('.toast')?.remove();
  const go = () => { note.classList.add('gone'); setTimeout(() => note.remove(), 200); };  // it leaves the way it came
  const place = document.activeElement.closest('dialog[open]') || document.querySelector('dialog[open]') || document.body;  // a dialog covers what is outside it
  place.insertAdjacentHTML('beforeend', `<div class="toast ${failed ? 'failed' : ''}" role="${failed ? 'alert' : 'status'}"><span></span></div>`);
  const note = document.querySelector('.toast'), foot = (place == document.body ? document.querySelector('.page') : place).querySelector('footer:not([hidden])');
  note.firstChild.textContent = text; note.style.bottom = (foot ? foot.offsetHeight : 0) + 16 + 'px';
  if (failed || undo) {
    note.insertAdjacentHTML('beforeend', `<button type="button">${undo ? 'Undo' : 'Close'}</button>`);
    note.lastChild.onclick = async () => {
      if (busy) return;
      busy = true;
      try { await undo?.(); go(); }
      catch { busy = false; keep = true; note.classList.add('failed'); note.firstChild.textContent = `${text}. Not undone, try again.`; }
    };
  }
  const leave = () => keep ? 0 : busy || note.matches(':hover, :focus-within') ? setTimeout(leave, 1000) : go();
  if (!failed) setTimeout(leave, undo ? 10000 : 5000);
}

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
let opener;
document.addEventListener('click', e => { opener = e.target.closest('[popovertarget]') || opener; }, true);
for (const menu of document.querySelectorAll('.drop')) {
  menu.addEventListener('toggle', e => {
    document.querySelector('button.on')?.classList.remove('on');
    if (e.newState != 'open') return;
    opener.classList.add('on');  // the button keeps its hover look while its menu is open
    const b = opener.getBoundingClientRect(), below = b.bottom + 4 + menu.offsetHeight < innerHeight;
    menu.style.top = (below ? b.bottom + 4 : b.top - 4 - menu.offsetHeight) + 'px';
    menu.style.left = Math.max(8, b.right - menu.offsetWidth) + 'px';
  });
  menu.addEventListener('click', () => menu.hidePopover());
}
