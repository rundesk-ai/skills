import { DeskError } from "./errors.js";

/** `un` is the hazard number carriers ask for; null when the glaze ships as ordinary goods. */
export const GLAZES = {
  CEL: { name: "Celadon", program: "stoneware", foodSafe: "yes", un: null },
  TEN: { name: "Tenmoku", program: "stoneware", foodSafe: "yes", un: null },
  SHI: { name: "Shino", program: "stoneware", foodSafe: "yes", un: null },
  MAT: { name: "Matt blue", program: "midfire", foodSafe: "no", un: "3077" },
  HON: { name: "Honey", program: "midfire", foodSafe: "yes", un: null },
};

const BUCKET_LITRES = 20;
const LOW_LITRES = 5;

export function findGlaze(code) {
  const glaze = GLAZES[code];
  if (!glaze) throw new DeskError(`no glaze ${code}`);
  return glaze;
}

export function pour(data, code, litres) {
  findGlaze(code);
  if (data.glazes[code] < litres) {
    throw new DeskError(`only ${data.glazes[code]} l of ${code} left`);
  }
  data.glazes[code] -= litres;
}

/** The supplier's delivery is in: the bucket is full again. */
export function refill(data, code) {
  findGlaze(code);
  data.glazes[code] = BUCKET_LITRES;
}

export function lowGlazes(data) {
  return Object.keys(GLAZES).filter((code) => data.glazes[code] < LOW_LITRES);
}

/** The CSV the supplier imports: what fills each low bucket again. */
export function orderList(data) {
  const rows = lowGlazes(data).map((code) => {
    const { name, un } = GLAZES[code];
    return [code, name, un ?? "", BUCKET_LITRES - data.glazes[code]].join(",");
  });
  return ["article,description,un_number,litres", ...rows].join("\n");
}
