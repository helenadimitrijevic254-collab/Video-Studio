// SVG -> JPG (1080x1920). Aufruf: node werkstatt/render.js <svg-ordner> <ziel-ordner>
const { chromium } = require("playwright");
const fs = require("fs"); const path = require("path");
const [dir, out] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  fs.mkdirSync(out, { recursive: true });
  for (const f of fs.readdirSync(dir).filter((f) => f.endsWith(".svg")).sort()) {
    const svg = fs.readFileSync(path.join(dir, f), "utf8");
    await p.setContent(`<html><body style="margin:0;background:#000">${svg}<div style="position:absolute;inset:0;opacity:.08;mix-blend-mode:overlay;background-image:url(&quot;data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence baseFrequency='.9' numOctaves='2'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>&quot;)"></div></body></html>`);
    await p.screenshot({ path: path.join(out, f.replace(".svg", ".jpg")), type: "jpeg", quality: 90 });
  }
  await b.close();
})();
