import json
from PIL import Image
import os

files = os.listdir('tools/kunci_mapped_imgs')
for f in sorted(files):
    p = os.path.join('tools/kunci_mapped_imgs', f)
    im = Image.open(p)
    print(f'{f:25} {im.size} {im.format}')
