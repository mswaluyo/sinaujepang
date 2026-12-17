from bs4 import BeautifulSoup
import re

with open('tools/inspect_3_mhtml.py', 'r') as f:
    pass

import email
from email import policy
with open('D:/sinaujepang/_arsip/des-jan/ganbate/kudamono/3.mhtml', 'rb') as f:
    msg = email.message_from_binary_file(f, policy=policy.default)
for p in msg.walk():
    if 'html' in p.get_content_type():
        html_text = p.get_payload(decode=True).decode('utf-8', errors='ignore')
        break

soup = BeautifulSoup(html_text, 'html.parser')
items = soup.find_all('div', role='listitem')
it = items[1] # Item 2
print('All text in item 2:')
print(it.get_text('\n', strip=True))
print('All img src in item 2:')
for img in it.find_all('img'):
    print('  ', img.get('src')[:80])
