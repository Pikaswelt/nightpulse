"""Rebuild terminal palette and GIF preview. Requires Pillow."""
from pathlib import Path
from PIL import Image
import base64
import zlib
import textwrap

def encode(image):
    img = image.convert('RGB').resize((224,112), Image.Resampling.BOX).quantize(64)
    return bytes(img.getpalette()[:192]) + img.tobytes()


atlas = Image.open('atlas.png')
raw = encode(Image.open('courier.png'))
for row in range(3):
    for col in range(3):
        x, y = atlas.width*col//3, atlas.height*row//3
        raw += encode(atlas.crop((x+2, y+2, x+atlas.width//3-2, y+atlas.height//3-2)))
data = base64.b64encode(zlib.compress(raw, 9))
file = Path('nightpulse.py')
source = file.read_text()
a = source.index('DATA = (') + len('DATA = (')
b = source.index('\n)', a)
file.write_text(source[:a]+''.join('\n    b"'+s+'"' for s in textwrap.wrap(data.decode(),88))+source[b:])

import nightpulse
frames = []
for k in range(150):
    p, palette = nightpulse.frame((k//15)*10 + (k%15)*.12)
    img = Image.frombytes('P', (224,112), bytes(p))
    img.putpalette(bytes(v for c in palette for v in c))
    frames.append(img.resize((672,336), Image.Resampling.NEAREST))
frames[0].save('preview.gif', save_all=True, append_images=frames[1:], duration=120, loop=0)
