import quopri, re, json, os, shutil
from bs4 import BeautifulSoup

base_gan = r'D:\sinaujepang\_arsip\des-jan\ganbate\kudamono'
base_des = r'D:\sinaujepang\_arsip\des-jan\kudamono'

# 1. Parse ganbate kunci
with open(r'tools/ganbate_kudamono_parsed.json', 'r', encoding='utf-8') as f:
    gan_items = json.load(f)

# 2. Parse des-jan kunci
with open(r'tools/detailed_compare.py', 'r') as f:
    pass

from tools.detailed_compare import extract_items
des_items = extract_items(os.path.join(base_des, 'kunci.mhtml'))

print(f"Total ganbate items: {len(gan_items)}")
print(f"Total des-jan items: {len(des_items)}")

# Identify clean main questions vs residue/additional
# Residue in ganbate:
# No 31 (tambahan kisi" sepeda)
# No 32 (cewek sakit gigi)
# No 33 (Lupa no: hajimemashite)
# No 34 (Lupa no: 3800en mou ichido)
# No 35 (Lupa no: sepeda noriyasui)
# No 36 (Lupa no: libur zutto)
# No 46 (pasi kumpulkan tarok di mana?)
# No 50 (ORANG LAGI NGAPAIN?)
residue_nos = {31, 32, 33, 34, 35, 36, 46, 50}

main_gan = []
tambahan_gan = []

for q in gan_items:
    if q['no'] in residue_nos:
        tambahan_gan.append(q)
    else:
        main_gan.append(q)

print(f"Main Ganbate items: {len(main_gan)}")
print(f"Tambahan Ganbate items (residue): {len(tambahan_gan)}")

# Check des-jan items that are different from ganbate
# Let's inspect which questions in des-jan are unique
print("\nUnique items in des-jan to be added into Tambahan:")
for i, d in enumerate(des_items):
    t = d['title'].strip()
    # see if matches any main_gan
    match = False
    for g in main_gan:
        gt = g['title'].strip()
        if (t and gt) and (t in gt or gt in t or (len(t) > 8 and t[:10] in gt)):
            match = True
            break
    if not match and t:
        print(f"  DES Unique [{i+1}]: {t[:50]}")
