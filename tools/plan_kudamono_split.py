import json, os, re

# Load parsed ganbate items
with open('tools/ganbate_kudamono_parsed.json', 'r', encoding='utf-8') as f:
    gan_items = json.load(f)

# Items defined as residue / duplicate / defective to be routed to TAMBAHAN:
# 1. No 31-36 (catatan kisi-kisi 1 opsi)
# 2. No 46, No 50 (potongan 1 opsi)
# 3. No 21 (duplikat dialog omiyage dari no 19)
residue_set = {21, 31, 32, 33, 34, 35, 36, 46, 50}

main_items = []
tambahan_items = []

for q in gan_items:
    if q['no'] in residue_set:
        tambahan_items.append(q)
    else:
        main_items.append(q)

print(f"Main Clean Questions: {len(main_items)}")
print(f"Tambahan (Residue/Duplicate) from Ganbate: {len(tambahan_items)}")

# Check audio mapping for main items in Choukai
# Choukai questions start around No 37 in ganbate
# Audio files: c1.m4a, c2.m4a, c3-4.m4a, c5.m4a, c6.m4a, c7.m4a, c8.m4a, c9-11.m4a, c12.m4a
audio_map = {
    37: "c1.m4a",
    38: "c2.m4a",
    39: "c3-4.m4a",
    40: "c3-4.m4a",
    41: "c5.m4a",
    42: "c6.m4a",
    43: "c7.m4a",
    44: "c8.m4a",
    45: "c9-11.m4a",
    47: "c9-11.m4a",
    48: "c12.m4a",
    49: "c12.m4a"
}

with open('tools/kudamono_split_plan.json', 'w', encoding='utf-8') as f:
    json.dump({
        'main_count': len(main_items),
        'tambahan_count': len(tambahan_items),
        'main_items': main_items,
        'tambahan_items': tambahan_items
    }, f, indent=2, ensure_ascii=False)
