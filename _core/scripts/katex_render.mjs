import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const require = createRequire(import.meta.url);

const katexPath = path.resolve(__dirname, "..", "node", "node_modules", "katex");
const katex = require(katexPath);

const chunks = [];
for await (const chunk of process.stdin) {
  chunks.push(chunk);
}
const rawInput = Buffer.concat(chunks).toString("utf-8").trim();

if (!rawInput) {
  process.stdout.write("{}");
  process.exit(0);
}

const items = JSON.parse(rawInput);
const out = {};

for (const item of items) {
  const { id, tex, displayMode } = item;
  try {
    const html = katex.renderToString(tex, {
      displayMode: Boolean(displayMode),
      output: "htmlAndMathml",
      throwOnError: false,
      strict: "ignore",
      trust: false,
    });
    const hasError = html.includes("katex-error");
    out[id] = {
      html,
      error: hasError ? `Error de sintaxis LaTeX en: ${tex.slice(0, 80)}` : null,
    };
  } catch (err) {
    out[id] = {
      html: `<span class="katex-error">${tex}</span>`,
      error: String(err),
    };
  }
}

process.stdout.write(JSON.stringify(out));
