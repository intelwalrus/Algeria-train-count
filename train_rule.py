"""Train detection rule, version 1.0, fixed 2026-12-26.

Input: S, an array [pass, band, across, along] of Sentinel-2 L2A brightness
(bands B02, B08, B03, B04, offset removed), resampled at 10 m so that the
railway runs along the middle row (row 26 of 53).
Written and tuned on Mauritania's iron ore railway. Not yet run on Algeria.
"""
import numpy as np, cv2

NEAREST = 12         # passes used for the normal background
MAX_HAZE = 4         # skip a pass if its overall change is larger than this (%)
START = -5           # a pixel joins a streak when this much darker than both sides (%)
JOIN = 15            # gaps up to about 15 pixels (150 m) are bridged
MIN_PIXELS = 25      # shortest streak logged: 250 m
STRONG = -9          # average darkness needed to count as a candidate (%)
LONG_M = 1000        # a "long" candidate is at least this many meters
MID = 26             # row of the track

def change(S, days, i):
    """Percent change of pass i against the median of the nearest passes."""
    near = np.argsort(abs(days - days[i]))[1:NEAREST + 1]
    ref = np.median(S[near], 0)
    return sum((S[i, b] / np.maximum(ref[b], 50) - 1) * 25 for b in range(4))

def streaks(x, good, row=MID, sign=1):
    """Dark streaks along one row. sign=-1 finds light streaks instead."""
    x = sign * x
    line = x[row - 2:row + 3].min(0)
    sides = np.median(np.r_[x[row - 6:row - 3], x[row + 4:row + 7]], 0)
    s = np.convolve(line - sides, np.ones(7) / 7, "same")
    t = ((s < START) & good).astype("u1")[None]
    t = cv2.morphologyEx(t, cv2.MORPH_CLOSE, np.ones((1, JOIN), "u1"))[0]
    e = np.flatnonzero(np.diff(np.r_[0, t, 0]))
    return [(int(a), int(b), int(b - a) * 10, float(s[a:b].mean()))
            for a, b in zip(e[::2], e[1::2]) if b - a >= MIN_PIXELS]

def run(S, dates, good, row=MID, sign=1):
    days = np.array([np.datetime64(d) for d in dates]).astype(int)
    used, out = [], []
    for i, d in enumerate(dates):
        x = change(S, days, i)
        if np.median(abs(x - np.median(x))) > MAX_HAZE:
            continue
        used.append(d)
        x = x - cv2.blur(x, (151, S.shape[2]))
        for a, b, m, dark in streaks(x, good, row, sign):
            if dark <= STRONG:
                out.append((d, a, b, m, round(dark, 1), "long" if m >= LONG_M else "short"))
    return used, out
