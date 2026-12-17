const fs = require('fs');
const email = require('util');

function analyzeKunci(path) {
  const content = fs.readFileSync(path, 'utf8');
  // Match questions in mhtml
  const matches = content.match(/role="heading"[^>]*>([\s\S]*?)<\/div>/g) || [];
  console.log(path, 'total headings:', matches.length);
  return matches.slice(0, 10).map(m => m.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim());
}

console.log('=== KUNCI KUDAMONO DES-JAN ===');
const k1 = analyzeKunci('D:/sinaujepang/_arsip/des-jan/kudamono/kunci.mhtml');
console.log(k1.slice(0, 5));

console.log('=== KUNCI KUDAMONO GANBATE ===');
const k2 = analyzeKunci('D:/sinaujepang/_arsip/des-jan/ganbate/kudamono/kunci.mhtml');
console.log(k2.slice(0, 5));
