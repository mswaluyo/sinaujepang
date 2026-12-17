import zipfile, io, re

apks_path = r'D:\AirDroid_mod\DeviceManagerProject\reference_apk\Pembersih Telepon_2.4.apks'
with zipfile.ZipFile(apks_path, 'r') as z:
    base_data = z.read('base.apk')

base_zip = zipfile.ZipFile(io.BytesIO(base_data))
dex = base_zip.read('classes.dex')

# Match ascii string constants in dex (length 4..100)
strings = re.findall(rb'[\x20-\x7e]{4,100}', dex)
junk_keywords = ['cache', 'junk', '.apk', '.tmp', '.log', 'temp', 'thumb', 'lost.dir', 'empty', 'clean', 'boost', 'duplicate']

found_literals = []
for s in strings:
    text = s.decode('latin1')
    if any(k in text.lower() for k in junk_keywords) and not any(k in text for k in ['google', 'firebase', 'android/']):
        found_literals.append(text)

found_literals = sorted(list(set(found_literals)))
print(f"Found {len(found_literals)} potential cleaner literals:")
for lit in found_literals[:50]:
    print("  *", lit)
