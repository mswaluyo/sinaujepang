import json
import glob
import os

files = glob.glob('public/quizzes/*2612*/quiz-data.json')
print(f"Found {len(files)} 2612 quiz files.")

for fpath in files:
    slug = os.path.basename(os.path.dirname(fpath))
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    missing_fields = []
    opt_detail_mismatches = []
    answer_errors = []
    
    for q in data:
        no = q.get('no')
        for k in ['no', 'sec_no', 'section', 'title', 'trans', 'analisis', 'options', 'answer', 'opt_detail']:
            if k not in q or q[k] is None:
                missing_fields.append((no, k))
        
        opts = q.get('options', [])
        ans = q.get('answer')
        if ans is None or ans < 0 or ans >= len(opts):
            answer_errors.append((no, ans, len(opts)))
        
        opt_det = q.get('opt_detail', [])
        if len(opt_det) != len(opts):
            opt_detail_mismatches.append((no, len(opts), len(opt_det)))
    
    print(f"[{slug}] {len(data)} soal | Missing: {len(missing_fields)} | AnsErr: {len(answer_errors)} | OptDetailMismatch: {len(opt_detail_mismatches)}")
