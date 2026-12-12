// main.ts — One Image: The Fridge at 3 A.M.
// Writes the entry image to /output/entry.png by copying the image that
// ships in this repository (entry.png), drawn in code with PIL in the build
// session (see draw.py). Deterministic, stdlib only, no network.
// The copy is verified: PNG magic bytes, IHDR dimensions (exactly
// 1024x1024), the 1 MiB gate cap, and a byte-identical read-back, so a
// corrupt, wrongly sized, or oversized source fails loudly here instead
// of silently shipping a bad entry.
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
// IHDR is the first chunk: 8 magic + 4 length + "IHDR" + width/height
// as big-endian uint32 at offsets 16 and 20. The gate requires 1024x1024.
if (
  srcBytes.length < 24 ||
  srcBytes.toString("ascii", 12, 16) !== "IHDR"
) {
  throw new Error("entry.png is missing its IHDR chunk");
}
const width = srcBytes.readUInt32BE(16);
const height = srcBytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png is ${width}x${height}, expected 1024x1024`);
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
