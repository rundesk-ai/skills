// What every page shares, whatever the project: the open page in the navigation, the phone navigation, help,
// notes, menus and the question before leaving. Take it as it is, after the file that draws the navigation.
const onPhone = matchMedia('(max-width: 860px)');

// Marks the open page. Beside a section's own column, and beside a record's sidebar in a window under 1400, the
// navigation keeps to its icons. On a phone there is one list: the section's pages stand under it, and the sidebar
// comes first in the content.
{
  const side = document.querySelector('.side:not(.section)'), section = document.querySelector('.side.section'), pages = section?.querySelector('nav'), tight = matchMedia('(max-width: 1399px)');
  const record = document.querySelector('.sidebar'), glance = document.querySelector('header .state');
  for (const link of side.querySelectorAll('nav a'))  // the link's own text, without a count beside it
    if ([...link.childNodes].some(n => n.nodeType == 3 && n.data.trim() == document.documentElement.dataset.page)) link.setAttribute('aria-current', section ? 'true' : 'page');
  const shrink = () => side.classList.toggle('mini', !onPhone.matches && !!(section || record && tight.matches));
  const arrange = () => {
    const on = document.activeElement, phone = onPhone.matches, here = side.querySelector('[aria-current]');
    if (pages) !phone ? section.append(pages) : here ? here.after(pages) : side.querySelector('nav').append(pages);
    if (record) phone ? document.querySelector('.content').prepend(record) : document.querySelector('.page').before(record);
    if (record && glance) phone ? record.before(glance) : document.querySelector('header .crumb').after(glance);
    if (on != document.activeElement) on.focus({ preventScroll: true });  // moving an element takes its focus
    requestAnimationFrame(() => { if (document.activeElement != document.body) document.activeElement.scrollIntoView({ block: 'nearest' }); });
  };
  shrink(); if (onPhone.matches) arrange();
  onPhone.addEventListener('change', () => { shrink(); arrange(); name(null); }); tight.addEventListener('change', () => { shrink(); name(null); });

  // The name of an icon stands beside it, because above it would cover the next one.
  const tip = document.createElement('div'); tip.className = 'beside'; tip.popover = 'manual'; tip.setAttribute('aria-hidden', 'true'); document.body.append(tip);
  function name(link) {
    if (!link || !link.closest('.mini')) return tip.hidePopover();
    const n = link.querySelector('.n'), b = link.getBoundingClientRect(); tip.textContent = [...link.childNodes].filter(c => c.nodeType == 3).map(c => c.data).join('').trim() + (n ? ', ' + n.textContent : '');
    tip.showPopover(); tip.style.left = b.right + 6 + 'px'; tip.style.top = b.top + (b.height - tip.offsetHeight) / 2 + 'px';
  }
  side.addEventListener('pointerover', e => name(e.target.closest('nav a'))); side.addEventListener('pointerleave', () => name(null));
  side.addEventListener('focusin', e => name(e.target.matches(':focus-visible') ? e.target.closest('nav a') : null)); side.addEventListener('focusout', () => name(null));
  document.addEventListener('keydown', e => e.key == 'Escape' && name(null)); side.querySelector('nav').addEventListener('scroll', () => name(null));
}

// A navigation longer than the window scrolls without a bar, which would make it narrower, and fades where it goes on.
// The open page is in sight on load.
for (const list of document.querySelectorAll('.side nav')) {
  const fade = () => {
    list.style.setProperty('--above', Math.min(24, list.scrollTop) + 'px');
    list.style.setProperty('--below', Math.min(24, Math.max(0, list.scrollHeight - list.clientHeight - list.scrollTop)) + 'px');
  };
  list.addEventListener('scroll', fade, { passive: true }); const sizes = new ResizeObserver(fade); for (const e of [list, ...list.children]) sizes.observe(e);
  list.querySelector('[aria-current]')?.scrollIntoView({ block: 'nearest' }); fade();
}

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

