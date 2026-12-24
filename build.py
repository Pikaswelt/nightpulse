"""Rebuild terminal palette and GIF preview. Requires Pillow."""
from pathlib import Path
from PIL import Image
import base64
import zlib
import textwrap

img = Image.open('courier.png').convert('RGB').resize((224,112), Image.Resampling.BOX)
img = img.quantize(64)
data = base64.b64encode(zlib.compress(bytes(img.getpalette()[:192])+img.tobytes(),9))
file = Path('nightpulse.py')
source = file.read_text()
a = source.index('DATA = (') + len('DATA = (')
b = source.index('\n)', a)
file.write_text(source[:a]+''.join('\n    b"'+s+'"' for s in textwrap.wrap(data.decode(),88))+source[b:])

import nightpulse
frames = []
for k in range(100):
    p, palette = nightpulse.frame(k*.08)
    img = Image.frombytes('P', (224,112), bytes(p))
    img.putpalette(bytes(v for c in palette for v in c))
    frames.append(img.resize((896,448), Image.Resampling.NEAREST))
frames[0].save('preview.gif', save_all=True, append_images=frames[1:], duration=80, loop=0)
