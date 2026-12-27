"""Visibility check for rule 7: paint artificial trains into images, count how many the rule finds.

A train is a dark strip covering a share of each pixel it crosses. The share is
set separately for 20 artificial trains in artificial_trains.csv, tuned so that
each one, painted on Mauritania's ore railway, measures as dark as one of the 20
real trains confirmed there. On other ground the same train covers the same share
of the pixel, so it is harder to see where the ground is already dark.
"""
import numpy as np, cv2, csv
from train_rule import streaks, STRONG, LONG_M, MID

DARK = np.array([571, 851, 556, 610.])   # brightness of a train in B02, B08, B03, B04
SPREAD = np.array([0.2, 0.6, 0.2])       # share of the strip falling in 3 neighboring rows

def load_trains(path):
    return [float(r["share_of_pixel"]) for r in csv.DictReader(open(path))]

def paint(img, start, length, share):
    """img [band, across, along]. Returns a copy with one train added on the track."""
    out = img.copy()
    s = (SPREAD * share)[None, :, None]
    part = (slice(None), slice(MID - 1, MID + 2), slice(start, start + length))
    out[part] = out[part] * (1 - s) + DARK[:, None, None] * s
    return out

def score(img, ref):
    """Percent change against the normal background, slow variation removed (as in train_rule.run)."""
    x = sum((img[b] / np.maximum(ref[b], 50) - 1) * 25 for b in range(4))
    return x - cv2.blur(x, (151, img.shape[1]))

def found(img, ref, good, start, length, share):
    """True if the rule reports a long candidate covering over half of the painted train."""
    for a, b, m, dark in streaks(score(paint(img, start, length, share), ref), good):
        if dark <= STRONG and m >= LONG_M and min(b, start + length) - max(a, start) > length / 2:
            return m
    return 0
