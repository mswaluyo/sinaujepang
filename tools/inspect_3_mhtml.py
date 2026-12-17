import email
from email import policy
from bs4 import BeautifulSoup

with open('D:/sinaujepang/_arsip/des-jan/ganbate/kudamono/3.mhtml', 'rb') as f:
    msg = email.message_from_binary_file(f, policy=policy.default)

parts = {}
for p in msg.walk():
    loc = p.get('Content-Location', '')
    ctype = p.get_content_type()
    if 'image' in ctype:
        parts[loc] = (p.get_payload(decode=True), ctype)

html_text = ''
for p in msg.walk():
    if 'html' in p.get_content_type():
        html_text = p.get_payload(decode=True).decode('utf-8', errors='ignore')
        break

soup = BeautifulSoup(html_text, 'html.parser')
items = soup.find_all('div', role='listitem')

for it_idx in [1, 3, 5, 6, 7, 9]:
    it = items[it_idx]
    h = it.find('div', role='heading')
    htxt = h.get_text(' ', strip=True) if h else ''
    print(f'=== ITEM {it_idx+1}: {htxt[:40]} ===')
    radios = it.find_all('div', role='radio')
    for r_idx, r in enumerate(radios):
        imgs = r.find_all('img')
        img_srcs = [img.get('src') for img in imgs]
        txt = r.get_text(' ', strip=True)
        print(f'   Radio {r_idx+1}: txt="{txt}" | imgs={len(img_srcs)}')