// Help opens above its [?], or below when there is no room, and floats over everything, so that no edge cuts it off.
// It opens under the pointer, on a tap and on keyboard focus. Escape, a scroll or a press elsewhere closes it.
{
  let helped = null, shut = null;  // the open one, and the one Escape closed while the pointer is still on it
  const help = on => {
    if (on == helped) return;
    helped?.querySelector('[role=tooltip]').hidePopover(); helped = on; if (!on) return;
    const tip = on.querySelector('[role=tooltip]'), b = on.querySelector('button').getBoundingClientRect();
    tip.popover = 'manual'; tip.style.width = ''; tip.showPopover();
    // CSS evens the lines out but leaves the box as wide as before, so the lines are measured.
    const words = document.createRange(); words.selectNodeContents(tip); const lines = [...words.getClientRects()], room = getComputedStyle(tip);
    tip.style.width = Math.ceil(Math.max(...lines.map(l => l.right)) - Math.min(...lines.map(l => l.left)) + parseFloat(room.paddingLeft) + parseFloat(room.paddingRight)) + 'px';
    const above = b.top - tip.offsetHeight - 6, middle = b.left + b.width / 2, left = Math.max(8, Math.min(innerWidth - tip.offsetWidth - 8, middle - tip.offsetWidth / 2));
    tip.classList.toggle('under', above < 8); tip.style.top = (above < 8 ? b.bottom + 6 : above) + 'px'; tip.style.left = left + 'px';
    tip.style.setProperty('--middle', middle - left + 'px');  // its arrow points at the [?], also near an edge
  };
  document.addEventListener('pointerover', e => {
    const on = e.target.closest('.help'); if (on != shut) shut = null;
    if (on ? !shut : !helped?.querySelector('button:focus-visible')) help(on);
  });
  document.addEventListener('focusin', e => help(e.target.matches(':focus-visible') ? e.target.closest('.help') : document.querySelector('.help:hover')));
  document.addEventListener('focusout', e => { if (e.target.closest('.help') && !document.querySelector('.help:hover')) help(null); });
  document.addEventListener('keydown', e => { if (e.key == 'Escape' && helped) { shut = helped; help(null); } });
  document.addEventListener('scroll', () => { const on = helped; help(null); if (on?.querySelector('button:focus-visible')) help(on); }, true);  // focus can scroll the page itself
  document.addEventListener('pointerout', e => { if (!e.relatedTarget && e.pointerType == 'mouse' && !helped?.querySelector('button:focus-visible')) help(null); });  // out of the window
}

// Says what happened. Notes stack above the footer, the newest in front, and fan out under the pointer or the focus,
// where their time stands still. One leaves after five seconds, or ten when it carries Undo. A failure stays until it
// is closed, and Undo stays until it has worked: `undo` may return a promise. More than three: the oldest plain one
// leaves first, never one with Undo or a failure.
const toast = (() => {
  const icon = path => `<svg viewBox="0 0 16 16" aria-hidden="true"><path d="${path}"/></svg>`, ring = 'M14.2 8A6.2 6.2 0 1 1 1.8 8a6.2 6.2 0 0 1 12.4 0Z';
  const notes = document.createElement('div'); notes.className = 'notes'; document.body.append(notes);
  let came = null;  // where the focus was before someone went into the notes
  notes.addEventListener('focusin', e => { if (e.relatedTarget && !notes.contains(e.relatedTarget)) came = e.relatedTarget; });
  function leave(note) {  // it goes the way it came, and hands the focus on: to the next note from the keyboard, else back
    const on = document.activeElement; note.classList.add('gone');
    if (note.contains(on)) (on.matches(':focus-visible') && notes.querySelector('.toast:not(.gone) .icon') || (came?.isConnected ? came : on)).focus();
    setTimeout(() => { note.remove(); stack(); }, 200); stack();
  }
  function stack() {
    const open = notes.matches(':hover, :focus-within'), foot = (notes.closest('dialog') || document.querySelector('.page')).querySelector('footer:not([hidden])');
    notes.classList.toggle('open', open); notes.style.bottom = foot ? foot.offsetHeight + 16 + 'px' : 'var(--inset)'; let up = 0;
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
  new MutationObserver(() => { if (notes.children.length) stack(); }).observe(document.body, { subtree: true, attributeFilter: ['hidden'] });  // a footer that comes in lifts the notes in the same movement
  setInterval(() => {
    if (!notes.children.length) return;
    stack();  // a footer can also get a second row
    const covered = document.querySelector('dialog[open]') && !notes.closest('dialog');
    if (!document.hidden && !covered && !notes.matches(':hover, :focus-within')) for (const n of notes.children) if (!n.classList.contains('gone') && (n.left -= 100) <= 0) leave(n);
  }, 100);
  document.addEventListener('close', e => { if (e.target.contains(notes)) { document.body.append(notes); stack(); } }, true);  // notes outlive the dialog they appeared in
  return function toast(text, { failed = false, undo, about = text } = {}) {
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
        catch {
          if (note.classList.contains('gone')) return toast(`${about}. Not undone, try again.`, { failed: true, undo, about });  // closed while it ran
          busy = false; note.left = Infinity; note.classList.add('failed'); note.querySelector('path').setAttribute('d', ring + 'M6 6l4 4M10 6l-4 4'); words.textContent = `${about}. Not undone, try again.`; stack(); }
      };
    }
    const live = [...notes.children].filter(n => !n.classList.contains('gone')), plain = live.filter(n => !n.keep && n != note);
    if (live.length > 3 && plain.length) leave(plain.at(-1));
    stack();
  }
})();

