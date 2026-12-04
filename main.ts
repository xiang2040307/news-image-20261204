// News-image entrypoint (Node 22, standard library only).
// Takes the entry.png that render.py drew beside this file, checks it
// is a complete PNG inside the size limits, and writes it out as
// /output/entry.png (or $MAKEFUN_OUTPUT_DIR when set, for local runs):
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from 'node:crypto';
import { chmodSync, mkdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const FOLDER = dirname(fileURLToPath(import.meta.url));
const SOURCE = join(FOLDER, 'entry.png');
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const TARGET = join(OUT_DIR, 'entry.png');
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

function fail(message) {
  throw new Error(message);
}

const data = readFileSync(SOURCE);
if (data.length > MAX_BYTES) {
  fail(`entry.png is ${data.length} bytes, over the 1 MiB cap`);
}
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47];
if (!PNG_MAGIC.every((byte, i) => data[i] === byte)) {
  fail('entry.png does not start with the PNG signature');
}
const width = data.readUInt32BE(16);
const height = data.readUInt32BE(20);
if (width > MAX_SIDE || height > MAX_SIDE) {
  fail(`image is ${width}x${height}, over the 1024 cap`);
}

// CRC32 table (IEEE polynomial), built once at startup.
const TABLE = new Int32Array(256);
for (let n = 0; n < 256; n++) {
  let c = n;
  for (let k = 0; k < 8; k++) {
    c = (c & 1) !== 0 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  }
  TABLE[n] = c;
}
function crcOf(buf) {
  let c = 0xffffffff;
  for (const byte of buf) c = TABLE[(c ^ byte) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}

// Walk every chunk: IHDR first, every CRC matching, IEND present,
// so a truncated or corrupted PNG is refused before it is copied.
let offset = 8;
let seenIHDR = false;
let seenIEND = false;
while (offset + 12 <= data.length) {
  const size = data.readUInt32BE(offset);
  const kind = data.subarray(offset + 4, offset + 8).toString('latin1');
  if (!seenIHDR && kind !== 'IHDR') fail('first chunk is not IHDR');
  seenIHDR = true;
  if (offset + 12 + size > data.length) {
    fail(`${kind} chunk runs past the end of the file`);
  }
  const want = data.readUInt32BE(offset + 8 + size);
  const got = crcOf(Buffer.concat([
    data.subarray(offset + 4, offset + 8),
    data.subarray(offset + 8, offset + 8 + size),
  ]));
  if (want !== got) fail(`${kind} chunk has a bad CRC`);
  offset += 12 + size;
  if (kind === 'IEND') {
    seenIEND = true;
    break;
  }
}
if (!seenIEND) fail('no IEND chunk: the PNG is truncated');

mkdirSync(OUT_DIR, { recursive: true });
writeFileSync(TARGET, data);
chmodSync(TARGET, 0o644);
if ((statSync(TARGET).mode & 0o777) !== 0o644) {
  fail('output file is not mode 0644');
}
if (!readFileSync(TARGET).equals(data)) {
  fail('output file differs from entry.png');
}
const fingerprint = createHash('sha256').update(data).digest('hex');
console.log(`wrote ${TARGET} (${width}x${height}, ${data.length} bytes, mode 0644, sha256 ${fingerprint.slice(0, 16)}…)`);
