import email, re, json, os, shutil
from email import policy
from bs4 import BeautifulSoup

def parse_with_raw_decode(s):
    if s.startswith('%.@.'): s = s[4:]
    dec = json.JSONDecoder()
    obj, idx = dec.raw_decode(s)
    return obj

base_gan = r'D:\sinaujepang\_arsip\des-jan\ganbate\kudamono'
target_main_dir = r'public\quizzes\kudamono2612-quiz'
target_tambahan_dir = r'public\quizzes\kudamono2612-tambahan-quiz'

# Extract media from ganbate mhtml
global_img_count = 0
all_parsed_forms = []

for fname, sname, mnn in [
    ('1.mhtml', 'SESI 1 : MOJIGOI', 'Mojigoi'),
    ('2.mhtml', 'SESI 2 : HYOUGEN', 'Hyougen'),
    ('3.mhtml', 'SESI 3 : CHOUKAI', 'Choukai'),
    ('4.mhtml', 'SESI 4 : DOKKAI', 'Dokkai')
]:
    fpath = os.path.join(base_gan, fname)
    with open(fpath, 'rb') as fp:
        msg = email.message_from_binary_file(fp, policy=policy.default)
        
    img_map = {}
    prefix = fname.replace('.mhtml', '')
    for part in msg.walk():
        ctype = part.get_content_type()
        if ctype.startswith('image/'):
            global_img_count += 1
            loc = part.get('Content-Location', '')
            cid = part.get('Content-ID', '')
            ext = ctype.split('/')[-1]
            if ext == 'jpeg': ext = 'jpg'
            img_name = f"{prefix}_img_{global_img_count}.{ext}"
            payload = part.get_content()
            
            # save to both quiz dirs and global assets
            for d in [
                os.path.join(target_main_dir, 'assets'),
                os.path.join(r'public\assets\quizzes\kudamono2612-quiz\images'),
                os.path.join(target_tambahan_dir, 'assets'),
                os.path.join(r'public\assets\quizzes\kudamono2612-tambahan-quiz\images')
            ]:
                os.makedirs(d, exist_ok=True)
                with open(os.path.join(d, img_name), 'wb') as f_im:
                    f_im.write(payload)
            if loc: img_map[loc] = img_name
            if cid: img_map[cid.strip('<>')] = img_name
            
    html = ''
    for p in msg.walk():
        if 'text/html' in p.get_content_type():
            html = p.get_payload(decode=True).decode('utf-8', errors='replace')
            break
            
    soup = BeautifulSoup(html, 'html.parser')
    divs = soup.find_all('div', attrs={'data-params': True})
    
    for div in divs:
        try:
            obj = parse_with_raw_decode(div['data-params'])
            q_title = obj[1] if obj[1] else ''
            opts_data = []
            if len(obj) > 4 and obj[4] and len(obj[4]) > 0 and obj[4][0] and len(obj[4][0]) > 1 and obj[4][0][1]:
                for row in obj[4][0][1]:
                    if row and row[0]:
                        opts_data.append(row[0].strip())
                        
            radio_imgs = []
            for r_div in div.find_all('label'):
                imgs = [img_map.get(im.get('src'), '') for im in r_div.find_all('img')]
                imgs = [im for im in imgs if im]
                if imgs: radio_imgs.append(imgs[0])
                
            q_body_imgs = []
            for im in div.find_all('img'):
                mapped = img_map.get(im.get('src'), '')
                if mapped and mapped not in radio_imgs and mapped not in q_body_imgs and 'googlelogo' not in mapped:
                    q_body_imgs.append(mapped)
                    
            all_parsed_forms.append({
                'section': sname,
                'mnn': mnn,
                'title_raw': q_title,
                'options_text': opts_data,
                'radio_imgs': radio_imgs,
                'q_imgs': q_body_imgs
            })
        except Exception as e:
            pass

print(f"Total extracted questions from 1-4.mhtml: {len(all_parsed_forms)}")
with open('tools/ganbate_forms_extracted.json', 'w', encoding='utf-8') as f:
    json.dump(all_parsed_forms, f, indent=2, ensure_ascii=False)
