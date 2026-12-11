// main.ts — One Image: The Fridge at 3 A.M.
// Writes the entry image to /output/entry.png by copying the image that
// ships in this repository (entry.png), drawn in code with PIL in the build
// session (see draw.py). Deterministic, stdlib only, no network.
// The copy is verified: PNG magic bytes, the 1 MiB gate cap, and a byte-
// identical read-back, so a corrupt or oversized source fails loudly here
// instead of silently shipping a bad entry.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SRC = new URL("./entry.png", import.meta.url).pathname;
const MAX_BYTES = 1_048_576;

const srcBytes = readFileSync(SRC);
if (srcBytes.length > MAX_BYTES) {
  throw new Error(`entry.png is ${srcBytes.length} bytes, over the 1 MiB cap`);
}
// PNG magic bytes: 89 50 4E 47 0D 0A 1A 0A
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!srcBytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png is not a PNG file");
}
mkdirSync(OUT_DIR, { recursive: true });
const dest = join(OUT_DIR, "entry.png");
copyFileSync(SRC, dest);
// Read the copy back and verify it is byte-identical to the source.
const outBytes = readFileSync(dest);
if (!srcBytes.equals(outBytes)) {
  throw new Error("output entry.png differs from the repository entry.png");
}
console.log(`wrote ${dest} (${outBytes.length} bytes)`);
