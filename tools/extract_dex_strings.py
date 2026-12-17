import zipfile, io, re

apks_path = r'D:\AirDroid_mod\DeviceManagerProject\reference_apk\Pembersih Telepon_2.4.apks'
with zipfile.ZipFile(apks_path, 'r') as z:
    base_data = z.read('base.apk')

base_zip = zipfile.ZipFile(io.BytesIO(base_data))
dex = base_zip.read('classes.dex')

# Find string references in dex table
# Dex header string_ids_size is at offset 0x38, string_ids_off is at offset 0x3C
import struct
magic = dex[:8]
if magic.startswith(b'dex\n'):
    string_ids_size, string_ids_off = struct.unpack('<II', dex[0x38:0x40])
    strings = []
    for i in range(string_ids_size):
        str_off = struct.unpack('<I', dex[string_ids_off + i*4 : string_ids_off + (i+1)*4])[0]
        # MUTF-8 length is uleb128
        p = str_off
        # skip uleb128
        while (dex[p] & 0x80) != 0:
            p += 1
        p += 1
        # null terminated string
        end = dex.find(b'\x00', p)
        try:
            s = dex[p:end].decode('utf-8')
            strings.append(s)
        except:
            try:
                s = dex[p:end].decode('latin1')
                strings.append(s)
            except:
                pass
    print(f"Total Dex Strings extracted: {len(strings)}")
    
    # Filter strings relevant to phonecleaner
    pc_strings = [s for s in strings if any(k in s.lower() for k in ['junk', 'ram', 'clean', 'boost', 'battery', 'cpu', 'temp', 'cache', 'apk', 'duplicate'])]
    print(f"Total Cleaner-related Strings: {len(pc_strings)}")
    
    # Let's save all pc_strings to a file
    with open('tools/dex_cleaner_strings.txt', 'w', encoding='utf-8') as out:
        for s in pc_strings:
            out.write(s + '\n')
            
    # Sample display
    print("Sample cleaner strings:")
    for s in pc_strings[:40]:
        if len(s) > 3:
            print("  -", s)