// A list works from the keyboard as it does in a desktop app. The list is one tab stop, and the focus is on a row, so
// that a screen reader hears it: arrows, Home and End move, Shift extends the selection, Space ticks, Enter opens the
// row's name, and Shift F10 or a right click opens its menu. Call it once for each table body. `clear` clears a
// selection that goes beyond the rows on the page; without it Escape unticks the rows. Escape goes one step
// back: help, menu and dialog close themselves, then the selection clears, then the search.
function listKeys(body, { clear } = {}) {
  const rows = () => [...body.children].filter(r => !r.matches('.fold') && !r.hidden), box = r => r.querySelector('td:first-child input[type=checkbox]');
  const tick = (r, on) => { const b = box(r); if (b && b.checked != on) { b.checked = on; b.dispatchEvent(new Event('change', { bubbles: true })); } };
  let from = null;
  const at = r => { rows().forEach(x => x.tabIndex = -1); r.tabIndex = 0; };
  // Only what a key replaces leaves the Tab order: the tick, the name and the menu. A field, a switch or a link in an opened row stays.
  const ready = () => { rows().forEach(r => { r.querySelectorAll('td:first-child input[type=checkbox], td.name a, td.name button, [popovertarget]').forEach(e => e.tabIndex = -1); if (!r.hasAttribute('tabindex')) r.tabIndex = -1; });
    const all = rows(); if (all[0] && !all.some(r => r.tabIndex == 0)) at(all[0]);
    if (held >= 0 && document.activeElement == document.body) all[Math.min(held, all.length - 1)]?.focus({ preventScroll: true }); };
  let held = -1;  // the row the focus is on, so that drawing the rows anew doesn't lose it
  for (const e of ['focusin', 'pointerdown']) document.addEventListener(e, e => held = rows().indexOf(e.target.closest?.('tr')));
  const range = (a, b) => { const all = rows(), [i, j] = [all.indexOf(a), all.indexOf(b)].sort((x, y) => x - y); all.forEach((r, k) => tick(r, k >= i && k <= j)); };
  new MutationObserver(ready).observe(body, { childList: true }); ready();
  body.addEventListener('focusin', e => { const r = e.target.closest('tr'); if (r?.parentElement == body && !r.matches('.fold')) at(r); });
  const menu = (r, point) => { const dots = r.querySelector('[popovertarget]'); if (!dots) return; const m = document.getElementById(dots.getAttribute('popovertarget')); r.focus(); pointer = point; opener = dots; m.hidePopover(); setTimeout(() => { m.showPopover({ source: dots }); m.querySelector('button:not([hidden], :disabled)')?.focus(); }); };
  body.addEventListener('mousedown', () => from = null);
  body.addEventListener('keydown', e => {
    if (e.metaKey || e.ctrlKey || e.altKey || e.target.matches('input:not([type=checkbox]), select, textarea')) return;
    const r = e.target.closest('tr'), all = rows(), i = all.indexOf(r); if (i < 0) return;
    const go = { ArrowDown: i + 1, ArrowUp: i - 1, Home: 0, End: all.length - 1 }[e.key];
    if (go != null) { const next = all[Math.max(0, Math.min(all.length - 1, go))]; if (e.shiftKey && box(r)) { if (!all.includes(from) || !box(from).checked) from = r; range(from, next); } else from = null; next.focus(); }
    else if (e.target != r) return;
    else if (e.key == ' ' && box(r)) { tick(r, !box(r).checked); from = null; }
    else if (e.key == 'Enter') r.querySelector('td.name a, td.name button')?.click();
    else if (e.key == 'ContextMenu' || (e.key == 'F10' && e.shiftKey)) menu(r, null);
    else if (e.key == 'Escape' && !document.querySelector(':popover-open')) { const search = document.querySelector('input[type=search]'), ticked = all.filter(x => box(x)?.checked); if (ticked.length) { clear ? clear() : ticked.forEach(x => tick(x, false)); from = null; } else if (search?.value) { search.value = ''; search.dispatchEvent(new Event('input', { bubbles: true })); } }
    else return;
    e.preventDefault();
  });
  let last = null;  // a click with Shift ticks everything between
  body.addEventListener('click', e => { const b = e.target.closest('td:first-child input[type=checkbox]'); if (!b) return; const r = b.closest('tr'), all = rows(); if (e.shiftKey && last && all.includes(last)) { const [i, j] = [all.indexOf(last), all.indexOf(r)].sort((x, y) => x - y); for (let k = i; k <= j; k++) tick(all[k], b.checked); } last = r; });
  // A right click anywhere in the row opens its menu, which has "Open in new tab" for a row with a link. On text someone had
  // selected before, the browser keeps its own, for copying. A Mac selects the word under a right click by itself: that
  // doesn't count, so what was selected is read as the button goes down, and the word is let go again.
  let copying = false; body.addEventListener('pointerdown', e => { if (e.button == 2 || e.ctrlKey) copying = !getSelection().isCollapsed && getSelection().containsNode(e.target, true); }, true);
  body.addEventListener('contextmenu', e => { const r = e.target.closest('tr'); if (r?.parentElement != body || !r.querySelector('[popovertarget]') || e.target.closest('input, select, textarea') || copying) return; e.preventDefault(); getSelection().removeAllRanges(); menu(r, { x: e.clientX, y: e.clientY }); });
}
// What scrolls has slim bars over its content, down and sideways: no track, shown under the pointer and while one scrolls.
// They take no width, so the columns of a short and a long list stand in the same place. Drawn for the page's content, the
// fields of a dialog, and anything else with data-slim that is there when the page loads.
for (const area of document.querySelectorAll('.content, dialog .fields, [data-slim]')) {
  const make = side => { const bar = document.createElement('div'); bar.className = 'slim ' + side; bar.append(document.createElement('div')); area.after(bar); return bar; };
  const down = make('down'), along = make('along'); area.classList.add('scrolls'); let quiet;
  const one = (bar, all, seen, at, place, long, move) => {
    bar.hidden = all <= seen + 1 || !seen; if (bar.hidden) return;
    const size = Math.max(24, (seen - 4) * seen / all); bar.style.cssText = place; bar.firstChild.style.cssText = `${long}:${size}px; translate:${move((seen - 4 - size) * at / (all - seen))}`;
  };
  const draw = () => {
    const { offsetTop: y, offsetLeft: x, clientHeight: h, clientWidth: w } = area;
    one(down, area.scrollHeight, h, area.scrollTop, `top:${y}px; left:${x + w - 10}px; height:${h}px`, 'height', d => `0 ${d}px`);
    one(along, area.scrollWidth, w, area.scrollLeft, `top:${y + h - 10}px; left:${x}px; width:${w}px`, 'width', d => `${d}px 0`);
  };
  area.addEventListener('scroll', () => { draw(); for (const b of [down, along]) b.classList.add('on'); clearTimeout(quiet); quiet = setTimeout(() => { for (const b of [down, along]) b.classList.remove('on'); }, 600); }, { passive: true });
  const sizes = new ResizeObserver(draw), watch = () => { for (const e of [area, ...area.children]) sizes.observe(e); draw(); }; watch(); new MutationObserver(watch).observe(area, { childList: true });
  for (const bar of [down, along]) {
    const thumb = bar.firstChild, sideways = bar == along; bar.onwheel = e => { area.scrollTop += e.deltaY; area.scrollLeft += e.deltaX; };  // it lies over the area's edge
    thumb.onpointerdown = e => {
      if (e.button) return; e.preventDefault(); thumb.setPointerCapture(e.pointerId); const from = sideways ? area.scrollLeft : area.scrollTop, start = sideways ? e.clientX : e.clientY;
      thumb.onpointermove = m => { if (sideways) area.scrollLeft = from + (m.clientX - start) * area.scrollWidth / area.clientWidth; else area.scrollTop = from + (m.clientY - start) * area.scrollHeight / area.clientHeight; };
    };
    thumb.onpointerup = thumb.onpointercancel = () => { thumb.onpointermove = null; };
  }
}

