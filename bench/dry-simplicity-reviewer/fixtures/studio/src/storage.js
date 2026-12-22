import { readFileSync, renameSync, writeFileSync } from "node:fs";

/** What a place to keep the studio's data has to offer. */
export class Storage {
  load() {
    throw new Error(`${this.constructor.name} does not implement load`);
  }

  save(_data) {
    throw new Error(`${this.constructor.name} does not implement save`);
  }
}

export class FileStorage extends Storage {
  constructor({ path }) {
    super();
    this.path = path;
  }

  load() {
    return JSON.parse(readFileSync(this.path, "utf8"));
  }

  save(data) {
    // Written next to the file first, so a full disk cannot leave half a data file.
    const next = `${this.path}.next`;
    writeFileSync(next, JSON.stringify(data, null, 1));
    renameSync(next, this.path);
  }
}

const backends = new Map([["file", FileStorage]]);

export function createStorage(kind, options) {
  const Backend = backends.get(kind);
  if (!Backend) {
    throw new Error(`unknown storage "${kind}", expected one of ${[...backends.keys()].join(", ")}`);
  }
  return new Backend(options);
}
