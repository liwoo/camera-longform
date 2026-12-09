import sys, glob
from PIL import Image, ImageDraw
fs = sorted(glob.glob(sys.argv[1] + '/t*.jpg')); cols = 4; W, H = 640, 360
rows = (len(fs) + cols - 1) // cols
sh = Image.new('RGB', (cols * W, rows * H), 'white')
for i, f in enumerate(fs):
    im = Image.open(f).resize((W, H)); d = ImageDraw.Draw(im); d.rectangle([0, 0, 110, 28], fill='black'); d.text((6, 6), f.split('/')[-1][1:-4], fill='white')
    sh.paste(im, ((i % cols) * W, (i // cols) * H))
sh.save(sys.argv[2], quality=82)
