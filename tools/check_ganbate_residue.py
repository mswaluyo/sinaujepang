import json

with open('tools/ganbate_kudamono_parsed.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

print(f"Total items in ganbate: {len(items)}")

# Check items 31 to 37 (suspicious residue / leftovers)
print("\n--- CEK SOAL NOMOR 31 - 37 DI GANBATE ---")
for i in range(30, 37):
    q = items[i]
    print(f"No {q['no']}: title='{q['title']}' | opts={q['options']} | kunci='{q['kunci']}'")

# Check all items for single-option or "lupa" or weird titles
print("\n--- DETEKSI SOAL RESIDU LAINNYA DI SELURUH GANBATE ---")
for q in items:
    t = q['title'].lower()
    if 'lupa' in t or 'tambahan' in t or 'sisa' in t or len(q['options']) <= 1:
        print(f"RESIDU TERDETEKSI di No {q['no']}: '{q['title']}' (options count: {len(q['options'])})")
