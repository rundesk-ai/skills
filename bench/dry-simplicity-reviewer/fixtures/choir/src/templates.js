import { readFileSync } from "node:fs";
import { find } from "./records.js";

const folderLabelText = readFileSync(new URL("../templates/folder-label.txt", import.meta.url), "utf8");

/** Puts `values` in place of each {name} in a text. */
export function fill(text, values) {
  return text.replace(/{(\w+)}/g, (_, key) => values[key]);
}

export function folderLabel(data, memberId) {
  return fill(folderLabelText, find(data, "members", memberId));
}
