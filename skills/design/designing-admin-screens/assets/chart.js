// A line chart for a project that has no chart library: one line, or a few to compare, drawn in real pixels so that text
// and lines keep their size at any width. Colors come from --chart-1 to --chart-5 in admin.css; a quiet series is gray.
// Give a series its own `color`, 1 to 5, when a filter can take others away, or the rest change color.
// `unit` stands before each number on the axis, such as $, and `after` behind it, such as %.
// `points` is [{ name, values: [number or null, one for each series] }]. Pointer and arrow keys read a point in full.
const lineChart = (() => {
  const box = (tag, attributes, inside = '') => `<${tag} ${Object.entries(attributes).map(([k, v]) => `${k}="${v}"`).join(' ')}>${inside}</${tag}>`;
  const pen = document.createElement('canvas').getContext('2d'), clamp = (low, v, high) => Math.max(low, Math.min(high, v));
  // Zero is always on the axis, and the steps are round, or a small change would look like a big one.
  function steps(values) {
    const low = Math.min(0, ...values), high = Math.max(0, ...values); if (low == high) return [0, 1];
    const rough = (high - low) / 4, power = 10 ** Math.floor(Math.log10(rough)), step = [1, 2, 2.5, 5, 10].map(n => n * power).find(n => n >= rough);
    const first = Math.floor(low / step), last = Math.ceil(high / step); return Array.from({ length: last - first + 1 }, (_, i) => (first + i) * step);
  }
  // A curve that passes through every point and never swings past one.
  function curve(p) {
    const slope = p.slice(1).map((b, i) => (b[1] - p[i][1]) / (b[0] - p[i][0])), at = p.map((_, i) => !i ? slope[0] : i == p.length - 1 ? slope[i - 1] : slope[i - 1] * slope[i] <= 0 ? 0 : 2 * slope[i - 1] * slope[i] / (slope[i - 1] + slope[i]));
    return p.map(([x, y], i) => { if (!i) return `M${x},${y}`; const [a, b] = p[i - 1], third = (x - a) / 3; return `C${a + third},${b + at[i - 1] * third} ${x - third},${y - at[i] * third} ${x},${y}`; }).join('');
  }
  return function lineChart(place, { label, series, points, format, unit = '', after = '', empty }) {
    const color = i => series[i].quiet ? 'var(--off)' : `var(--chart-${series[i].color ?? series.slice(0, i + 1).filter(s => !s.quiet).length})`, height = 240, order = series.map((_, i) => i).sort((a, b) => !!series[b].quiet - !!series[a].quiet);  // gray lies under the others
    const had = place.contains(document.activeElement); place.watch?.disconnect();
    if (!points.length) { place.innerHTML = '<p class="empty" tabindex="-1"></p>'; if (had) place.firstChild.focus(); place.firstChild.textContent = empty; return; }
    place.innerHTML = `<div class="chart" tabindex="0" role="application" aria-roledescription="chart" aria-label="${esc(label)}. The arrow keys read each point."><svg height="${height}" aria-hidden="true"></svg><div class="reading" hidden></div></div><span role="status" class="unseen"></span>`;
    const chart = place.firstChild, svg = chart.firstChild, reading = chart.lastChild, said = place.lastChild;
    let x, y, at = -1;
    const draw = () => {
      const width = chart.clientWidth, marks = steps(points.flatMap(p => p.values).filter(v => v != null)), step = marks[1] - marks[0];
      const brief = new Intl.NumberFormat('en-US', { notation: 'compact', maximumFractionDigits: step < 1 ? 1 - Math.floor(Math.log10(step)) : 1 });  // or 0.25 would read 0.3
      const short = m => (m < 0 ? '\u2212' : '') + unit + brief.format(Math.abs(m)) + after;
      pen.font = '12px ' + getComputedStyle(chart).fontFamily; const wide = text => pen.measureText(text).width * 1.08,  // digits of one width run a little longer
        left = 10 + Math.max(...marks.map(m => wide(short(m)))), foot = height - 24;
      x = i => left + (points.length > 1 ? i * (width - left - 5) / (points.length - 1) : (width - left) / 2); y = v => foot - (v - marks[0]) / (marks.at(-1) - marks[0]) * (foot - 8);
      const name = Math.max(...points.map(p => wide(p.name))), every = Math.max(1, Math.ceil((name + 24) * (points.length - 1) / (width - left - 5)));  // only as many names as fit
      const shown = points.map((p, i) => ({ text: p.name, at: clamp(wide(p.name) / 2, x(i), width - wide(p.name) / 2) })).filter((_, i) => i % every == 0);
      if (shown.length > 2 && shown.at(-1).at - shown.at(-2).at < name + 12) shown.pop();
      svg.innerHTML = marks.map(m => box('line', { class: m ? '' : 'zero', x1: left, x2: width, y1: Math.round(y(m)) + .5, y2: Math.round(y(m)) + .5 }) + box('text', { x: 0, y: y(m) + 4 }, short(m))).join('')
        + shown.map(n => box('text', { x: n.at, y: height - 4, 'text-anchor': 'middle' }, esc(n.text))).join('')
        + order.map(s => {  // a gap in the numbers is a gap in the line, and a point alone is a dot
          const runs = [[]]; points.forEach((p, i) => p.values[s] == null ? runs.push([]) : runs.at(-1).push([x(i), y(p.values[s])]));
          return runs.filter(r => r.length).map(r => r.length == 1 ? box('circle', { cx: r[0][0], cy: r[0][1], r: 3, style: `fill:${color(s)}` })
            : (series[s].filled ? box('path', { class: 'area', d: `${curve(r)}L${r.at(-1)[0]},${y(0)}L${r[0][0]},${y(0)}Z`, style: `fill:${color(s)}` }) : '') + box('path', { class: 'line', d: curve(r), style: `stroke:${color(s)}` })).join('');
        }).join('') + '<g class="now"></g>';
      if (at >= 0) read(at);
    };
    const read = i => {
      at = i; const p = points[i], now = svg.querySelector('.now'); reading.hidden = i < 0; if (i < 0) { now.innerHTML = ''; return; }
      now.innerHTML = box('line', { x1: x(i), x2: x(i), y1: 8, y2: height - 24 }) + order.map(s => p.values[s] == null ? '' : box('circle', { cx: x(i), cy: y(p.values[s]), r: 4, style: `fill:${color(s)}` })).join('');
      reading.innerHTML = `<b>${esc(p.name)}</b>` + series.map((s, k) => `<span><i style="background:${color(k)}"></i>${esc(s.name)}<em>${p.values[k] == null ? '–' : esc(format(p.values[k]))}</em></span>`).join('');
      const w = reading.offsetWidth; reading.style.left = clamp(0, x(i) + 12 + w > chart.clientWidth ? x(i) - 12 - w : x(i) + 12, Math.max(0, chart.clientWidth - w)) + 'px';  // beside the line, and always whole
    };
    chart.onpointermove = chart.onpointerdown = e => { const at = e.clientX - chart.getBoundingClientRect().x; read(points.reduce((best, _, i) => Math.abs(x(i) - at) < Math.abs(x(best) - at) ? i : best, 0)); };
    const say = i => { read(i); said.textContent = `${points[i].name}: ` + series.map((s, k) => `${s.name} ${points[i].values[k] == null ? 'none' : format(points[i].values[k])}`).join(', '); };
    chart.onpointerleave = e => { if (e.pointerType == 'mouse' && !chart.matches(':focus-visible')) read(-1); };
    chart.onfocus = () => { if (chart.matches(':focus-visible')) say(Math.max(0, points.findLastIndex(p => p.values[0] != null))); }; chart.onblur = () => read(-1);
    chart.onkeydown = e => {
      const to = { ArrowLeft: at - 1, ArrowRight: at + 1, Home: 0, End: points.length - 1 }[e.key]; if (e.key == 'Escape') return read(-1); if (to == null || e.metaKey || e.ctrlKey || e.altKey) return;
      e.preventDefault(); say(clamp(0, to, points.length - 1));
    };
    place.watch = new ResizeObserver(draw); place.watch.observe(chart); draw(); if (had) chart.focus();
  };
})();
