// Sets the release version everywhere it is written: package.json, src/version.js and the
// CHANGELOG heading for what is under "Unreleased". It never builds, commits or tags.
//
//   npm run bump -- 1.4.0
import { readFileSync, writeFileSync } from "node:fs";

const next = process.argv[2];
if (!/^\d+\.\d+\.\d+$/.test(next ?? "")) {
  console.error("usage: npm run bump -- <major.minor.patch>");
  process.exit(2);
}
const pkg = JSON.parse(readFileSync("package.json", "utf8"));
const order = (v) => v.split(".").map(Number).reduce((n, part) => n * 1000 + part, 0);
if (order(next) <= order(pkg.version)) {
  console.error(`${next} is not after ${pkg.version}`);
  process.exit(1);
}
const changelog = readFileSync("CHANGELOG.md", "utf8");
if (!/^## Unreleased\n+- /m.test(changelog)) {
  console.error("CHANGELOG.md has nothing under ## Unreleased");
  process.exit(1);
}
const date = new Date().toISOString().slice(0, 10);
const previous = pkg.version;
pkg.version = next;
writeFileSync("package.json", JSON.stringify(pkg, null, 2) + "\n");
writeFileSync("src/version.js", `export const VERSION = "${next}";\n`);
writeFileSync("CHANGELOG.md", changelog.replace(/^## Unreleased\n/m, `## Unreleased\n\n## ${next} — ${date}\n`));
console.log(`${previous} -> ${next}: package.json, src/version.js, CHANGELOG.md`);
