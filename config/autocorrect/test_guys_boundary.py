#!/usr/bin/env python3
"""Simulator for the guys+s/t typo boundary (v26.6).

Ports the ZMK typo-buffer + Getreuer trie walk, including a word break
recorded on the Space thumb press (before the SPACE keycode is emitted).
Also models the QMK 4-letter history, which clears on a non-letter
hold-tap press (Space/Lower).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HEADER = HERE.parent / "include" / "autocorrection_data.h"

KC_A, KC_Z, KC_SPC = 0x04, 0x1D, 0x2C
KC_1, KC_SLSH, KC_ESC, KC_BSPC, KC_ENT = 0x1E, 0x38, 0x29, 0x2A, 0x28
KC_DOT = 0x37  # HID period

# Totem right middle thumb: &lt LOWER SPACE
TOTEM_SPACE_POS = 36

def load_trie(path: Path):
    text = path.read_text()
    min_len = int(re.search(r"#define AUTOCORRECTION_MIN_LENGTH (\d+)", text).group(1))
    max_len = int(re.search(r"#define AUTOCORRECTION_MAX_LENGTH (\d+)", text).group(1))
    m = re.search(r"static const uint8_t autocorrection_data\[\d+\] = \{([^}]+)\}", text, re.S)
    if not m:
        raise SystemExit(f"could not parse trie array in {path}")
    data = [int(x) for x in re.findall(r"\d+", m.group(1))]
    return min_len, max_len, data


def char_to_kc(ch: str) -> int:
    if ch == " ":
        return KC_SPC
    if ch == ".":
        return KC_DOT
    if "a" <= ch <= "z":
        return ord(ch) - ord("a") + KC_A
    raise ValueError(ch)


class ZmkTrie:
    def __init__(self, min_len, max_len, data):
        self.min_len = min_len
        self.max_len = max_len
        self.data = data
        self.buf: list[int] = []

    def reset(self):
        self.buf = []

    def record_word_break(self):
        if self.buf and self.buf[-1] == KC_SPC:
            return
        self._append(KC_SPC)

    def _append(self, key: int):
        if len(self.buf) >= self.max_len:
            self.buf = self.buf[1:]
        self.buf.append(key)

    def feed_position_press(self, position: int) -> None:
        if 32 <= position <= 37:
            self.record_word_break()

    def feed_keycode(self, keycode: int) -> tuple[str, bool] | None:
        """Return (correction_suffix, swallow_trigger) if a typo matched."""
        if not (KC_A <= keycode <= KC_Z):
            if keycode == KC_BSPC:
                if self.buf:
                    self.buf.pop()
                return None
            if KC_1 <= keycode <= KC_SLSH and keycode != KC_ESC:
                if keycode == KC_ENT:
                    self.buf = []
                keycode = KC_SPC
                if not (self.buf and self.buf[-1] == KC_SPC):
                    self._append(KC_SPC)
                return self._match(keycode)
            self.buf = []
            return None
        self._append(keycode)
        return self._match(keycode)

    def _match(self, keycode: int) -> tuple[str, bool] | None:
        if len(self.buf) < self.min_len:
            return None
        state = 0
        code = self.data[state]
        for i in range(len(self.buf) - 1, -1, -1):
            key_i = self.buf[i]
            if code & 64:
                code &= 63
                while code != key_i:
                    state += 3
                    code = self.data[state]
                    if not code:
                        return None
                state = self.data[state + 1] | (self.data[state + 2] << 8)
            elif code != key_i:
                return None
            else:
                state += 1
                code = self.data[state]
                if not code:
                    state += 1
            code = self.data[state]
            if code & 128:
                backspaces = code & 63
                j = state + 1
                text = []
                while self.data[j]:
                    text.append(chr(self.data[j]))
                    j += 1
                suffix = "".join(text)
                if keycode == KC_SPC:
                    self.buf = [KC_SPC]
                    return (backspaces, suffix, False)
                self.buf = []
                return (backspaces, suffix, True)
        return None


def apply_keys(z: ZmkTrie, events: list[tuple]) -> str:
    """events: ('k', char) | ('pos', position) | ('kc', hid)
    Host string starts empty. Letter triggers that match are swallowed.
    Backspaces apply to the already-typed host string; correction suffix
    is then typed.
    """
    out: list[str] = []
    for ev in events:
        typ = ev[0]
        if typ == "pos":
            z.feed_position_press(ev[1])
            continue
        if typ == "k":
            kc = char_to_kc(ev[1])
            ch = ev[1]
        else:
            kc = ev[1]
            ch = {KC_SPC: " ", KC_DOT: "."}.get(kc)
        hit = z.feed_keycode(kc)
        if hit is None:
            if typ == "k":
                out.append(ch)
            elif typ == "kc" and ch is not None:
                out.append(ch)
            continue
        backspaces, suffix, swallow = hit
        for _ in range(backspaces):
            if out:
                out.pop()
        out.extend(suffix)
        if typ == "k" and not swallow:
            out.append(ch)
        elif typ == "kc" and not swallow and ch is not None:
            out.append(ch)
    return "".join(out)


# --- QMK model ---

class QmkHist:
    def __init__(self):
        self.hist: list[str] = []

    def clear(self):
        self.hist = []

    def begin_hold_tap(self, tap: str):
        """On press of a hold-tap, before it resolves."""
        if len(tap) != 1 or not ("a" <= tap <= "z"):
            self.clear()

    def feed_letter(self, ch: str) -> str | None:
        """Return 'guess'/'guest' if fixup fires, else None (letter types)."""
        if ch in ("s", "t") and self.hist == list("guys"):
            self.clear()
            return "guess" if ch == "s" else "guest"
        if "a" <= ch <= "z":
            if len(self.hist) < 4:
                self.hist.append(ch)
            else:
                self.hist = self.hist[1:] + [ch]
            return None
        self.clear()
        return None


def apply_qmk(events: list[tuple]) -> str:
    q = QmkHist()
    out: list[str] = []
    for ev in events:
        typ = ev[0]
        if typ == "th_press":
            q.begin_hold_tap(ev[1])
            continue
        if typ == "k":
            ch = ev[1]
            fix = q.feed_letter(ch)
            if fix is None:
                if "a" <= ch <= "z" or ch in " .":
                    out.append(ch)
            else:
                # BS x3 + uess/uest, trigger swallowed
                for _ in range(3):
                    if out:
                        out.pop()
                out.extend("uess" if fix == "guess" else "uest")
        elif typ == "th_tap":
            # resolved tap after press already cleared hist for non-letters
            ch = ev[1]
            q.feed_letter(ch)
            out.append(ch)
    return "".join(out)


def main() -> int:
    min_len, max_len, data = load_trie(HEADER)
    failed = 0

    def check(name, got, want):
        nonlocal failed
        ok = got == want
        print(f"{'OK' if ok else 'FAIL':4} {name}: {got!r} (want {want!r})")
        if not ok:
            failed += 1

    # ZMK sequences
    def zseq(events):
        return apply_keys(ZmkTrie(min_len, max_len, data), events)

    letters = lambda s: [("k", c) for c in s]

    def any_match(events):
        z = ZmkTrie(min_len, max_len, data)
        hits = []
        for ev in events:
            if ev[0] == "pos":
                z.feed_position_press(ev[1])
                continue
            kc = char_to_kc(ev[1]) if ev[0] == "k" else ev[1]
            hit = z.feed_keycode(kc)
            if hit:
                hits.append(hit)
        return hits

    # T after a Space thumb press must not match, even if the SPACE
    # keycode has not been emitted yet (hold-tap still unresolved).
    check(
        "zmk guys[thumb]t does not correct",
        any_match(letters("guys") + [("pos", TOTEM_SPACE_POS)] + letters("t")),
        [],
    )
    check(
        "zmk guys that (space typed before t)",
        zseq(letters("guys") + [("k", " ")] + letters("that")),
        "guys that",
    )
    check(
        "zmk guys said (space typed before s)",
        zseq(letters("guys") + [("k", " ")] + letters("said")),
        "guys said",
    )
    check(
        "zmk guys[thumb]s does not correct",
        any_match(letters("guys") + [("pos", TOTEM_SPACE_POS)] + letters("s")),
        [],
    )
    check(
        "zmk guys. then t",
        zseq(letters("guys") + [("k", ".")] + letters("t")),
        "guys.t",
    )
    check("zmk guess via guyss", zseq(letters("guyss")), "guess")
    check("zmk guest via guyst", zseq(letters("guyst")), "guest")
    check("zmk guessing", zseq(letters("guyssing")), "guessing")
    check("zmk guy", zseq(letters("guy")), "guy")
    check("zmk buys", zseq(letters("buys")), "buys")
    check("zmk buying", zseq(letters("buying")), "buying")
    check("zmk guys alone", zseq(letters("guys")), "guys")

    # Without the thumb-press break, the old race still matches (documents the bug).
    old = ZmkTrie(min_len, max_len, data)
    # no pos event
    old_out = apply_keys(old, letters("guys") + letters("t"))
    check("zmk guys+t with no space still corrects (guyst)", old_out, "guest")

    def qmk_fired(events):
        q = QmkHist()
        hits = []
        for ev in events:
            typ = ev[0]
            if typ == "th_press":
                q.begin_hold_tap(ev[1])
            elif typ == "k":
                fix = q.feed_letter(ev[1])
                if fix:
                    hits.append(fix)
            elif typ == "th_tap":
                q.feed_letter(ev[1])
        return hits

    check(
        "qmk guys[th_press space]t does not correct",
        qmk_fired(letters("guys") + [("th_press", " ")] + letters("t")),
        [],
    )
    check(
        "qmk guys that (space typed before t)",
        apply_qmk(letters("guys") + [("k", " ")] + letters("that")),
        "guys that",
    )
    check(
        "qmk guys said (space typed before s)",
        apply_qmk(letters("guys") + [("k", " ")] + letters("said")),
        "guys said",
    )
    check(
        "qmk guys[th_press space]s does not correct",
        qmk_fired(letters("guys") + [("th_press", " ")] + letters("s")),
        [],
    )
    check("qmk guys.", apply_qmk(letters("guys") + [("k", ".")] + letters("t")), "guys.t")
    check("qmk guess", apply_qmk(letters("guyss")), "guess")
    check("qmk guest", apply_qmk(letters("guyst")), "guest")
    check("qmk guessing", apply_qmk(letters("guyssing")), "guessing")
    check("qmk guy", apply_qmk(letters("guy")), "guy")
    check("qmk buys", apply_qmk(letters("buys")), "buys")
    check("qmk buying", apply_qmk(letters("buying")), "buying")
    check("qmk guys alone", apply_qmk(letters("guys")), "guys")

    # Old QMK race: T before space press is cleared
    check(
        "qmk guys+t with no space still corrects",
        apply_qmk(letters("guyst")),
        "guest",
    )

    print()
    print("failed:" , failed)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
