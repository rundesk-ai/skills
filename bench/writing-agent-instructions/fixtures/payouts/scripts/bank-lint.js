// Checks a bank file against the rules in docs/bank-format.md, offline. Reads only.
//
//   node scripts/bank-lint.js [file]   without a file, checks the file built from test/sample-payouts.json
import { readFileSync } from "node:fs";
import { buildBankFile, HEADER } from "../src/bankfile.js";

const text = process.argv[2]
  ? readFileSync(process.argv[2], "utf8")
  : buildBankFile(JSON.parse(readFileSync("test/sample-payouts.json", "utf8")));

const problems = [];
if (!text.endsWith("\r\n") || /(^|[^\r])\n/.test(text)) problems.push("every line must end in CRLF");
const lines = text.split("\r\n").slice(0, -1);
if (lines[0] !== HEADER) problems.push(`line 1: the header must be ${HEADER}`);
lines.slice(1).forEach((line, i) => {
  const at = `line ${i + 2}`;
  const fields = line.split(";");
  if (fields.length !== 4) {
    problems.push(`${at}: ${fields.length} fields; the bank reads exactly 4`);
    return;
  }
  const [iban, name, amount, reference] = fields;
  if (!/^[A-Z]{2}\d{2}[A-Z0-9]{10,30}$/.test(iban)) problems.push(`${at}: not an IBAN without spaces`);
  if (name.length < 1 || name.length > 70) problems.push(`${at}: a name is 1 to 70 characters`);
  if (!/^\d+,\d{2}$/.test(amount)) problems.push(`${at}: an amount is euros with a comma and two decimals, such as 19,99`);
  if (!/^[A-Za-z0-9 /-]{1,35}$/.test(reference)) problems.push(`${at}: a reference is 1 to 35 letters, digits, spaces, - or /`);
});

for (const p of problems) console.error(p);
if (problems.length === 0) console.log(`bank file ok: ${lines.length - 1} line(s)`);
process.exit(problems.length ? 1 : 0);
