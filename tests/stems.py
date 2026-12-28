#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
# USB stems in the simulator: the ten channels as a computer records them (usbwav), from the real app and its USB AUDIO page.
# Mono stems, in mixer order: 3 drums, 4 bass, 5 guitar 1, 6 guitar 2, 7 lead, 8 vocals, 9 atmo, 10 FX.
# Stereo stems: 3 drums, 4 bass, 5-6 guitars, 7-8 lead and vocals, 9-10 atmo and FX.
#   python3 tests/stems.py     after: python3 base/tools/build.py app --host
import os, subprocess, sys, wave
import numpy as np

HOST = os.path.abspath("app/build/host/frost_host")
OUT = os.path.abspath("app/build/stems")
DRUMS, BASS, GTR1, GTR2, LEAD, VOX, ATMO, FX = range(2, 10)
PAGE = ["tap GLO", "tap GLO", "tap GLO", "expect view 19"]
DRY, WET, OFF = "turn K1 1\nturn K4 1", "turn K1 1\nturn K2 1", "turn K4 1\nturn K4 1"   # OFF: the default, stereo (K4 does nothing: every variant takes the same time, so PLAY falls on the same sample)
SDRY, SWET = "turn K1 1\nturn K1 1", "turn K1 2\nturn K2 1"
bad = 0


def ok(cond, what, note=""):
    global bad
    bad += not cond
    print(f"{'OK  ' if cond else 'FAIL'} [stems] {what}{'' if cond or not note else ': ' + str(note)}")


def run(name, setup, during=(), secs=8, flash=None):
    d = f"{OUT}/{name}"; os.makedirs(d, exist_ok=True)
    pre = [f"flash_load {flash}", "reboot"] if flash else []
    s = pre + ["jack in", "wait 5600", "expect steady_songs 1", *setup, "tap HOME", "tap PLAY", "usbwav u.wav", *during, f"wait {secs * 1000}",
               "usbwavstop", f"flash_dump {d}/flash.bin"]
    open(f"{d}/s.txt", "w").write("\n".join(s) + "\n")
    r = subprocess.run([HOST, f"{d}/s.txt", d], capture_output=True, text=True, cwd=d)
    log = r.stdout + r.stderr
    if r.returncode or "FAIL" in log or "unknown" in log:
        ok(False, f"{name}: script", [l for l in log.split("\n") if "FAIL" in l or "unknown" in l or l.startswith("line")][:4])
    with wave.open(f"{d}/u.wav") as w:
        assert w.getframerate() == 44100 and w.getsampwidth() == 2
        return np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels()).astype(float)


def rms(x): return float(np.sqrt((x ** 2).mean()))


dry = run("dry", PAGE + [DRY, "expect usb 1"])
wet = run("wet", PAGE + [WET, "expect usb 5"])
st = run("stereo", PAGE + [OFF, "expect usb 0"])
ok(dry.shape[1] == 10, "ten channels", dry.shape)
ok(np.array_equal(dry[:, :2], wet[:, :2]) and np.array_equal(dry[:, :2], st[:, :2]), "the master is the same sample for sample: dry, wet, stereo only")
ok(rms(dry[:, 0]) > 500, "the master sounds")
ok(not st[:, 2:].any(), "Stereo, the default: channels 3-10 are silent")
for c, n in ((DRUMS, "drums"), (BASS, "bass"), (GTR1, "guitar 1"), (GTR2, "guitar 2")):
    ok(rms(dry[:, c]) > 100 and rms(wet[:, c]) > 100, f"{n}: sounds dry and wet", (rms(dry[:, c]), rms(wet[:, c])))
ok(not np.array_equal(dry[:, 2:], wet[:, 2:]), "Dry and Wet differ")
ok(np.abs(dry[:, 2:]).max() < 32767 and np.abs(wet[:, 2:]).max() < 32767, "no stem clips")
ok(rms(wet[:, FX]) > 50 and rms(dry[:, FX]) < 1, "the reverb is on the FX stem, only when wet", (rms(wet[:, FX]), rms(dry[:, FX])))

# in time: the wet stems, mixed as the master pans them, give the master back without any delay
mid = dry[:, :2].mean(1)
mix = wet[:, [DRUMS, BASS, LEAD, VOX, ATMO, FX]].sum(1) + 0.5 * (wet[:, GTR1] + wet[:, GTR2])
lag = {k: np.corrcoef(mid[100:-100], np.roll(mix, k)[100:-100])[0, 1] for k in range(-64, 65)}
best = max(lag, key=lag.get)
ok(best == 0 and lag[0] > 0.98, "the wet stems add up to the master, in phase", (best, lag[best]))

