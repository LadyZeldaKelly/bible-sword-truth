"""Cut a plain light (white/cream) studio background out of a paper-cut pop-up layer -> transparent PNG, cropped.
Background = pixels connected to the image border whose colour is close to the sampled border colour (flood fill),
so light paper INSIDE the layer is kept. Soft 2-px edge; shadows on the background are removed with it."""
import sys
import numpy as np
from PIL import Image, ImageFilter

def key(src, dst, tol=34.0, pad=6):
    im = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
    h, w, _ = im.shape
    border = np.concatenate([im[0], im[-1], im[:, 0], im[:, -1]])
    ref = np.median(border, axis=0)
    # distance from the background colour; also accept the background's soft shadow (darker, same hue)
    d = np.linalg.norm(im - ref, axis=2)
    lum = im.mean(axis=2); rlum = ref.mean()
    chroma = np.linalg.norm((im / np.maximum(lum[..., None], 1)) - (ref / max(rlum, 1)), axis=2) * 255
    cand = (d < tol) | ((lum > rlum * 0.62) & (chroma < 9) & (lum < rlum + 8))
    bg = np.zeros_like(cand); bg[0] = cand[0]; bg[-1] = cand[-1]; bg[:, 0] = cand[:, 0]; bg[:, -1] = cand[:, -1]
    while True:   # geodesic dilation: grow from the border through background-coloured pixels only
        g = bg.copy()
        g[1:] |= bg[:-1]; g[:-1] |= bg[1:]; g[:, 1:] |= bg[:, :-1]; g[:, :-1] |= bg[:, 1:]
        g &= cand
        if (g == bg).all(): break
        bg = g
    m = Image.fromarray((bg * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
    bg = np.asarray(m) > 0
    a = Image.fromarray(((~bg) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))
    rgba = Image.fromarray(im.astype(np.uint8), "RGB").convert("RGBA"); rgba.putalpha(a)
    bbox = Image.fromarray(((~bg) * 255).astype(np.uint8)).getbbox()
    if bbox:
        l, t, r, b = bbox
        rgba = rgba.crop((max(0, l - pad), max(0, t - pad), min(w, r + pad), min(h, b + pad)))
    rgba.save(dst); print(dst, rgba.size)

if __name__ == "__main__":
    key(sys.argv[1], sys.argv[2], *(float(x) for x in sys.argv[3:4]))
