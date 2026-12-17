import email
from email import policy
from bs4 import BeautifulSoup

def examine_dokkai_text(path):
    print('=== EXAMINING:', path)
    with open(path, 'rb') as f:
        msg = email.message_from_binary_file(f, policy=policy.default)
    for p in msg.walk():
        if 'html' in p.get_content_type():
            html = p.get_payload(decode=True).decode('utf-8', errors='ignore')
            soup = BeautifulSoup(html, 'html.parser')
            items = soup.find_all('div', role='listitem')
            for it in items:
                h = it.find('div', role='heading')
                htxt = h.get_text(' ', strip=True) if h else ''
                # all paragraphs or text in item
                for span in it.find_all(['div', 'span', 'p']):
                    stxt = span.get_text(strip=True)
                    if any(w in stxt for w in ['テレビ', '番組', ' penginapan', 'メール', 'ホテル', '旅館', '水道', '工事', 'メニュー', 'スーツケース']):
                        if len(stxt) > 15:
                            print(f'[{htxt[:25]}] -> {stxt[:100]}')

examine_dokkai_text('D:/sinaujepang/_arsip/des-jan/ganbate/kudamono/4.mhtml')
examine_dokkai_text('D:/sinaujepang/_arsip/des-jan/kudamono/4.mhtml')
