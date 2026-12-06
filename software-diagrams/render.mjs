#!/usr/bin/env node
// Render Mermaid diagrams to SVG and PNG with a local Chromium browser, so the result can be looked at.
//
//   node render.mjs INPUT OUTDIR
// INPUT is a .mmd file (one diagram) or a .md file (every ```mermaid block, in order).
// Writes OUTDIR/<name>-<n>.svg and .png, and prints one line per diagram: ok, or the Mermaid error.
//
// Needs mermaid and puppeteer-core installed in a folder ($MERMAID_TOOLS, <this folder>/tools, or <repo>/tools/mermaid),
// and a Chromium browser: $DIAGRAM_BROWSER, or Chrome's headless shell under <tools>/browsers. It loads mermaid.min.js
// from disk; no network.
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { pathToFileURL, fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const candidates = [process.env.MERMAID_TOOLS, path.join(here, "tools"), path.resolve(here, "..", "tools", "mermaid")].filter(Boolean);
const tools = candidates.find((d) => fs.existsSync(path.join(d, "node_modules", "mermaid")));
if (!tools) {
  console.error("mermaid and puppeteer-core not found in", candidates.join(", "), "- see Setup in SKILL.md");
  process.exit(3);
}
const require = createRequire(path.join(tools, "package.json"));
const puppeteer = require("puppeteer-core");
const mermaidJs = require.resolve("mermaid/dist/mermaid.min.js");
// Default: Chrome's headless shell installed in the tools folder (never opens a window). Find the newest one.
function headlessShell(dir) {
  const root = path.join(dir, "browsers", "chrome-headless-shell");
  if (!fs.existsSync(root)) return null;
  const dirs = (d) => fs.readdirSync(d, { withFileTypes: true }).filter((e) => e.isDirectory()).map((e) => e.name);
  for (const ver of dirs(root).sort().reverse()) {   // skips the installer's .metadata file
    for (const sub of dirs(path.join(root, ver))) {
      for (const exe of ["chrome-headless-shell", "chrome-headless-shell.exe"]) {
        const p = path.join(root, ver, sub, exe);
        if (fs.existsSync(p)) return p;
      }
    }
  }
  return null;
}
const browserPath = process.env.DIAGRAM_BROWSER || headlessShell(tools);
if (!browserPath) {
  console.error("no browser: install Chrome's headless shell into the tools folder (see Setup in SKILL.md) or set DIAGRAM_BROWSER");
  process.exit(3);
}

const [input, outdir] = process.argv.slice(2);
if (!input || !outdir) { console.error("usage: node render.mjs INPUT(.mmd|.md) OUTDIR"); process.exit(2); }
const text = fs.readFileSync(input, "utf8");
const blocks = input.endsWith(".md")
  ? [...text.matchAll(/```mermaid\n([\s\S]*?)```/g)].map((m) => m[1])
  : [text];
if (!blocks.length) { console.error("no mermaid blocks in", input); process.exit(1); }
fs.mkdirSync(outdir, { recursive: true });
const base = path.basename(input).replace(/\.(md|mmd)$/, "");

const page_html = `<!doctype html><html><head><meta charset="utf-8">
<script src="${pathToFileURL(mermaidJs).href}"></script>
<style>body{margin:0;background:#fff;font-family:sans-serif} #out{display:inline-block;padding:16px}</style>
</head><body><div id="out"></div></body></html>`;
const tmpHtml = path.join(outdir, `.render-${process.pid}.html`);
fs.writeFileSync(tmpHtml, page_html);

const browser = await puppeteer.launch({
  executablePath: browserPath, headless: "new",
  args: ["--no-first-run", "--no-default-browser-check", "--disable-extensions", "--allow-file-access-from-files"],
});
let failed = 0;
try {
  const page = await browser.newPage();
  await page.setViewport({ width: 1800, height: 1200, deviceScaleFactor: 2 });
  await page.goto(pathToFileURL(tmpHtml).href);
  await page.waitForFunction(() => window.mermaid !== undefined, { timeout: 15000 });
  await page.evaluate(() => window.mermaid.initialize({ startOnLoad: false, securityLevel: "strict", theme: "default" }));
  for (let i = 0; i < blocks.length; i++) {
    const name = `${base}-${i + 1}`;
    const res = await page.evaluate(async (src, id) => {
      try {
        const { svg } = await window.mermaid.render(id, src);
        const out = document.getElementById("out");
        out.innerHTML = svg;
        const el = out.querySelector("svg");
        const natural = parseFloat(el.style.maxWidth) || el.viewBox.baseVal.width;  // Mermaid sets max-width to the natural width
        el.setAttribute("width", natural); el.style.maxWidth = "none";
        el.setAttribute("height", natural * el.viewBox.baseVal.height / el.viewBox.baseVal.width);
        return { ok: true, svg };
      } catch (e) {
        return { ok: false, error: String(e && e.message ? e.message : e) };
      }
    }, blocks[i], `d${i}`);
    if (!res.ok) { failed++; console.log(`${name}: ERROR ${res.error.split("\n").slice(0, 3).join(" | ")}`); continue; }
    fs.writeFileSync(path.join(outdir, `${name}.svg`), res.svg);
    const el = await page.$("#out");
    await el.screenshot({ path: path.join(outdir, `${name}.png`) });
    const box = await el.boundingBox();
    const w = Math.round(box.width), h = Math.round(box.height), ratio = w / h;
    // Read at page width (about 800 px), a diagram much wider than tall shrinks its text below reading size.
    const warn = ratio > 2.2 ? `  WARN wide: ${ratio.toFixed(1)}:1, text will be small at page width; try TB or split` :
                 w > 1400 ? `  WARN wide: ${w} px; text will be small at page width` : "";
    console.log(`${name}: ok ${w}x${h} -> ${path.join(outdir, name)}.png${warn}`);
  }
} finally {
  await browser.close();
  fs.rmSync(tmpHtml, { force: true });
}
process.exit(failed ? 1 : 0);
