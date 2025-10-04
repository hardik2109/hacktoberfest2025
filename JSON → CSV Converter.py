// json2csv.js
// Usage: node json2csv.js input.json output.csv
const fs = require('fs');

if (process.argv.length < 4) {
  console.error('Usage: node json2csv.js input.json output.csv');
  process.exit(1);
}
const [,, inFile, outFile] = process.argv;
const raw = fs.readFileSync(inFile, 'utf8').trim();
let arr = [];
try {
  arr = JSON.parse(raw);
} catch {
  // try ndjson
  arr = raw.split('\n').filter(Boolean).map(line => JSON.parse(line));
}
const headers = Array.from(new Set(arr.flatMap(obj => Object.keys(obj))));
const csv = [
  headers.join(','),
  ...arr.map(o => headers.map(h => JSON.stringify(o[h] ?? '')).join(','))
].join('\n');
fs.writeFileSync(outFile, csv);
console.log(`Wrote ${outFile}`);
