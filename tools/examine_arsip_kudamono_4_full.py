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
for idx, it in enumerate(items):
    print(f'=== ITEM {idx+1} ===')
    txt = it.get_text('\n', strip=True)
    for l in txt.split('\n'):
        print('  ', l)
