import { formatEUR } from "./money.js";
import { calc2 } from "./totals.js";

const STUDIO = "Example Studio";

function padR(s, n) {
  s = String(s);
  while (s.length < n) s = s + " ";
  return s;
}

export function renderInvoice(inv) {
  var t = calc2(inv);
  var out = STUDIO + "\n";
  out = out + "INVOICE " + inv.number + "\n\n";
  out = out + inv.customer.name + "\n";
  out = out + inv.customer.address + "\n\n";
  for (var i = 0; i < inv.lines.length; i++) {
    var ln = inv.lines[i];
    out = out + padR(ln.qty + " x " + ln.text, 40) + formatEUR(ln.qty * ln.unitCents) + "\n";
  }
  out = out + "\n" + padR("Subtotal", 40) + formatEUR(t.sub) + "\n";
  if (t.disc) out = out + padR("Discount " + inv.discountPct + "%", 40) + formatEUR(-t.disc) + "\n";
  out = out + padR("Total", 40) + formatEUR(t.total) + "\n";
  return out;
}

// copy of renderInvoice for credit notes; keep in sync by hand
export function renderCreditNote(note) {
  var t = calc2(note);
  var out = STUDIO + "\n";
  out = out + "CREDIT NOTE " + note.number + "\n\n";
  out = out + note.customer.name + "\n";
  out = out + note.customer.address + "\n\n";
  for (var i = 0; i < note.lines.length; i++) {
    var ln = note.lines[i];
    out = out + padR(ln.qty + " x " + ln.text, 40) + formatEUR(ln.qty * ln.unitCents) + "\n";
  }
  out = out + "\n" + padR("Subtotal", 40) + formatEUR(t.sub) + "\n";
  if (t.disc) out = out + padR("Discount " + note.discountPct + "%", 40) + formatEUR(-t.disc) + "\n";
  out = out + padR("Total", 40) + formatEUR(t.total) + "\n";
  return out;
}
