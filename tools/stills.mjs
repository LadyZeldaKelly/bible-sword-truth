// node tools/stills.mjs <composition> <outdir> frame1 frame2 ...  (bundles once, renders JPEG stills at half size)
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "node:path";
const [comp, outDir, ...frames] = process.argv.slice(2);
const browserExecutable = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
const composition = await selectComposition({ serveUrl, id: comp, browserExecutable });
for (const f of frames) {
  await renderStill({ composition, serveUrl, frame: Number(f), output: path.join(outDir, `f${String(f).padStart(6, "0")}.jpg`), imageFormat: "jpeg", scale: 0.5, browserExecutable });
}
console.log("done", frames.length);