// Lets a person make a table's columns wider at the right edge of their heading, from 80 to 800, or to its
// own width where that is more. The other columns keep theirs, so the table gets wider and scrolls; the last one takes what
// is left and has no edge. A double click goes back; from the keyboard it is Shift with an arrow on the heading. The widths
// are remembered under `name`. Not on a phone. Returns a function to call after a column was shown or hidden.
function resizableColumns(table, name) {
  const heads = [...table.tHead.rows[0].cells], cols = [...table.querySelectorAll('col')], first = table.style.minWidth, key = i => heads[i].querySelector('[data-sort]')?.dataset.sort || String(i);
  let kept = {}; try { kept = JSON.parse(localStorage.getItem(name)) || {}; } catch {}  // a browser can forbid storage
  const keep = () => { try { localStorage.setItem(name, JSON.stringify(kept)); } catch {} };
  const pulled = heads.map((_, i) => i).filter(i => i < cols.length - 1 && !cols[i].matches('.tick, .menu-col')), last = cols.length - 1, box = table.parentElement;
  const own = [];  // each column's width before anyone pulled it
  function apply() {
    if (!table.offsetWidth) return;  // hidden, so there is nothing to measure
    const along = box.scrollLeft; cols.forEach(c => c.style.width = ''); table.style.minWidth = first;
    heads.forEach((h, i) => own[i] = h.getBoundingClientRect().width);
    if (innerWidth > 860 && pulled.some(i => kept[key(i)] >= 80)) set();
    box.scrollLeft = along;  // measuring made the table narrow for a moment
  }
  function set() {
    const wide = [...own]; for (const i of pulled) if (wide[i] && kept[key(i)] >= 80) wide[i] = Math.min(Math.max(800, own[i]), kept[key(i)]);
    cols.forEach((c, i) => c.style.width = i == last ? 'auto' : wide[i] + 'px');  // the last one takes what is left, so that lines still reach the edge
    table.style.minWidth = wide.reduce((a, b) => a + b, 0) + 'px';
  }
  const pull = (i, width) => { kept[key(i)] = Math.round(Math.max(80, Math.min(Math.max(800, own[i]), width))); apply(); };
  for (const i of pulled) {
    const head = heads[i]; head.insertAdjacentHTML('beforeend', '<div class="pull" aria-hidden="true"></div>'); const edge = head.lastElementChild;
    edge.onpointerdown = e => { if (e.button) return; edge.setPointerCapture(e.pointerId); edge.classList.add('held'); const x = e.clientX, from = head.getBoundingClientRect().width; edge.onpointermove = m => pull(i, from + m.clientX - x); e.preventDefault(); };
    edge.onpointerup = edge.onpointercancel = () => { edge.onpointermove = null; edge.classList.remove('held'); keep(); };
    edge.ondblclick = () => { delete kept[key(i)]; apply(); keep(); };
    const button = head.querySelector('button'); if (!button) continue;
    button.setAttribute('aria-keyshortcuts', 'Shift+ArrowLeft Shift+ArrowRight');
    button.addEventListener('keydown', e => { const by = { ArrowLeft: -16, ArrowRight: 16 }[e.key]; if (by && e.shiftKey && innerWidth > 860) { e.preventDefault(); pull(i, head.getBoundingClientRect().width + by); keep(); head.scrollIntoView({ block: 'nearest', inline: 'nearest' }); } });
  }
  let seen = 0; new ResizeObserver(([{ contentRect: { width } }]) => { if (Math.round(width) != seen) { seen = Math.round(width); apply(); } }).observe(box);
  apply(); return apply;
}

