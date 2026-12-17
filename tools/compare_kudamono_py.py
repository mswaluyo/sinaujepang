import quopri, re
from bs4 import BeautifulSoup

def parse_kunci(filepath):
    with open(filepath, 'rb') as fp:
        raw = fp.read()
    html = ''
    for p in raw.split(b'------MultipartBoundary'):
        if b'Content-Type: text/html' in p:
            _, body = p.split(b'\r\n\r\n', 1)
            html = quopri.decodestring(body).decode('utf-8', errors='replace')
            break
    soup = BeautifulSoup(html, 'html.parser')
    items = soup.find_all('div', role='listitem')
    questions = []
    for it in items:
        h = it.find('div', role='heading')
        if not h: continue
        t = h.get_text(' ', strip=True)
        if '📌' in t or 'pasword' in t.lower(): continue
        if ('sesi i' in t.lower() or 'sesi 1' in t.lower() or 'sesi 2' in t.lower() or 'sesi 3' in t.lower() or 'sesi 4' in t.lower()) and 'poin' in t.lower() and len(t) < 35: continue
        
        # correct answer
        m = re.search(r'Jawaban yang benar\s*\n*([^\n\r]+)', it.get_text('\n', strip=True))
        jb = m.group(1).strip() if m else ''
        if not jb:
            m2 = re.search(r'([^\n\r]+)\s*\n*Benar', it.get_text('\n', strip=True))
            if m2: jb = m2.group(1).strip()
        
        # images
        imgs = len(it.find_all('img'))
        questions.append({'title': t, 'kunci': jb, 'imgs': imgs})
    return questions

q_des = parse_kunci(r'D:\sinaujepang\_arsip\des-jan\kudamono\kunci.mhtml')
q_gan = parse_kunci(r'D:\sinaujepang\_arsip\des-jan\ganbate\kudamono\kunci.mhtml')

print(f'des-jan/kudamono: {len(q_des)} questions')
print(f'ganbate/kudamono: {len(q_gan)} questions')

print('\n--- FIRST 5 QUESTIONS COMPARISON ---')
for i in range(5):
    d = q_des[i] if i < len(q_des) else None
    g = q_gan[i] if i < len(q_gan) else None
    print(f'Q{i+1}:')
    print(f'  DES-JAN: title="{d["title"][:40]}" kunci="{d["kunci"]}" imgs={d["imgs"]}')
    print(f'  GANBATE: title="{g["title"][:40]}" kunci="{g["kunci"]}" imgs={g["imgs"]}')

print('\n--- CHOUKAI (SESI 3) SAMPLE (Q26-Q30) ---')
for i in range(25, 30):
    d = q_des[i] if i < len(q_des) else None
    g = q_gan[i] if i < len(q_gan) else None
    if d and g:
        print(f'Q{i+1}:')
        print(f'  DES-JAN: title="{d["title"][:40]}" kunci="{d["kunci"]}"')
        print(f'  GANBATE: title="{g["title"][:40]}" kunci="{g["kunci"]}"')
