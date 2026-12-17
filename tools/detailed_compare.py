import quopri, re
from bs4 import BeautifulSoup

def extract_items(mhtml_path):
    with open(mhtml_path, 'rb') as fp:
        raw = fp.read()
    html = ''
    for p in raw.split(b'------MultipartBoundary'):
        if b'Content-Type: text/html' in p:
            _, body = p.split(b'\r\n\r\n', 1)
            html = quopri.decodestring(body).decode('utf-8', errors='replace')
            break
    soup = BeautifulSoup(html, 'html.parser')
    items = soup.find_all('div', role='listitem')
    parsed = []
    for it in items:
        h = it.find('div', role='heading')
        if not h: continue
        t = h.get_text(' ', strip=True)
        if '📌' in t or 'pasword' in t.lower() or 'saluran ganbate' in t.lower(): continue
        if ('sesi i' in t.lower() or 'sesi 1' in t.lower() or 'sesi 2' in t.lower() or 'sesi 3' in t.lower() or 'sesi 4' in t.lower()) and 'poin' in t.lower() and len(t) < 35: continue
        
        # clean title
        tc = re.sub(r'^\d+[\.\、\s]*', '', t)
        tc = re.sub(r'\*.*$', '', tc).strip()
        
        # options
        labels = [l.get_text(' ', strip=True) for l in it.find_all('label')]
        labels = [l for l in labels if l and l != 'Yang lain:']
        
        # image count
        imgs = len(it.find_all('img'))
        parsed.append({'title': tc, 'opts': labels, 'imgs': imgs})
    return parsed

des_items = extract_items(r'D:\sinaujepang\_arsip\des-jan\kudamono\kunci.mhtml')
gan_items = extract_items(r'D:\sinaujepang\_arsip\des-jan\ganbate\kudamono\kunci.mhtml')

print(f"Total DES: {len(des_items)} | Total GAN: {len(gan_items)}")

# Check overlap in titles
des_titles = [d['title'] for d in des_items if d['title']]
gan_titles = [g['title'] for g in gan_items if g['title']]

matched = 0
for dt in des_titles:
    for gt in gan_titles:
        if (dt and gt) and (dt in gt or gt in dt or dt[:15] in gt or gt[:15] in dt):
            matched += 1
            break

print(f"Matched questions between DES and GAN: {matched} / {len(des_titles)}")

# Details comparison
print("\n=== SAMPLE MATCHED COMPARISON ===")
for i in range(min(12, len(des_items))):
    d = des_items[i]
    g = gan_items[i] if i < len(gan_items) else None
    print(f"[{i+1}]")
    print(f"  DES: '{d['title'][:40]}' | opts({len(d['opts'])}): {d['opts'][:3]} | imgs: {d['imgs']}")
    if g:
        print(f"  GAN: '{g['title'][:40]}' | opts({len(g['opts'])}): {g['opts'][:3]} | imgs: {g['imgs']}")