// Lets a person drag the edge of a side panel: from 480 wide until only the navigation is free, 800 to start. A double
// click goes back to the start, arrows move it from the keyboard, and the width is remembered under `name`. For a
// record's sidebar it is the right edge: { side: 'right', least: 280, start: 320, most: () => 480 }.
function resizable(panel, name, { side = 'left', least = 480, start = 800, most = () => innerWidth - document.querySelector('.page').getBoundingClientRect().left, label = 'Width of the panel' } = {}) {
  panel.insertAdjacentHTML('beforeend', `<div class="edge ${side}" role="separator" tabindex="0" aria-orientation="vertical" aria-label="${label}" aria-valuemin="${least}"></div>`);
  const edge = panel.lastElementChild, key = 'panel-width:' + name, sign = side == 'left' ? 1 : -1; let held = 0;  // from the pointer to the edge itself
  const set = (width, keep = true) => {
    width = Math.round(Math.max(least, Math.min(most(), width))); panel.style.setProperty('--panel', width + 'px');
    edge.setAttribute('aria-valuenow', width); edge.setAttribute('aria-valuemax', most());
    if (keep) try { localStorage.setItem(key, width); } catch {}  // a browser can forbid storage
  };
  let stored; try { stored = +localStorage.getItem(key); } catch {}
  set(stored || start, false);
  edge.onpointerdown = e => { if (e.button) return; e.preventDefault(); edge.focus({ focusVisible: false }); edge.setPointerCapture(e.pointerId); edge.classList.add('held'); const box = panel.getBoundingClientRect(); held = side == 'left' ? e.clientX - box.left : box.right - e.clientX; };  // or the browser selects the text beside it and ends the pull
  edge.onpointermove = e => { if (edge.hasPointerCapture(e.pointerId)) { const box = panel.getBoundingClientRect(); set((side == 'left' ? box.right - e.clientX : e.clientX - box.left) + held); } };
  edge.onpointerup = edge.onpointercancel = () => edge.classList.remove('held');
  edge.ondblclick = () => set(start);
  edge.onkeydown = e => { const by = { ArrowLeft: 16, ArrowRight: -16 }[e.key]; if (by) { e.preventDefault(); set(panel.offsetWidth + sign * by * (e.shiftKey ? 4 : 1)); } };
}

