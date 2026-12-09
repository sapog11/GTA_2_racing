# draws the bus-stop textures (run with system python before busstop.py)
import os
# textures: timetable + line sign, drawn with PIL
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
def font(sz):
    for f in ('C:/Windows/Fonts/arialbd.ttf', 'arialbd.ttf'):
        try: return ImageFont.truetype(f, sz)
        except Exception: pass
    return ImageFont.load_default()
im = Image.new('RGB', (256, 256), (250, 250, 250)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 255, 60), fill=(0, 90, 170)); d.text((128, 30), 'MHD', font=font(40), fill='white', anchor='mm')
d.rounded_rectangle((60, 80, 196, 220), 18, fill=(255, 205, 0)); d.text((128, 152), '52', font=font(86), fill=(20, 20, 20), anchor='mm')
im.save(os.path.join(D, '_bs_sign.png'))
im = Image.new('RGB', (256, 384), (245, 245, 240)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 255, 46), fill=(0, 90, 170)); d.text((128, 23), 'Divadlo  52', font=font(26), fill='white', anchor='mm')
for r in range(14):
    y = 60 + r * 22; d.text((14, y), '%02d' % (5 + r), font=font(16), fill=(20, 20, 20))
    for k in range(5): d.text((52 + k * 40, y), '%02d' % ((k * 12 + r * 7) % 60), font=font(14), fill=(60, 60, 60))
im.save(os.path.join(D, '_bs_tt.png'))

