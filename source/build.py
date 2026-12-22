# -*- coding: utf-8 -*-
"""يدمج الصور في source/template.html وينتج index.html في جذر المشروع.
التشغيل من أي مكان:  python3 source/build.py   (يحتاج Pillow: pip install pillow)"""
import base64, io, json, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
IMGDIR = os.path.join(ROOT, 'images')
TEMPLATE = os.path.join(HERE, 'template.html')
OUT = os.path.join(ROOT, 'index.html')

def uri(name, w=520, q=78):
    path = os.path.join(IMGDIR, name)
    if not os.path.exists(path):
        sys.exit('صورة مفقودة: ' + path)
    im = Image.open(path)
    b = io.BytesIO()
    if name.lower().endswith('.png'):
        im = im.convert('RGBA'); im.thumbnail((200, 200)); im.save(b, 'PNG', optimize=True)
        return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
    im = im.convert('RGB'); im.thumbnail((w, w)); im.save(b, 'JPEG', quality=q, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

keys = ['paper-bags', 'boxes', 'brochures', 'cards', 'meal-boxes', 'tote-bags', 'perfume',
        'butter-paper', 'invitations', 'folders', 'invoices', 'notebooks', 'magazines', 'stickers', 'inv-wedding', 'inv-grad', 'brochure-set', 'thanks', 'dz-pf', 'dz-ps', 'dz-mf', 'menu-set', 'brochure-tri', 'brochure-folder', 'magazine-img']
imgs = {k: uri(k + '.jpg') for k in keys}
imgs['paper-bags'] = uri('paper-bags.jpg', 720, 82)
imgs['logo'] = uri('logo.png')
imgs['brand'] = uri('brand.jpg', 900, 84)

t = open(TEMPLATE, encoding='utf8').read()
pride = ''
t = t.replace('{{pride}}', pride).replace('{{imgs}}', json.dumps(imgs)).replace('{{logo}}', imgs['logo'])
for k in ['paper-bags', 'brand', 'boxes', 'brochures', 'cards', 'meal-boxes']:
    t = t.replace('{{%s}}' % k, imgs[k])
left = re.findall(r'\{\{[^}]*\}\}', t)
assert not left, 'وسوم غير مستبدلة: %s' % left
open(OUT, 'w', encoding='utf8').write(t)
print('index.html', round(len(t) / 1e6, 2), 'MB')
