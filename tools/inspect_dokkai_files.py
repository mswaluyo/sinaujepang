import json
from PIL import Image
import os

img_dir = 'tools/kunci_mapped_imgs'

# Let's inspect text on dokkai images if possible, or print descriptions
for k in ['item_56_img_1.png', 'item_57_img_1.png', 'item_58_img_1.png', 'item_60_img_1.png', 'item_62_img_1.png', 'item_64_img_1.png', 'item_66_img_1.png']:
    p = os.path.join(img_dir, k)
    if os.path.exists(p):
        im = Image.open(p)
        print(f'{k}: size={im.size}')
