import quopri, re
from bs4 import BeautifulSoup

def get_dokkai_choukai(path):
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
    questions = []
    for it in items:
        h = it.find('div', role='heading')
        if not h: continue
        t = h.get_text(' ', strip=True)
        if '📌' in t or 'pasword' in t.lower() or 'saluran ganbate' in t.lower(): continue
        if ('sesi i' in t.lower() or 'sesi 1' in t.lower() or 'sesi 2' in t.lower() or 'sesi 3' in t.lower() or 'sesi 4' in t.lower()) and 'poin' in t.lower() and len(t) < 35: continue
        labels = [l.get_text(' ', strip=True) for l in it.find_all('label') if l.get_text(strip=True) != 'Yang lain:']
        questions.append({'title': t, 'opts': labels, 'imgs': len(it.find_all('img'))})
    return questions

d_des = get_dokkai_choukai(r'D:\sinaujepang\_arsip\des-jan\kudamono\kunci.mhtml')
d_gan = get_dokkai_choukai(r'D:\sinaujepang\_arsip\des-jan\ganbate\kudamono\kunci.mhtml')

print("=== PERBANDINGAN SESI DOKKAI (SOAL-SOAL AKHIR) ===")
print("--- DES-JAN KUDAMONO DOKKAI ---")
for i in range(len(d_des)-12, len(d_des)):
    print(f"[{i+1}] {d_des[i]['title'][:60]} | imgs: {d_des[i]['imgs']}")

print("\n--- GANBATE KUDAMONO DOKKAI ---")
for i in range(len(d_gan)-12, len(d_gan)):
    print(f"[{i+1}] {d_gan[i]['title'][:60]} | imgs: {d_gan[i]['imgs']}")
