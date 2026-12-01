"""Cut a solid magenta (#FF00FF) background out of a paper-cut layer -> transparent PNG, cropped to content.
Soft edge from colour distance + magenta despill, so paper edges stay crisp without a pink fringe."""
import sys
import numpy as np
from PIL import Image

def key(src, dst, pad=6):
    im = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    # magenta-ness: high R and B, low G
    m = np.clip((np.minimum(r, b) - g) / 255.0, 0, 1)
    a = np.clip(1 - (m - 0.25) / 0.35, 0, 1)            # m<0.25 opaque, m>0.6 transparent
    # despill: pull R and B down toward G on semi-transparent edge pixels
    spill = np.clip(np.minimum(r, b) - g, 0, None) * (1 - a)
    out = im.copy()
    out[..., 0] -= spill; out[..., 2] -= spill
    rgba = np.dstack([np.clip(out, 0, 255), a * 255]).astype(np.uint8)
    img = Image.fromarray(rgba, "RGBA")
    bbox = Image.fromarray((a > 0.05).astype(np.uint8) * 255).getbbox()
    if bbox:
        l, t, rr, bb = bbox
        img = img.crop((max(0, l - pad), max(0, t - pad), min(img.width, rr + pad), min(img.height, bb + pad)))
    img.save(dst)
    print(dst, img.size)

if __name__ == "__main__":
    key(sys.argv[1], sys.argv[2])
