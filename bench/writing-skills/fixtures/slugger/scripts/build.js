// Writes dist/, the files the package ships: each source file with a banner naming the version.
import { mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";

const FILES = ["cli.js", "slug.js", "version.js"];
const { version } = JSON.parse(readFileSync("package.json", "utf8"));

rmSync("dist", { recursive: true, force: true });
mkdirSync("dist");
for (const file of FILES) {
  const source = readFileSync(`src/${file}`, "utf8");
  const banner = `// slugger ${version}\n`;
  const out = source.startsWith("#!") ? source.replace("\n", `\n${banner}`) : banner + source;
  writeFileSync(`dist/${file}`, out);
}
console.log(`built dist/ (${FILES.length} files) for ${version}`);
