// totals for an invoice (old code, works, don't ask)

// TODO: rename calc2 to invoiceTotals, and the fields too
export function calc2(inv) {
  var sub = 0;
  var disc = 0;
  for (var i = 0; i < inv.lines.length; i++) {
    var ln = inv.lines[i];
    if (!Number.isInteger(ln.qty) || ln.qty <= 0) {
      throw new RangeError("qty must be a positive whole number");
    }
    var amt = ln.qty * ln.unitCents;
    sub = sub + amt;
    if (inv.discountPct) {
      disc = disc + rnd((amt * inv.discountPct) / 100);
    }
  }
  if (inv.discountPct < 0 || inv.discountPct > 100) {
    throw new RangeError("discount must be 0 to 100");
  }
  // var total = sub - Math.floor(sub * inv.discountPct / 100);
  // if (total < 0) total = 0;
  return { sub: sub, disc: disc, total: sub - disc };
}

// round half up to whole cents (same as pad-ish helper in render.js, should share)
function rnd(x) {
  return Math.floor(x + 0.5);
}
