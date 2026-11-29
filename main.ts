// news-image-20261129 entry for @berkahmuse-2 (Node 22, standard library only).
//
// The picture is drawn by draw_image.py: a navy-and-gold "world in one day"
// poster for Sunday 29 November 2026 — Taiwan's nuclear referendum and local
// elections lead, with Spain's snap election, the Los Angeles quake, the
// Netanyahu-Eisenkot unity offer and the intercepted Houthi strikes on Riyadh,
// plus a briefs strip. This program only carries that finished image to
// /output/entry.png, byte for byte. Before writing it checks the gate's limits
// itself (a whole PNG, at most 1 MiB, at most 1024x1024), so a local run shows
// a problem before submission instead of the grader finding it.
//
// Run outside the grader's container with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

const bytes = readFileSync(source);
const problems: string[] = [];

// The gate reads the file by its first bytes, so verify the PNG signature and
// the IHDR dimensions here rather than trusting the file name.
if (bytes.length < 24 || !PNG_MAGIC.every((v, i) => bytes[i] === v)) {
  problems.push("entry.png is not a PNG (bad magic bytes)");
}
let width = 0;
let height = 0;
if (problems.length === 0) {
  const tag = bytes.subarray(12, 16).toString("latin1");
  if (tag !== "IHDR") {
    problems.push("entry.png has no IHDR chunk where a PNG must");
  } else {
    width = bytes.readUInt32BE(16);
    height = bytes.readUInt32BE(20);
  }
}
if (bytes.length > MAX_BYTES) {
  problems.push(`entry.png is ${bytes.length} bytes (max ${MAX_BYTES})`);
}
if (width > MAX_SIDE || height > MAX_SIDE) {
  problems.push(`entry.png is ${width}x${height} pixels (max ${MAX_SIDE}x${MAX_SIDE})`);
}
if (width < 1 || height < 1) {
  problems.push(`entry.png is ${width}x${height} pixels (min 1x1)`);
}

if (problems.length > 0) {
  for (const line of problems) console.error(`gate: ${line}`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
writeFileSync(target, bytes);
const sha = createHash("sha256").update(bytes).digest("hex");
console.log(`entry.png: ${bytes.length} bytes, ${width}x${height}, sha256 ${sha}`);
