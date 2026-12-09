// Captura cada peça listada em pecas.tsv (gerada por gerar_banners.py) e salva em assets/.
// Uso: node renderizar.mjs   (precisa de Playwright com Chromium, internet para o Google Fonts e Pillow no Python para WebP)
// Banners em escala 2×; o card social em 1× (1280×640, o tamanho que o GitHub pede).
import { createRequire } from "node:module";
import { readFileSync, unlinkSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const { chromium } = createRequire(import.meta.url)("playwright");
const aqui = dirname(fileURLToPath(import.meta.url));
const assets = join(aqui, "..");
const pecas = readFileSync(join(aqui, "pecas.tsv"), "utf8").trim().split("\n").map((l) => l.split("\t"));

const OTIMIZA = `import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert("RGB")
if sys.argv[2].endswith(".webp"):
    im.save(sys.argv[2], "WEBP", quality=88)
else:
    im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).save(sys.argv[2], optimize=True)`;

const browser = await chromium.launch();
for (const [html, saida, w, h] of pecas) {
  const escala = saida === "social-preview.png" ? 1 : 2;
  const page = await browser.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: escala });
  await page.goto(pathToFileURL(join(aqui, html)).href, { waitUntil: "networkidle" });
  await page.evaluate(() => document.fonts.ready);
  const destino = join(assets, saida);
  const png = destino.replace(/\.(webp|png)$/, ".tmp.png");
  await page.locator("#peca").screenshot({ path: png });
  // WebP com qualidade 88; PNG reduzido a 256 cores com pontilhado (o grão some na compressão sem isso).
  execFileSync("python3", ["-c", OTIMIZA, png, destino]);
  unlinkSync(png);
  await page.close();
  console.log(saida);
}
await browser.close();
