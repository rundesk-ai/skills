#!/usr/bin/env node
// slugger 1.3.2
import { readFileSync } from "node:fs";
import { slugify } from "./slug.js";
import { VERSION } from "./version.js";

const args = process.argv.slice(2);
if (args[0] === "--version") {
  console.log(VERSION);
} else if (args.length) {
  console.log(slugify(args.join(" ")));
} else {
  for (const line of readFileSync(0, "utf8").split("\n")) {
    if (line.trim()) console.log(slugify(line));
  }
}
