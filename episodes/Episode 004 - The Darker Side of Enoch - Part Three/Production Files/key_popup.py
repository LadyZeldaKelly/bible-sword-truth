"""Episode 004 — cut the plain background out of the pop-up layers DP1–DP4 (-> public/ep004/popup, transparent PNG).
Same method as tools/key_light.py (flood fill from the border through background-coloured pixels), but the background
colour is sampled from the TOP row only: these layers run off the bottom/sides, so the border median is scenery."""
import sys
import numpy as np
from PIL import Image, ImageFilter

def key(src, dst, tol=40.0, pad=6):
    im = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
    h, w, _ = im.shape
    ref = np.median(im[0:3].reshape(-1, 3), axis=0)
    d = np.linalg.norm(im - ref, axis=2)
    lum = im.mean(axis=2); rlum = ref.mean()
    chroma = np.linalg.norm((im / np.maximum(lum[..., None], 1)) - (ref / max(rlum, 1)), axis=2) * 255
    cand = (d < tol) | ((lum > rlum * 0.70) & (chroma < 7) & (lum < rlum + 8))
    bg = np.zeros_like(cand); bg[0] = cand[0]; bg[:, 0] = cand[:, 0]; bg[:, -1] = cand[:, -1]
    while True:
        g = bg.copy()
        g[1:] |= bg[:-1]; g[:-1] |= bg[1:]; g[:, 1:] |= bg[:, :-1]; g[:, :-1] |= bg[:, 1:]
        g &= cand
        if (g == bg).all(): break
        bg = g
    m = Image.fromarray((bg * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
    bg = np.asarray(m) > 0
    a = Image.fromarray(((~bg) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))
    rgba = Image.fromarray(im.astype(np.uint8), "RGB").convert("RGBA"); rgba.putalpha(a)
    l, t, r, b = Image.fromarray(((~bg) * 255).astype(np.uint8)).getbbox()
    rgba = rgba.crop((max(0, l - pad), max(0, t - pad), min(w, r + pad), min(h, b + pad)))
    rgba.save(dst); print(dst, rgba.size, "ref", ref)

if __name__ == "__main__":
    key(sys.argv[1], sys.argv[2], *(float(x) for x in sys.argv[3:4]))
