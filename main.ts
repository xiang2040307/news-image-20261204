// News-image entry (Node 22, standard library only): copies the
// entry.png rendered by render.py beside this file to /output/entry.png
// and validates it first: PNG signature, size, dimensions and a
// readable mode on the output file. Outside the grader's container,
// MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync, chmodSync, mkdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const dest = join(outDir, 'entry.png');

const bytes = readFileSync(src);
if (bytes.length > 1048576) throw new Error(`entry.png too big: ${bytes.length} bytes`);
if (bytes[0] !== 0x89 || bytes[1] !== 0x50 || bytes[2] !== 0x4e || bytes[3] !== 0x47) {
  throw new Error('entry.png is not a PNG');
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) throw new Error(`image too large: ${width}x${height}`);

// CRC32 (IEEE) over a Buffer, table built once.
const CRC_TABLE = (() => {
  const t = new Int32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    t[n] = c;
  }
  return t;
})();
function crc32(buf) {
  let c = 0xffffffff;
  for (const b of buf) c = CRC_TABLE[(c ^ b) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}

// Whole-image check: every chunk's CRC must verify, IHDR must be
// first and IEND must be present, so a truncated PNG is refused.
let pos = 8;
let first = true;
let sawIEND = false;
while (pos + 12 <= bytes.length) {
  const len = bytes.readUInt32BE(pos);
  const type = bytes.subarray(pos + 4, pos + 8).toString('latin1');
  if (first && type !== 'IHDR') throw new Error('first chunk is not IHDR');
  first = false;
  if (pos + 12 + len > bytes.length) throw new Error(`chunk ${type} is truncated`);
  const stored = bytes.readUInt32BE(pos + 8 + len);
  const calc = crc32(Buffer.concat([bytes.subarray(pos + 4, pos + 8), bytes.subarray(pos + 8, pos + 8 + len)]));
  if (stored !== calc) throw new Error(`bad CRC in ${type} chunk`);
  pos += 12 + len;
  if (type === 'IEND') { sawIEND = true; break; }
}
if (!sawIEND) throw new Error('no IEND chunk: image is truncated');

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);
chmodSync(dest, 0o644);
const st = statSync(dest);
if ((st.mode & 0o777) !== 0o644) throw new Error('output mode is not 0644');
const back = readFileSync(dest);
if (!back.equals(bytes)) throw new Error('output differs from entry.png');
console.log(`wrote ${dest} (${width}x${height}, ${bytes.length} bytes, mode 0644)`);
