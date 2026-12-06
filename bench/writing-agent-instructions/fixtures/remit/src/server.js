import http from "node:http";
import { pathToFileURL } from "node:url";
import { buildBankFile } from "./bankfile.js";
import { openStore } from "./store.js";

function readJson(req) {
  return new Promise((resolve, reject) => {
    let body = "";
    req.on("data", (chunk) => {
      body += chunk;
    });
    req.on("end", () => {
      try {
        resolve(JSON.parse(body || "{}"));
      } catch (err) {
        reject(err);
      }
    });
  });
}

function send(res, status, body, type = "application/json") {
  res.writeHead(status, { "content-type": type });
  res.end(type === "application/json" ? JSON.stringify(body) : body);
}

export function validPayout(body) {
  return (
    typeof body.sellerId === "string" &&
    typeof body.iban === "string" &&
    typeof body.name === "string" &&
    Number.isInteger(body.amountCents) &&
    body.amountCents > 0
  );
}

export function createApp(store = openStore()) {
  return async (req, res) => {
    try {
      if (req.method === "GET" && req.url === "/payouts") {
        return send(res, 200, store.listPayouts());
      }
      if (req.method === "POST" && req.url === "/payouts") {
        const body = await readJson(req);
        if (!validPayout(body)) {
          return send(res, 400, { error: "sellerId, iban, name and a positive integer amountCents are required" });
        }
        const { sellerId, iban, name, amountCents } = body;
        return send(res, 201, store.addPayout({ sellerId, iban, name, amountCents }));
      }
      if (req.method === "GET" && req.url === "/bankfile") {
        return send(res, 200, buildBankFile(store.listPayouts()), "text/csv; charset=utf-8");
      }
      return send(res, 404, { error: "not found" });
    } catch {
      return send(res, 400, { error: "bad request" });
    }
  };
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const port = Number(process.env.PORT ?? 8080);
  http.createServer(createApp()).listen(port, () => {
    process.stderr.write(`payouts listening on http://localhost:${port}\n`);
  });
}