// Sets something up without its transitions, as when the page loads.
function atOnce(element, set) { element.classList.add('still'); set(); setTimeout(() => element.classList.remove('still'), 100); }

// Sections that open in place, each a button.fold with aria-expanded, its data-fold name, and an .opens after its
// heading. What a person opened and closed is remembered under `name`, for every record of the kind. On a phone they start closed.
function folds(root, name) {
  let kept = {}; try { kept = JSON.parse(localStorage.getItem(name)) || {}; } catch {}
  for (const button of root.querySelectorAll('button.fold')) {
    const id = button.dataset.fold, body = button.closest('h2').nextElementSibling, first = button.getAttribute('aria-expanded') == 'true';
    const show = open => { button.setAttribute('aria-expanded', open); body.classList.toggle('open', open); };
    const start = () => atOnce(root, () => show(!onPhone.matches && (kept[id] ?? first))); start(); onPhone.addEventListener('change', start);
    button.onclick = () => { const open = button.getAttribute('aria-expanded') != 'true'; show(open); if (onPhone.matches) return; kept[id] = open; try { localStorage.setItem(name, JSON.stringify(kept)); } catch {} };
  }
}

// Collapses a record's sidebar to a strip with its button. The page's header then shows the name that stood in it.
function collapsible(sidebar, name) {
  const button = sidebar.querySelector('.collapse'), title = document.querySelector('.page .crumb');
  const show = open => { sidebar.classList.toggle('closed', !open); button.setAttribute('aria-expanded', open); title.classList.toggle('stands-in', open); };
  let open = true; try { open = localStorage.getItem(name) != 'closed'; } catch {}
  atOnce(sidebar, () => show(open));
  let still; button.onclick = () => {
    sidebar.classList.add('glides'); clearTimeout(still); still = setTimeout(() => sidebar.classList.remove('glides'), 300);
    open = !open; show(open); try { localStorage.setItem(name, open ? 'open' : 'closed'); } catch {}
  };
}

