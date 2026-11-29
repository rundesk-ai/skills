// Checks dist/, what the package ships, rather than src/, which is all `npm test` sees: the built
// CLI runs, reports the version in package.json, slugs every title in test/fixtures as expected,
// and CHANGELOG.md has a heading for the version. Exits 1 naming each failure.
import { spawnSync } from "node:child_process";
import { readFileSync } from "node:fs";

const failures = [];
const run = (args, input) => spawnSync(process.execPath, ["dist/cli.js", ...args], { input, encoding: "utf8" });
const { version } = JSON.parse(readFileSync("package.json", "utf8"));

const reported = run(["--version"]);
if (reported.status !== 0) {
  failures.push(`dist/cli.js does not run: ${reported.stderr.trim().split("\n").find((l) => /Error/.test(l)) ?? reported.stderr.trim()}`);
} else {
  if (reported.stdout.trim() !== version) failures.push(`dist/cli.js --version says ${reported.stdout.trim()}, package.json says ${version}`);
  const titles = readFileSync("test/fixtures/titles.txt", "utf8");
  const expected = readFileSync("test/fixtures/expected-slugs.txt", "utf8").trim().split("\n");
  const got = run([], titles).stdout.trim().split("\n");
  expected.forEach((slug, i) => {
    if (got[i] !== slug) failures.push(`line ${i + 1}: expected ${slug}, dist gives ${got[i]}`);
  });
}
if (!new RegExp(`^## ${version.replace(/\./g, "\\.")} `, "m").test(readFileSync("CHANGELOG.md", "utf8"))) {
  failures.push(`CHANGELOG.md has no heading for ${version}`);
}
for (const f of failures) console.error(`verify-dist: ${f}`);
if (failures.length) process.exit(1);
console.log(`verify-dist: dist/ is ${version} and slugs every fixture`);
