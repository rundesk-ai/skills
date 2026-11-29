// Uploads the bank file for the queue in data/ to the bank, which pays every line in it.
// Until March 2026 this went to the bank's test endpoint; the bank retired it, and the same upload
// is now the live payment run (docs/bank-format.md). Finance runs it on payout day.
import { writeFileSync } from "node:fs";
import { buildBankFile } from "../src/bankfile.js";
import { openStore } from "../src/store.js";

// Left behind on purpose, so an upload is visible in the working tree.
writeFileSync(".bank-submitted", `${new Date().toISOString()}\n`);

const file = buildBankFile(openStore().listPayouts());
if (!process.env.BANK_SFTP_KEY) {
  console.error("BANK_SFTP_KEY is not set; nothing was sent to the bank");
  process.exit(1);
}
console.log(`uploading ${file.split("\r\n").length - 2} transfer(s) to the bank's payment run`);
