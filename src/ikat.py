"""Generate the site's ikat cloth. Every vertical thread is dyed with a slightly
shifted copy of the motif, which is what gives real atlas and adras its feathered edge."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

OUT = Path(__file__).parent.parent / "docs/assets/img"
C = dict(plum="3a0a26", pom="b3123f", saffron="f6b51e", teal="0b6e78", silk="fff4f2", pink="f08aa0")
rgb = lambda k: np.array([int(C[k][i:i + 2], 16) for i in (0, 2, 4)], np.uint8)

def cloth(name, seed, rings, ground, second, w=960, h=1200, repeat=2, thread=3):
    rng = np.random.default_rng(seed)
    n = w // thread
    walk = np.convolve(rng.normal(0, 1, n + 12), np.ones(6) / 6, "valid")[:n] * 16
    shift = np.repeat(walk + rng.normal(0, 6, n), thread)[:w]
    x, y = np.meshgrid(np.arange(w), np.arange(h))
    y = (y + shift[x]) % h
    X, Y = x / (w / repeat), y / (h / 2)
    # large motifs sit on a staggered lattice, small ones fill the gaps between them
    off = lambda t, o: np.abs((t - o + .5) % 1 - .5) * 2
    big = lambda ox, oy: (off(X, ox) * 1.75) ** 1.5 + (off(Y, oy) * 1.5) ** 1.25 + .06 * np.cos(off(Y, oy) * 22)
    small = lambda ox, oy: np.hypot(off(X, ox) * 1.9, off(Y, oy) * 1.3)
    a = np.zeros((h, w, 3), np.uint8); a[:] = rgb(ground)
    g = np.minimum(small(.5, 0), small(0, .5))
    for r, k in zip((.50, .38, .20), second): a[g < r] = rgb(k)
    d = np.minimum(big(0, 0), big(.5, .5))
    for r, k in rings: a[d < r * .8] = rgb(k)
    shade = np.repeat(rng.uniform(.93, 1.04, n), thread)[:w]
    a = np.clip(a * shade[None, :, None], 0, 255).astype(np.uint8)
    Image.fromarray(a).save(OUT / f"{name}.webp", quality=72, method=5)

std = [(.92, "plum"), (.80, "saffron"), (.62, "pom"), (.42, "silk"), (.28, "teal"), (.13, "saffron")]
cloth("ikat-pom", 7, std, "pom", ("silk", "plum", "saffron"))
cloth("ikat-teal", 11, [(.92, "silk"), (.8, "pom"), (.58, "saffron"), (.38, "plum"), (.16, "pink")], "teal", ("saffron", "pom", "silk"))
cloth("ikat-saffron", 19, [(.92, "plum"), (.82, "silk"), (.62, "pom"), (.36, "saffron"), (.17, "teal")], "saffron", ("pom", "silk", "plum"))
cloth("ikat-plum", 23, [(.92, "pom"), (.78, "pink"), (.58, "plum"), (.42, "saffron"), (.2, "pom")], "plum", ("teal", "silk", "pom"))
