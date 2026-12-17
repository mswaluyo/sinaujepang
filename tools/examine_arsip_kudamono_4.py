import email
from email import policy
from bs4 import BeautifulSoup

with open('D:/sinaujepang/_arsip/des-jan/kudamono/4.mhtml', 'rb') as f:
    msg = email.message_from_binary_file(f, policy=policy.default)
for p in msg.walk():
    if 'html' in p.get_content_type():
        html = p.get_payload(decode=True).decode('utf-8', errors='ignore')
        break

soup = BeautifulSoup(html, 'html.parser')
items = soup.find_all('div', role='listitem')
print('Items count in kudamono/4.mhtml:', len(items))
for idx, it in enumerate(items):
    h = it.find('div', role='heading')
    htxt = h.get_text(' ', strip=True) if h else ''
    radios = [r.get_text(' ', strip=True) for r in it.find_all('div', role='radio')]
    print(f'Item {idx+1}: {htxt[:40]} | Radios: {radios}')