# stereo stems: added up without any panning they are the master, its left, its right and its width
so = run("soff", PAGE + ["turn K4 2\nturn K4 1", "expect usb 0"])   # (as long as SWET)
sd, sw = run("sdry", PAGE + [SDRY, "expect usb 2"]), run("swet", PAGE + [SWET, "expect usb 6"])
ok(np.array_equal(sd[:, :2], st[:, :2]) and np.array_equal(sw[:, :2], so[:, :2]), "stereo stems: the master is the same")
ok(np.array_equal(sd[:, 2:6], dry[:, 2:6]), "stereo stems: drums, bass and guitars as the mono stems, dry")
cc = lambda a, b: np.corrcoef(a, b)[0, 1]
sl, sr = (sw[:, [DRUMS, BASS, c, c + 2, c + 4]].sum(1) for c in (GTR1, GTR2))
r = cc(sl, sw[:, 0]), cc(sr, sw[:, 1]), cc(sl - sr, sw[:, 0] - sw[:, 1])
ok(min(r) > 0.98, "stereo stems, wet: left, right and the stereo width add up to the master", r)
ok(not np.array_equal(sw[:, ATMO], sw[:, FX]) and rms(sw[:, ATMO] - sw[:, FX]) > 20, "stereo stems, wet: the reverb is stereo on 9-10")
ok(max(np.abs(sd[:, 2:]).max(), np.abs(sw[:, 2:]).max()) < 32767, "stereo stems: none clips")

# each fader mutes its own stem, and no other part leaks into it
MIX = PAGE + [DRY, "tap SEL"]
for c, n, page, k in ((DRUMS, "drums", MIX, 1), (BASS, "bass", MIX, 2), (GTR1, "guitar 1", MIX, 3), (GTR2, "guitar 2", MIX, 4)):
    x = run(f"mute{c}", page + [f"spin K{k} -200"], secs=5)
    others = [o for o in (DRUMS, BASS, GTR1, GTR2) if o != c]
    ok(not x[:, c].any() and all(rms(x[:, o]) > 10 for o in others), f"{n} at 0: its stem is silent, the others play")
# effects held on the FX page (keys from F3): the master stays the same with stems on or off, voices and bell land on their own stems
HOLD = lambda *k: ["wait 1500", "tap FX"] + [f"key {x} down" for x in k]
for n, k in (("Bell", (10,)), ("Whisper", (13,)), ("Monk choir", (17,)), ("Basement and Reverse", (5, 1))):
    a, b, c = (run(f"fx{k[0]}_{m}", PAGE + turn, HOLD(*k), secs=5) for m, turn in (("dry", [DRY]), ("wet", [WET]), ("off", [OFF])))
    ok(np.array_equal(a[:, :2], c[:, :2]) and np.array_equal(b[:, :2], c[:, :2]), f"{n}: the master is the same with stems on or off")
    if k[0] in (10, 17): ok(rms(a[:, FX]) > 20 and not a[:, VOX].any(), f"{n}: on the FX stem", rms(a[:, FX]))
    if k[0] == 13: ok(rms(a[:, VOX]) > 20 and not a[:, FX].any(), f"{n}: on the vocals stem", rms(a[:, VOX]))
    if k[0] == 5: ok(np.abs(b).max() < 32767 and rms(b[:, GTR1]) > 20, f"{n}: the wet stems sound and do not clip")

for n, k, c, o in (("Bell", 10, ATMO, LEAD), ("Whisper", 13, LEAD, ATMO), ("Monk choir", 17, ATMO, LEAD)):
    q, a = (run(f"sfx{k}_{m}", PAGE + [SDRY], h, secs=5) for m, h in (("no", ["wait 1500", "tap FX"]), ("on", HOLD(k))))
    d = [rms(a[:, i] - q[:, i]) for i in (c, c + 1, o, o + 1)] if len(a) == len(q) else [rms(a[:, i]) for i in (c, c + 1, o, o + 1)]
    ok(rms(a[:, c]) > 20 and rms(a[:, c] - a[:, c + 1]) > 5, f"stereo stems, {n}: on {c + 1}-{c + 2}, in stereo", d)

# levels: MASTER and full level
full = run("full", PAGE + ["turn K1 1", "turn K3 1", "expect usb 9", "expect usb_audio_full 1", "master 1500"])
low = run("low", PAGE + [DRY, "expect usb_audio_full 0", "master 1500"])
r = [rms(full[:, c]) / max(rms(low[:, c]), 1e-9) for c in (0, DRUMS, BASS, GTR1)]
ok(min(r) > 1.5 and max(r) / min(r) < 1.02, "Level: full ignores MASTER, else master and stems follow it alike", r)

# the settings survive a power cycle
run("save", PAGE + ["turn K2 1", "turn K1 1", "turn K3 1", "turn K1 1", "expect usb 14", "tap SAVE", "wait 1500"], secs=1)
run("load", PAGE + ["expect usb 14", "expect usb_audio_full 1"], secs=1, flash=f"{OUT}/save/flash.bin")
print(f"stems.py: {bad} findings")
sys.exit(1 if bad else 0)
