import quopri, re, json
from bs4 import BeautifulSoup

def dump_ganbate(path):
    with open(path, 'rb') as fp:
        raw = fp.read()
    html = ''
    for p in raw.split(b'------MultipartBoundary'):
        if b'Content-Type: text/html' in p:
            _, body = p.split(b'\r\n\r\n', 1)
            html = quopri.decodestring(body).decode('utf-8', errors='replace')
            break
            
    soup = BeautifulSoup(html, 'html.parser')
    items = soup.find_all('div', role='listitem')
    results = []
    
    current_sec = "SESI 1 : MOJIGOI"
    for it in items:
        h = it.find('div', role='heading')
        if not h: continue
        t = h.get_text(' ', strip=True)
        if '📌' in t or 'pasword' in t.lower() or 'saluran ganbate' in t.lower(): continue
        
        full_text = it.get_text('\n', strip=True)
        
        # Section detection
        if 'SESI I' in t or 'SESI 1' in t: current_sec = "SESI 1 : MOJIGOI"
        elif 'SESI II' in t and 'SESI III' not in t and 'SESI IIII' not in t: current_sec = "SESI 2 : HYOUGEN"
        elif 'SESI III' in t and 'SESI IIII' not in t: current_sec = "SESI 3 : CHOUKAI"
        elif 'SESI IIII' in t or 'SESI IV' in t or 'SESI 4' in t: current_sec = "SESI 4 : DOKKAI"
        
        if ('sesi i' in t.lower() or 'sesi 1' in t.lower() or 'sesi 2' in t.lower() or 'sesi 3' in t.lower() or 'sesi 4' in t.lower()) and 'poin' in t.lower() and len(t) < 35:
            continue
            
        # extract options
        labels = [l.get_text(' ', strip=True) for l in it.find_all('label')]
        
        # correct answer
        m = re.search(r'Jawaban yang benar\s*\n*([^\n\r]+)', full_text)
        jb = m.group(1).strip() if m else ''
        if not jb:
            m2 = re.search(r'([^\n\r]+)\s*\n*Benar', full_text)
            if m2: jb = m2.group(1).strip()
            
        radios = it.find_all('div', role='radio')
        checked_idx = -1
        for idx, r in enumerate(radios):
            if r.get('aria-checked') == 'true':
                checked_idx = idx
                break
        is_user_correct = bool(it.find('div', attrs={'aria-label': 'Benar'}))
        if is_user_correct and checked_idx != -1 and checked_idx < len(labels):
            jb = labels[checked_idx]
            
        # score
        score_val = "0/4"
        score_el = it.find('div', attrs={'role': 'note'})
        if score_el and '/' in score_el.get_text():
            score_val = score_el.get_text(strip=True)
            
        results.append({
            'no': len(results) + 1,
            'section': current_sec,
            'title': t,
            'options': labels,
            'kunci': jb,
            'score': score_val,
            'has_img': len(it.find_all('img')) > 0
        })
    return results

res = dump_ganbate(r'D:\sinaujepang\_arsip\des-jan\ganbate\kudamono\kunci.mhtml')
print(f'Total parsed from ganbate/kudamono: {len(res)}')
with open('tools/ganbate_kudamono_parsed.json', 'w', encoding='utf-8') as f:
    json.dump(res, f, indent=2, ensure_ascii=False)

for r in res:
    print(f"[{r['no']}] [{r['section']}] {r['title'][:45]} | KUNCI: {r['kunci']} | OPTS: {len(r['options'])}")
