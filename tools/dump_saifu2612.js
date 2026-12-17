const fs = require('fs');

const items = JSON.parse(fs.readFileSync('public/quizzes/saifu2612-quiz/quiz-data.json', 'utf8'));
console.log('Total items in saifu2612:', items.length);

items.forEach(q => {
  console.log(`[No ${q.no}] [${q.section}]`);
  console.log(`  Title: ${q.title.replace(/\n/g, ' ')}`);
  console.log(`  Options: ${q.options.map(o => o.text).join(' | ')}`);
  console.log(`  Answer: ${q.answer} (${q.kunci_id})`);
  console.log(`  Img: ${q.img}`);
  console.log('--------------------------------------------------');
});