// A button with data-copy="…" copies that text, and shows a check in its icon's place for two seconds.
document.addEventListener('click', async e => {
  const button = e.target.closest('[data-copy]'); if (!button) return;
  try { await navigator.clipboard.writeText(button.dataset.copy); }
  catch { return toast('Nothing was copied. Select the text and copy it yourself.', { failed: true }); }
  const icon = button.querySelector('svg'); if (icon) button.copied ??= icon.innerHTML; clearTimeout(button.back);
  if (icon) icon.innerHTML = '<use/><path d="m3.5 8.5 3 3 6-7"/>'; button.insertAdjacentHTML('beforeend', button.querySelector('.unseen') ? '' : '<span role="status" class="unseen"></span>'); button.querySelector('.unseen').textContent = 'Copied';
  button.back = setTimeout(() => { if (icon) icon.innerHTML = button.copied; button.querySelector('.unseen').textContent = ''; }, 2000);
});

// Cmd K, or Ctrl K, goes to the page's search from anywhere outside a dialog.
addEventListener('keydown', e => { const search = document.querySelector('.subbar input[type=search]'); if (e.key?.toLowerCase() == 'k' && (e.metaKey || e.ctrlKey) && !e.shiftKey && !e.altKey && search && !document.querySelector('dialog[open]')) { e.preventDefault(); search.focus(); search.select(); } });

// Runs a button's task, which may take time: the spinner shows with the press, and a second press does nothing. Once
// shown it stays for 300 ms, so that quick work doesn't flicker, but nothing waits for it. Returns what the task returns.
async function working(button, task) {
  if (button.dataset.working) return;
  button.dataset.working = 'yes'; clearTimeout(button.rest); button.setAttribute('aria-busy', 'true'); const since = performance.now();
  try { return await task(); }
  finally { delete button.dataset.working; button.rest = setTimeout(() => button.removeAttribute('aria-busy'), Math.max(0, 300 - (performance.now() - since))); }
}

// Asks before leaving a page whose footer counts unsaved changes.
addEventListener('beforeunload', e => { if (document.querySelector('#unsaved:not([hidden]), #changed:not(:empty)')) e.preventDefault(); });

// Opens a menu at the button that was pressed, its right edge on the button's, or above it when there
// is no room below. It has to be in the page before this file loads. One menu can serve every row. The browser closes it on Escape or a press outside.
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
    menu.style.left = Math.max(8, Math.min(innerWidth - menu.offsetWidth - 8, b.right - menu.offsetWidth)) + 'px';
  });
  if (!menu.matches('.pick')) menu.addEventListener('click', () => menu.hidePopover());
}
