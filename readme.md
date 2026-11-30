<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/docs/images/TOTEM_logo_dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="/docs/images/TOTEM_logo_bright.svg">
  <img alt="TOTEM logo font" src="/docs/images/TOTEM_logo_bright.svg">
</picture>

# ZMK config for the Totem

Colemak-DH keymap ported from Aric's Clickety Split Leeloo
(`ariccb/qmk_firmware`, branch `dev_branch`). The live keymap is
[`config/totem.keymap`](config/totem.keymap). Adaptive-key rules are in
[`config/adaptive.dtsi`](config/adaptive.dtsi). How those rules behave, and
where they differ from the QMK engine, is written up in
[docs/adaptive-keys-analysis.md](docs/adaptive-keys-analysis.md).

Hardware and the build guide: <https://github.com/GEIGEIGEIST/totem>

![TOTEM layout](/docs/images/TOTEM_layout.svg)

The diagram is drawn from `config/totem.keymap` with keymap-drawer (see
[docs/keymap-drawer](docs/keymap-drawer/README.md)). Layout version: v26.7.

Current layout (v26.7): the key under O (position 30) is Backspace
on Colemak, Lower, Raise, and Nav. `/` is the right inner thumb (35, hold
Raise). The `?` combo is period + Backspace, positions 29 30. Adaptive
keys and letter-position combos (including E+I `=`) are Colemak-DH only;
they do not fire on QWERTY or Canary. U+Y types `ue` by default, and
`uy` when the previous letter was B or G (buy, guy). After `guys`, an
immediate following S becomes `guess` and an immediate following T
becomes `guest` (so `guessing` works). A space or other non-letter after
`guys` ends that fixup, so `guys that` and `guys said` stay unchanged.
Period+Backspace `?`, comma+period `_`, and the outer-pinky Caps Word
combo still work on QWERTY and Canary, because those keys are the same.


v18 changes: letter combos misfired on rolls (e then i gave `=`). Every
combo except the outer-pinky Caps Word pair (35 ms) and L+U+Y Nav
(70 ms) now has a 30 ms window (was 50; I+O was 35) and
`require-prior-idle-ms = <150>` (I+O already had it), so a combo cannot
fire within 150 ms of another key press. The Lower terminal combos get
the same. ZMK has no must-hold option, so after a 150 ms pause a roll
inside 30 ms can still fire. The Leeloo QMK build also needs both keys
held 45 ms. A combo's own output does not reset the idle timer, so I+O
can still be tapped again and again. A Backspace key press does reset it
here (unlike the Leeloo). The diagram is unchanged.

v17 changes: the base right outer pinky (31) is plain Backspace
(`&kp BSPC`, no hold, the host repeats it at once); it was `'` on tap and
Backspace on hold (`&apos_bspc 0 SQT`). The key under `o` (30) is plain
`'` (`&kp SQT`, Shift+tap `"`, no hold); it was `/` with hold Cmd+Alt.
The right inner thumb (35) is `/` with hold Cmd+Alt again
(`&os_galt_tab 0 FSLH`, back to the v13-v14 thumb timing: balanced,
200 ms, 120 ms quick-tap). Raise, Nav and System leave 35 transparent, so
it is `/` there too. Combos keep their positions: `.` + `'` (29 30) is
`?`, H + `,` is `"`, and Esc/Shift + Backspace (20 31, 35 ms) toggles Caps
Word. Backspace being a combo key means its press waits up to 35 ms.
Nav keeps Backspace on 31, and 30 there is Forward. `&apos_bspc` is still
defined but not on a key. Kanata is unchanged.

v15 changes: the base right inner thumb (35) is plain Backspace
(`&kp BSPC`, repeats at once). `/` with hold Cmd+Alt moved back under `o`
(30, `&os_galt_tab 0 FSLH`) with the strict Z/Q pinky timing: 320 ms,
200 ms prior-idle, held while a left-hand key or any thumb is pressed and
released. QWERTY and Canary leave 30 transparent. Nav: the right outer
pinky (31, the `'` key) is Backspace (was blank) and the right thumbs are
transparent (were Enter, Backspace, period). System: Sleep is on Z (21)
and Previous profile moved to O (19), the old Sleep spot. The I+O
Backspace combo has no `layers` line, so it works on every layer.
Home-row mods: every thumb (32-37) is a hold trigger for every mod
hold-tap, both hands, so hold Alt and tap Enter is Alt+Enter (before v15
a same-side thumb inside the tapping term made the mod a tap). `hrm_lw` /
`hrm_in_lw` are gone: `hrm_l` / `hrm_in_l` now do what they did. `a_nav`
keeps the right thumbs only. Raise's right inner thumb falls through, so it
is Backspace there too. v14 had no ZMK changes.

v13 changes: the base key under `o` (30, bottom row, where `/` was) is
plain Backspace (`&kp BSPC`, no hold, so the host repeats it). `/` moved
to the right inner thumb (35): tap `/`, Shift+tap `?`, hold Cmd+Alt
(`&os_galt_tab 0 FSLH`, Win+Alt in Windows mode as before; balanced, 200 ms,
120 ms quick-tap, like the other thumbs). The Tab thumb (34) holds plain
Alt (`&mt LALT TAB`, was Cmd+Alt). The `E/ E,` adaptive key (`&ak_sl`) is
removed, since it would turn a typed e/ on the thumb into e,. Combos are
by position, so `.` + `/` (`?`) is now `.` + the Backspace key. Raise
leaves the right inner thumb transparent, so it is `/` with the Cmd+Alt
hold there too (was Backspace).

v12 changes: the base right inner thumb (35) is Backspace (was `` ` ``).
Lower swaps them: `` ` `` is the right inner thumb (was `~`) and `~` is the
outer left thumb (was `` ` ``). The I+O Backspace combo already repeats on
ZMK: ZMK does not count a combo's own output as typing, so only the
first I+O needs the 150 ms pause.

v11 changes: the left outer pinky taps Esc and holds Shift (was Hyper);
`z` holds Hyper (was Shift); `q` holds Cmd+Ctrl+Alt (was Hyper). Z and Q
use the strict inner-column Cmd timing (`&hrm_in_l`: 200 ms prior-idle,
right-hand key released while held, or 320 ms). Canary's W on the Z key
holds Hyper with the same timing. Both outer pinkies still toggle Caps
Word.

v10 changes: the right outer pinky taps `'` and holds Backspace (repeats
from 0.75 s); Backspace is the I+O combo (it replaces the I+O apostrophe);
both outer pinkies toggle Caps Word; Lower has `\` on the inner left thumb
and `/` under base `/`; Raise has Shift-Tab on the inner left thumb, Back on
O, and no second Next on `;`.

## How to flash

- On GitHub, open Actions and download the latest `firmware.zip`.
- Connect the left half, press reset twice, and copy
  `totem_left-xiao_ble__zmk-zmk.uf2` onto the drive that appears.
- Repeat with the right half and `totem_right-xiao_ble__zmk-zmk.uf2`.

This firmware binds mouse keys on Raise's left hand and keeps the pointing
HID report on. A host that paired before pointing was enabled still needs
to forget the keyboard and pair again. Lower does not send move, scroll,
or clicks. There is
no settings_reset image in this build. Clearing bonds from the host plus
`&bt BT_CLR` on Adjust or System drops the Bluetooth profile and does not
clear the saved Mac/Windows choice. A fresh board boots in Windows mode.
A board that already saved a mode keeps it until the System-layer Win key
is pressed once, or until settings are wiped. See Mac and Windows.

The keymap editor at <https://nickcoutsos.github.io/keymap-editor/> can edit
`config/totem.keymap`. Leave `#include "adaptive.dtsi"`, `#include "os.dtsi"`,
and `#include <dt-bindings/zmk/pointing.h>` in place. The editor keeps those
includes and the `&ak_*`, `&os_*`, and pointing bindings (`&mmv`, `&mkp`,
`&msc`). Adaptive-key trigger nodes are edited in the dtsi.

## Key positions

38 keys. Bindings are listed in this order:

```
  0  1  2  3  4        5  6  7  8  9
 10 11 12 13 14       15 16 17 18 19
 20 21 22 23 24 25    26 27 28 29 30 31
       32 33 34       35 36 37
```

`20` and `31` are the outer pinky keys. Left thumbs, outer to inner, are
`32 33 34`. Right thumbs, inner to outer, are `35 36 37`.

Hold-taps below are written `hold/tap`.

## Base, Colemak-DH

```
Q/CCA w* f*  p*  b          j*  l*  u   y*  ;
A/Nv Alt Sft Ctl Cmd       Cmd Ctl Sft Alt  o
Esc/Sf Z/Hy x*  c   d   v*     k   h   ,   .   '   Bspc
   Cmd/Enter  Lower/OSft  Alt/Tab   //CA   Lower/Space  Raise/Del
```

A star is an adaptive key, the second key of a rule. Home-row mods, Mac
mode: ring Alt, middle Shift, index Ctrl, inner column Cmd (`g` and `m`).
`a` taps A and holds Nav. `o` is a plain letter. `q` taps Q and holds
Cmd+Ctrl+Alt. `z` taps Z and holds Hyper. Both use the `&hrm_in_l`
timing. The left outer pinky (the key below
the home pinky) is Esc on tap and Shift on hold. The right outer pinky
is plain Backspace (v17). The key under `o` is plain `'` (v17). QWERTY and
Canary leave the pinkies transparent, so they inherit that pair. Hyper
is Left Ctrl + Left Shift + Left Alt + Left GUI, and Cmd+Ctrl+Alt is
the same without Shift, in both OS modes. Windows mode swaps Ctrl and GUI, and a chord that
already holds both still sends both.

Thumbs:

| Thumb | Key | Tap | Hold |
| --- | --- | --- | --- |
| Left outer | 32 | Enter | Command (`LGUI`) |
| Left middle | 33 | One-shot Shift | Lower |
| Left inner | 34 | Tab | Alt (v13, was Command+Alt) |
| Right inner | 35 | `/` (v17, was Backspace in v15-v16) | Command+Alt |
| Right middle | 36 | Space | Lower |
| Right outer | 37 | Delete | Raise |

One-shot Shift on the middle left thumb and Space on the middle right thumb
both hold Lower. The left middle thumb is `&ns_lower LOWER LSHFT`: tap is
`&sk LSHFT` (Shift for the next key, 1 s, quick-release), hold is Lower,
balanced at 200 ms with a 120 ms quick-tap. (Before v8 the tap was
`&next_sentence`: period, space, one-shot Shift. That macro is still
defined but not on a key.) Backspace is the right outer pinky (v17, plain), the I+O combo (every layer), the Raise middle thumb,
and the Nav right outer pinky (v15). The key under `o` is plain `'` (v17).
The outer left thumb is `&mt LGUI ENTER`, balanced at
200 ms, and `z` uses that same mod-tap. Windows mode swaps that Command
to Ctrl, the same as the other Cmd keys. Raise replaces that thumb with
`&os_enter`: Cmd+Enter on Mac, Ctrl+Enter on Windows. The inner left thumb is
`&mt LALT TAB` (v13): tap Tab, hold Alt. The inner right thumb is
`&os_galt_tab 0 FSLH` (v13-v14, v17; under `o` in v15-v16): tap `/`, hold Command+Alt. Mac sends Cmd+Option.
Windows sends Win+Alt. The `0` is unused, because that hold takes no
parameter. The outer right thumb is
`&lt RAISE DEL`. Nav is the left home pinky (`a`, or `c` on
Canary). Adjust is not on a thumb. Repeat stays on the Adjust layer.

QWERTY and Canary leave the thumbs and both pinkies transparent, so they
inherit this row. `&to` keeps Base underneath them.

## QWERTY

```
Q/Hy w*  e   r   t          y*  u   i   o   p*
A/Nv Alt Sft Ctl Cmd       Cmd Ctl Sft Alt  ;
Esc/Sf Z/Hy x* c   v*  b      n   m   ,   .   /* Qp/Bs
        (same thumbs and outer pinkies as Base)
```

`f` is Ctrl and adaptive, `j` is Ctrl and adaptive, `l` is Alt and
adaptive. Those three use their own hold-taps so a tap still runs the
adaptive rule. `g` and `h` are the inner-column Cmd keys.

The holds match Colemak, and only the letters move. Q holds Cmd+Ctrl+Alt. A holds
Nav. Position 21 is Z with Hyper (`&hrm_in_l LS(LC(LA(LGUI))) Z`). Home-row mods sit on
the same fingers. Thumbs and both outer pinkies are transparent, so they
inherit Base. Semicolon is the plain right home pinky.

## Canary

The Leeloo Canary, including the Q/W swap noted in that keymap.

```
Q/CCA l* y*  p*  b          z   f*  o   u   ;
C/Nv Alt Sft Ctl Cmd       Cmd Ctl Sft Alt  a
Esc/Sf w*/Hy j* v*  d   k      x*  h   ,   .   /* Qp/Bs
        (same thumbs and outer pinkies as Base)
```

Shift stays on position 21, the Colemak Z key. On Canary that letter is
W, so the hold is Hyper and the tap is adaptive W
(`&mt_w LS(LC(LA(LGUI))) 0`), with the same timing as Z. Position 5 is plain Z (`&kp Z`). Z has no
adaptive rule. The left home pinky taps Canary's `c` and holds Nav. That
is the same physical key as Colemak `a`. Canary's `a` is the right home
pinky and is a plain letter. Q holds Cmd+Ctrl+Alt. Thumbs and both outer pinkies
stay transparent and inherit Base.

## Lower

Hold either middle thumb (one-shot Shift on the left, Space on the right). This layer used to be Num. The left hand is the
Leeloo Lower symbol block, in that order. The right hand is the Leeloo
numpad, with the operators that fit beside it.

Leeloo's far-left column does not have its own column here. The left
outer pinky is `|` (it was plain Shift before v8). `~` is the outer
left thumb (v12, was backtick), and backtick is the inner right thumb. The middle left thumb is
Space on this layer: when Lower is held on the right Space thumb, the left
middle thumb types Space (when Lower is held on the left middle thumb
itself, that binding is not reached). `\` is the inner left thumb, under
base Tab (v10; it was Shift-Tab, which moved to the same thumb on Raise).

The home row has home-row mods with the base order and timing (v8):
`[` Alt, `(` Shift, `)` Ctrl, `]` Cmd (`&hrm_l` / `&hrm_in_l`), and `&`
Cmd, `4` Ctrl, `5` Shift, `6` Alt (`&hrm_in_r` / `&hrm_r`). Hold `(` and
tap the `\` thumb for `|`: since v15 every thumb is a hold trigger for
the mods, so the old Lower copies (`&hrm_lw`, `&hrm_in_lw`) are gone. Windows mode swaps Ctrl and Cmd here as on the base.

```
 !   <   >   =   ^          *   7   8   9   :
 #   [   (   )   ]          &   4   5   6   +
 |   @   $   {   }   %      0   1   2   3   /   -
   ~   Spc   \               `   0   .
```

v8 moves: `:` took `+` (top right, under base `;`), `+` took `-` (under
base `o`), `-` took `|` (right outer pinky, under base Backspace), `\` took
`/` (under base `/`; base already has `/`), and `|` took Shift (left outer
pinky). v10 moves: `/` took `\` (under base `/`) and `\` took Shift-Tab
(inner left thumb).

`! @ # $ % ^ & * +` are the shifted number-row symbols (`*` is Shift+8,
`&` is Shift+7, `%` is Shift+5, `+` is Shift+=). `-` is the minus key.
`\` is backslash. `|` is pipe. `~` is Shift+grave. `0` through `9` are the
number keys, not the keypad. `0` is plain: it does not turn into Space
after an operator.

The right index column is `* & 0`. `7 8 9` / `4 5 6` / `1 2 3` sit to its
right. `:` and `+` are the outer column, `/` is the key that used to be
adaptive `0`, and `-` is the right outer pinky.
`0` is the key beside `1`, where `~` was. `` ` `` is the inner right thumb
(`&kp GRAVE`, v12, was `~`). The middle right thumb is `0` and the outer right thumb
is `.`, so a number can be typed with Lower held on the left middle thumb.
Because the outer right thumb is `.` while Lower is held, Lower-then-Raise
no longer reaches System. Hold Raise first (see System).
One-shot Shift is not on this layer. It is the tap of the base left
middle thumb.

`:` is its own key (top right) since v8, and still Shift plus the base
semicolon.

Mouse move, scroll, and clicks used to be the left hand of this layer.
They are on Raise's left hand now. Lower does not bind them. The firmware
still compiles pointing, so the Bluetooth report does not change.

Terminal chords follow the digit keys: `7+9` opens a terminal (`Ctrl+Grave`
on Mac, `Win+Grave` in Windows mode), `7+8` next, `8+9` previous. There is
no three-key new-terminal chord. `7+8+9` is sticky Nav on every layer,
including Lower.
Next and previous are Shift+Cmd+[ / ] on Mac and Shift+Ctrl+[ / ] in
Windows mode.

## Nav

Hold the left home pinky (`a` on Colemak and QWERTY, `c` on Canary).
That hold reaches both hands, including the F-keys and the left thumbs
on this layer. Apps stays on the outer left thumb. Space is the middle
thumb of this layer. The app switcher
is the inner thumb, reached by the pinky hold, or with Nav toggled on.

```
 ·   F9  F10 F11 F12       C-PgUp  Home  Up   End  ·
Nav  F5  F6  F7  F8       C-S-Tab Left Down Right C-Tab
Esc  ·   F1  F2  F3  F4    Back   PgUp  AddCur PgDn Fwd  Bspc
   Apps  Space  Switch      (base: //CA  Lower/Space  Raise/Del)
```

v15: the right outer pinky (31, under `'`) is Backspace, and the right
thumbs are transparent, so they match base.

F9–F12 and F5–F8 are the four inner columns. F1–F4 are one key to the
right of that, so the key beside the outer pinky is blank and F4 is the
inner bottom key. The home pinky is the Nav hold and stays transparent.
The top pinky is blank (`&none`). The outer pinky still falls through
to Esc/Shift. Zoom reset is not on this layer. F3 and F4 took the keys
that were zoom out and zoom in, and F4 then took the zoom-reset key.

`Apps` shows open windows: Control+Down on Mac
(App Exposé), Win+Tab (Task View) on Windows. `Switch` goes to the next
most recent application: Cmd+Tab on Mac, Alt+Tab on Windows. Tab is tapped
once (10 ms) and the modifier stays down until the key is released.
Both are `&os_apps` and `&os_switch`, so they follow Mac/Windows mode.

Previous tab and next tab sit beside the left and right arrows. They are
`&os_tab_prev` and `&os_tab_next`: Ctrl+Shift+Tab and Ctrl+Tab on Mac and
on Windows. A plain `&kp LC(TAB)` would become Win+Tab after the Windows
swap, so these go out with passthrough. Browser Back is `&os_back` on the
bottom-left of that block (Cmd+[ on Mac, Alt+Left on Windows). `Fwd`
stays browser forward (Cmd+Right on Mac, Alt+Right on Windows).

`AddCur` is Cmd+Alt+Down (VS Code add cursor). The key beside End is
blank. The right outer pinky is Backspace (v15). The Leeloo's 800 ms app-switch timer
and the encoder super-tab are not reproduced.

Sticky Nav is L+U+Y (positions 6, 7, and 8), 70 ms, on every layer.
The binding is `&nav_lock NAV`, so the same chord turns it off. While it
is latched, the left XIAO LED slow-blinks blue. Holding the left pinky
is momentary Nav and does not blink. Adjust uses the same `&nav_lock`.

## Raise

Hold the outer right thumb (Delete). This layer used to be called Sym.
The left hand is the mouse block that used to sit on Num. The right hand
is volume, mute, and media on the Colemak letters, then select word and
browser back and forward.

```
  ·    RClk Up  LClk MClk      Vol- Vol+ SpkMute ·  ·
 (A)   Left Down Right ScrlUp  Mic  Prev Play Next Back
  ·  ·  ·    ·   (D) ScrlDn     ·  SelWd SelPart Line ·  Fwd
  Cmd+Ent  ·   S-Tab         ·   Backspace  Delete
```

The pointer is an inverted T: up is Colemak F (top middle), and left,
down, and right are R, S, and T on the home row. Wheel up is G and wheel
down is V, the inner column. Right click is W, left click is P, and middle
click is B, all on the top row. Q, the outer pinky, Z, X, and C are blank.
A still falls through to its Nav hold and D falls through to D. R, S, T,
and G are not home-row mods while Raise is held, and the right home row
is media keys, so there is no Shift-click or Cmd-click on this layer.

Volume and mute follow the Colemak letters on the right:

| Letter | Position | Key |
| --- | --- | --- |
| J | 5 | Volume down |
| L | 6 | Volume up |
| U | 7 | Speaker mute |
| Y | 8 | Transparent. Falls through to Y. Play/pause is not here |
| ; | 9 | Blank (v10; was a second Next track) |
| M | 15 | Mic mute, Ctrl+Alt+Cmd+M |
| N | 16 | Previous track |
| E | 17 | Play/pause. This key already had it |
| I | 18 | Next track |
| O | 19 | Browser back (v10; was under `/`), beside Fwd |

Mic mute is only on M. Previous track is only on N. Speaker mute is only
on U. Volume down is only on J, not also on the bottom row. Y is not
play/pause. Next track is only on I. On the Totem the outer pinky (Fwd,
31) is on the bottom row, so Back on O (19) sits diagonally above it;
the key under `/` (30) is blank. `Mic` is Ctrl+Alt+Cmd+M, so swapping Ctrl and Cmd
does not change it.

The outer left thumb is `&os_enter`: Cmd+Enter on Mac, Ctrl+Enter on
Windows. The inner left thumb is Shift-Tab (v10, from Lower). The middle left thumb
falls through to one-shot Shift / Lower. Backspace and Delete stay on the right:
the middle right thumb is a plain `&kp BSPC` while Raise is held, so that
key does not become Space.

`SelWd` taps Option+Shift+Right on Mac and Ctrl+Shift+Right on Windows.
Each tap extends the selection by one word. `SelPart` is
Alt+Ctrl+Shift+Right, which becomes Alt+Win+Shift+Right in Windows mode.
`Line` taps Cmd+Left, then Cmd+Shift+Right, on Mac. On Windows it taps
Home, then Shift+End. `Back` and `Fwd` are browser back and forward:
Cmd+[ and Cmd+] on Mac, Alt+Left and Alt+Right on Windows. Nav still
has the other forward, Cmd+Right / Alt+Right.

The coding symbols that were on this hand are not on Raise. `< > = ( ) [ ] { } + - * / | \` are on Lower. `_` is the comma+dot combo. `?` is the `.`+`/` combo. `! @ # $ % ^ & *` are keys on Lower. Backtick is Lower's outer left
thumb, and Shift plus that key is `~`. Adjust still has a backtick
too. `H+,` types `"`. The right outer pinky taps `'`.
`;` and `:` stay the base semicolon key. `.` stays the base dot.

Where the old Raise keys went:

| Old Raise key | Now |
| --- | --- |
| Mouse move, clicks, scroll | Raise, left hand. This is the block that used to be on Num. Lower does not keep it |
| Zoom out, zoom in, zoom reset | Off the keymap. F1–F4 took the left bottom of Nav, including the old zoom-reset key. Brightness stays on Adjust. Repeat stays on Adjust |
| `()` / `<>` macro, arrow snippet, `[]` / `{}` macro | Adjust, in the old non-US `#`, Scroll Lock, and Num Lock spots. `L U Y` toggles Nav. `` ` `` stays on Adjust |
| Volume, mute, mic mute, previous, play, next, select word / part / line, browser back and Cmd+] forward | Raise, right hand. Vol− on J, Vol+ on L, speaker mute on U, mic on M, previous on N, play on E, next on I, back on O |

The on-Raise key that toggled Raise while the layer was held is not copied.
It could not lock the layer. Adjust's Raise toggle is the lock that works.

## Adjust

Adjust is not on a thumb. The layer is still here, and Bluetooth still
lives on it. The Leeloo was wired.

```
Reset ClearBT OutToggle BT0 BT1     Base  QWERTY Canary ()  (unlock)
Boot  NextBT  BT2  BT3  BT4          Lower Nav  Raise  `  Sleep
Esc   PrevBT  Bri+ Bri- Repeat Caps  Ins  PrtSc Arrow []  CapsWord Bsp
   (held)   Tab   Space            Enter  (held)  Delete
```

`Base`, `QWERTY`, and `Canary` are `&to`. They replace the persistent
default layer and leave Colemak Base active underneath, so transparent
thumbs and pinkies keep the Base holds. The same three keys are on
System, which is how you reach them: hold Lower and Raise, then tap the
right top row. Adjust has no thumb. `Lower`, `Nav`, and `Raise` are
toggles on this layer, which is the lock that works: hold Adjust, tap
the layer, release Adjust, and that layer stays up. `&to Base` (or
QWERTY / Canary) turns the toggled layers off. The Leeloo's 120 second
layer-lock idle timeout is not ported.

`Boot` is the bootloader. Reset-by-combo is not ported, on purpose.
Profile select, clear, next, previous, boot, and reset are also on
System. Adjust keeps its copies so one thumb is still enough.

## System

Hold Raise first, the outer right thumb (Delete), then the left middle
thumb (one-shot Shift / Lower). Holding Lower first no longer works: Lower
puts `.` on the outer right thumb, and on Raise the right middle thumb is
Backspace, not Lower.
Nav is
the left home pinky.

ZMK turns System on only while both of those layers are held
(`conditional_layers` on Lower + Raise). System is not also bound to its own
hold or toggle. Let go of either thumb and System drops. While it is up it
covers Lower and Raise. Tap Colemak, QWERTY, or Canary on the right top
row before you let go.

```
 Mac  Nxt  Out  BT0  BT1       Base QWERTY Canary AC Clear
 Win  Rst  BT2  BT3  BT4       Save Find                 Prv
 Boot Sleep

          (held Lower)            (held Raise)
```

The left outer pinky is the bootloader, so the chord does not fall
through to Esc/Shift. The right outer pinky is blank, so it does not
fire Backspace, Lower's `|`, or Raise's browser forward.

| Key | What it sends |
| --- | --- |
| Mac | Mac shortcut mode. Position 0, the left top key. Cmd stays Cmd |
| Win | Windows shortcut mode, and the boot default. Position 10, the home key under Mac. Ctrl and Cmd swap, including the home-row mods |
| Nxt | `&bt BT_NXT`, position 1. Next Bluetooth profile. The left LED blinks the new profile |
| Prv | `&bt BT_PRV`, position 19, the right home pinky (v15, was 21). Previous Bluetooth profile. Same blink |
| Out | Toggle USB and Bluetooth output |
| BT0–BT4 | Select Bluetooth profile 0 through 4. Selecting a different profile blinks it the same way |
| Base | `&to BASE`, position 5. Colemak-DH |
| QWERTY | `&to QWERTY`, position 6 |
| Canary | `&to CANARY`, position 7 |
| AC | Toggle autocorrect, position 8, the key to the right of Canary. On until this key stores the other choice |
| Clear | `&bt BT_CLR`, position 9, the right top pinky |
| Boot | Bootloader, position 20, the left outer pinky |
| Rst | `&sys_reset`, position 11 |
| Save | Cmd+S, or Ctrl+S in Windows mode. Position 15, under Base |
| Find | Cmd+F, or Ctrl+F in Windows mode. Position 16, under QWERTY |
| Sleep | System sleep. Position 21, the Z key (v15, was 19) |

Save and Find were not Leeloo combos. They live here so both modes have
them. ZMK Studio is not enabled in this build, so there is no
`&studio_unlock` key.

Release Ctrl and Cmd before pressing Mac or Win. A modifier that is already
down is released with the other mode's code and can stick on the host.

## Status LED

The left XIAO's RGB LED reports state. The right half stays off. Mac is
the left top key on System. Win is the home-row key directly under it.
System is Raise plus Lower: hold the outer right thumb (Delete) first,
then the left middle thumb (one-shot Shift), then tap Mac or Win before
letting go.

Caps Word, latched Nav, a one-shot OS flash, and a Bluetooth profile
count need the LED to themselves, so this firmware drives the XIAO RGB
directly (red P0.26, green P0.30, blue P0.06). Battery and connection
blinks stay off. rgbled-widget is not linked.

| State | LED |
| --- | --- |
| Caps Lock | Solid white, until the host clears it |
| Caps Word | Fast yellow blink while it is on |
| Nav lock | Slow blue blink while Nav is latched with `&nav_lock` |
| OS mode | A short magenta flash when Mac or Win is pressed, then the LED returns to the persistent indicator |
| Bluetooth profile | After Next, Previous, or a profile select that changes the slot, cyan blinks once for profile 0, twice for profile 1, up to five times for profile 4. Then the LED returns to the indicator below. Connecting, disconnecting, or clearing a profile does not blink |
| Idle | Off |

An OS-mode flash wins over a profile count that is waiting, and both win
over Caps Lock. Caps Lock wins over Caps Word, which wins over Nav lock.
Holding the left pinky for momentary Nav does not blink. The tick is
150 ms. A profile blink is one tick on and one tick off, repeated for
the profile number. Fast toggles every tick. Slow is about 600 ms on
and 600 ms off. The profile index ZMK reports is 0-based, so the count
is that index plus one. Profile 0 blinks once instead of not at all.

## Mac and Windows

The keymap is written with Mac keycodes. The inner home-row column is GUI
(Cmd), the index fingers are Ctrl, and the shortcut combos are Cmd chords.
Windows mode is the boot default: `CONFIG_TOTEM_OS_MODE_DEFAULT_WINDOWS`
is set in `config/totem.conf`. A fresh board, and a board whose settings
have been cleared, starts in Windows mode. Windows mode does not replace
those nodes and does not add a second set of hold-taps, so the timing on
`hrm_l` and `hrm_r` applies in both modes. The inner column uses `hrm_in_l`
and `hrm_in_r` with the same swap.

A listener on the central half rewrites the report after sticky key, caps
word, and key repeat have seen the original code, and before USB/BLE HID
sends it. Left Ctrl and Left GUI trade places, and the same for the right
side. Shift and Alt stay put. A chord that already holds both Ctrl and
Cmd still sends both. Hyper is four key events, and the listener trades
the Ctrl and GUI keycodes, so the set stays Ctrl+Alt+Shift+GUI. Mic mute
is one event with both modifier bits, and the bit swap keeps both.

The listener is not a layer, so switching alpha layout with `&to` does not
clear it. The choice is stored in ZMK settings (`totem/os/win`) and comes
back after a reboot. A value already stored there overrides the compile
default. A board that saved Mac on an earlier flash still boots in Mac
mode until that saved value changes.

Press the System-layer Win key once to store Windows mode. That leaves
Bluetooth bonds in place. Flashing ZMK's `settings_reset` firmware for the
XIAO wipes the settings partition, bonds included, and the next boot of
this firmware then uses the Windows default. This repository does not
build a settings_reset image. `&bt BT_CLR` clears the current Bluetooth
profile and does not erase the saved mode.

A straight swap is wrong for a few Leeloo shortcuts, so those are their own
behaviors in `config/os.dtsi` and do not get swapped a second time:

| Key | Mac | Windows |
| --- | --- | --- |
| Redo (F P) | Cmd+Shift+Z | Ctrl+Y |
| Clipboard history (X D) | Alt+Shift+Cmd+Space | Win+V |
| Nav `Fwd` | Cmd+Right | Alt+Right |
| Nav `Apps` | Control+Down (App Exposé) | Win+Tab (Task View) |
| Nav `Switch` | Cmd+Tab, Cmd held until release | Alt+Tab, Alt held until release |
| Nav previous tab | Ctrl+Shift+Tab | Ctrl+Shift+Tab |
| Nav next tab | Ctrl+Tab | Ctrl+Tab |
| Raise `Back` | Cmd+[ | Alt+Left |
| Raise `Fwd` | Cmd+] | Alt+Right |
| Inner right thumb (`/`) hold | Cmd+Alt | Win+Alt |
| Inner left thumb (Tab) hold | Alt | Alt |
| Raise `SelWd` | Option+Shift+Right | Ctrl+Shift+Right |
| Raise `Line` | Cmd+Left, then Cmd+Shift+Right | Home, then Shift+End |
| Raise outer left thumb | Cmd+Enter | Ctrl+Enter |

Raise's outer left thumb is `&os_enter`. It sends the finished chord
with passthrough, so Windows mode does not swap Ctrl+Enter back into
Cmd+Enter.

Everything else that is Cmd in the keymap becomes Ctrl, and a bare Ctrl
becomes Win. That includes undo, cut, copy, paste, paste-without-formatting,
select-all, save, find, zoom, add-cursor, the HTML tag's
Cmd+D, the home-row mods, and the base layer's outer left thumb Command hold.
Terminal chords on Lower follow the same rule:
Ctrl+Grave becomes Win+Grave, and Shift+Cmd+[ / ] become Shift+Ctrl+[ / ].

The Leeloo did this differently. `guess_os.h` picks Mac or not when the
firmware is compiled (`MAC_HOTKEYS` when the host OS is macOS or iOS). That
is not a key. The compiled Mac set sends GUI for undo, cut, copy, paste,
select-all, and paste-plain, redo is GUI+Shift+Z, clipboard history is
Alt+Shift+GUI+Space, browser back/forward and zoom use GUI, and search is
GUI+F. The Windows compile uses Ctrl for those, redo is Ctrl+Y, clipboard
history is Win+V, and browser back/forward are Alt+Left / Alt+Right. Some
mod-taps are also compiled the other way around (Enter's hold is Ctrl
instead of GUI, Z's hold is GUI instead of Alt). On top of that, Raise has
QMK's `CG_NORM` and `CG_SWAP` magic keycodes, which swap Ctrl and GUI in
the report at runtime and are stored in EEPROM. Those magic keys do not
switch the compiled shortcut set, so a Mac build with `CG_SWAP` turns
Cmd+Shift+Z into Ctrl+Shift+Z rather than Ctrl+Y. There is no runtime key
that flips the whole `MAC_HOTKEYS` block. The Leeloo also has no home-row
Ctrl/Cmd: those modifiers are thumbs and outer keys (GUI on the Enter
thumb, Ctrl on another thumb, right Ctrl on quote, Alt on Z).

This port's home-row mods are new. Before this toggle, every shortcut on
the Totem was the Mac chord, and Windows meant editing `LG` to `LC` by
hand. `CG_SWAP` / `CG_NORM` were not ported; Mac and Win on System replace
them and also cover the shortcuts the magic swap gets wrong.

## Home-row mods

Positional hold-taps, the timeless setup from the ZMK hold-tap docs.

Windows mode is how a fresh board boots. Mac mode is drawn below. Windows
mode swaps Ctrl and GUI, so the index becomes Win and the inner column
becomes Ctrl. Alt and Shift stay put.
That keeps the shortcut modifier on the inner column in both modes: Cmd
on Mac, Ctrl on Windows. The index keeps the other modifier: Ctrl on Mac,
Win on Windows. Leaving the fingers unswapped would put Win on the inner
column and Ctrl on the index, which fights this layout.

| | Left | Right |
| --- | --- | --- |
| Pinky | letter, or Nav on the left | letter |
| Ring | Alt | Alt |
| Middle | Shift | Shift |
| Index | Ctrl | Ctrl |
| Inner | GUI / Cmd | GUI / Cmd |

Colemak letters are `A R S T G` / `M N E I O`. QWERTY uses the same
fingers: `A S D F G` / `H J K L ;`, with `F`, `J`, and `L` also adaptive.
Canary uses `C R S T G` / `M N E I A`. The left pinky hold is Nav on all
three. The right pinky is a plain letter.

The Leeloo did not use this home row. Its left home pinky was hold-Adjust
/ tap the letter, with the global 200 ms tapping term and no prior-idle.
Colemak `O` was a plain letter. QWERTY's semicolon was hold-Adjust; this
port leaves it a letter so the right pinky matches Colemak and Canary,
and Adjust stays on the thumb.

The left pinky uses the same balanced / 280 ms / 150 ms prior-idle tuning
as the other home-row mods, and it only becomes Nav with a key on the
right hand. The layer turns on as that key goes down, so an arrow can
repeat. The inner Cmd keys are stricter (320 ms tapping term, 200 ms
prior-idle, 200 ms quick-tap) because `G` and `M` are rolled, including
cross-hand rolls. If Cmd still fires while typing, raise
`require-prior-idle-ms` on `hrm_in_l` and `hrm_in_r`. If Cmd is hard to
reach, lower it toward 150.

| Property | Value | Effect |
| --- | --- | --- |
| flavor | balanced | A hold is a key pressed and released while the mod is still down |
| tapping-term-ms | 280 | How long a same-hand hold can still become a modifier |
| quick-tap-ms | 175 | A second tap inside this window is a tap, so double letters work |
| require-prior-idle-ms | 150 | Typing faster than this keeps the key a tap |
| hold-trigger-key-positions | the other hand, including its pinky, and all six thumbs (v15) | A same-hand roll is a tap. Mod + any thumb works, e.g. Alt+Enter |
| hold-trigger-on-release | set | Same-hand mods can still be held together |

There is no global quick-tap. The table is the ring, middle, and index
(`hrm_l`, `hrm_r`). The inner Cmd keys are `hrm_in_l` and `hrm_in_r`.
Thumb layer-taps are separate: balanced, 200 ms tapping term, 120 ms
quick-tap, and no prior-idle requirement, so Lower and Raise do not need a
pause. The left pinky's Nav hold is `a_nav`, not that thumb tuning.

If mods fire while typing, raise `require-prior-idle-ms` (try 200) or
`tapping-term-ms`. If mods feel late, lower `require-prior-idle-ms` toward
100 or `tapping-term-ms` toward 240.

## Esc / Shift, Z / Hyper, Q / Cmd+Ctrl+Alt

The left outer pinky is `&esc_sft LSHFT ESC`: tap Esc, hold Shift (v11,
was Hyper). It is `hold-preferred` with a 200 ms term and no prior-idle,
so Shift is on as soon as another key goes down while it is held (also
mid-word), or after 200 ms alone for Shift+click. A tap with no overlap is
Esc. Rolling Esc into a letter before Esc is released gives the Shifted
letter.

`z` is `&hrm_in_l LS(LC(LA(LGUI))) Z` (hold Hyper) and `q` is
`&hrm_in_l LC(LA(LGUI)) Q` (hold Cmd+Ctrl+Alt), on Colemak and QWERTY.
Canary has the same Q, and W on the Z key (`&mt_w`) has the same timing.

| Property | Value | Effect |
| --- | --- | --- |
| flavor | balanced | Decided by the other hand, not by overlap alone |
| tapping-term-ms | 320 | Held alone this long, it is the hold |
| require-prior-idle-ms | 200 | Z or Q struck within 200 ms of another key stays a letter |
| hold-trigger-on-release | yes | The other-hand key must be released while Z/Q is still down |
| hold-trigger-key-positions | right hand and all thumbs (v15) | Same-hand rolls such as zx stay letters |

The `eh` node (Esc/Hyper) is gone.

v17: the right outer pinky is plain `&kp BSPC` and `'` is plain under `o`.
What follows is the v10-v16 key, still defined but not on a key.

`&apos_bspc 0 SQT` is a `tap-preferred` hold-tap
with a 200 ms tapping term. Tap is `&kp SQT`, hold is `&bspc_hold` (the
`0` is unused). v10 replaced the apostrophe-prefix hold (`&apos_pre`,
removed).

- Tap it: `'`. Shift+tap is `"`. Caps Word continues through it, so
  `DON'T` works.
- Hold it 200 ms: one Backspace. From 750 ms after the press it repeats
  every 30 ms (the firmware taps it, so the host's own repeat does not
  add to it). Release, or press any other key, and it stops.

Only the term makes it a hold, so a rolled `'s` stays an apostrophe.
`&bspc_hold` is in `config/src/behaviors/behavior_bspc_hold.c`. `&quop`
and `&exp_bspc` are still defined but not on a key.

QWERTY and Canary inherit it.

Lower replaces the left pinky with `|` and the right pinky with `-`. Raise replaces
them with blank and browser forward. Nav keeps Esc/Shift on the left pinky
and puts Backspace on the right pinky (v15). System puts the bootloader on the left pinky
and leaves the right pinky blank. QWERTY,
Canary, and Adjust leave them transparent, so the left stays Esc/Shift
and the right stays Backspace (v17).

## Combos

30 ms and 150 ms prior idle (v18; the outer pinkies 35 ms, L+U+Y 70 ms), alpha layers only (Base,
QWERTY, Canary), except sticky Nav and I+O Backspace (every layer, v15).
Positions follow Colemak-DH, including while QWERTY or Canary is active.
The Mac column is the keymap before the swap. Windows mode is the boot
default; see Mac and Windows.

| Chord | Mac | Windows |
| --- | --- | --- |
| W F | Undo, Cmd+Z | Ctrl+Z |
| F P | Redo, Cmd+Shift+Z | Ctrl+Y |
| Z X | Cut, Cmd+X | Ctrl+X |
| X C | Copy, Cmd+C | Ctrl+C |
| C D | Paste, Cmd+V | Ctrl+V |
| X D | Clipboard history, Alt+Shift+Cmd+Space | Win+V |
| Z D | Paste without formatting, Cmd+Shift+V | Ctrl+Shift+V |
| Z V | Select all, Cmd+A | Ctrl+A |
| . ' (positions 29 30, v17) | ? | same |
| , . | _ | same |
| U Y | - (a roll is the adaptive `UE` instead) | same |
| E I | = | same |
| T G | @ | same |
| H , | `"` | same |
| I O | Backspace (v10, was Y+`;`; every layer since v15). Hold both keys and the host repeats it. Needs 150 ms without typing first, so the fast "io" in action and radio stays letters. The combo's own Backspace does not count as typing, so tapping I+O again and again keeps deleting | same |
| S E | Caps word (the two middle fingers, which are Shift) | same |
| Esc/Shift + Backspace (20 31, v17) | Caps word (the two outer pinkies) | same |
| L U Y | Toggle Nav (70 ms, every layer) | same |
| D . | `<div></div>` | same |
| R . | `<body></body>` | same |
| H . | `console.log('')` | same |

Not ported as combos: reset (bootloader key on Adjust and System), the
four-key sleep chord (Sleep is a key on Adjust and System), F11/F12 (those
keys are on Nav),
exclamation from slash+backslash, and the O+quote double-quote chord.
The key under `o` taps `'` (v17). `H+,` types `"`.

## What changed from the Leeloo

The Leeloo is a 4x6 plus four thumbs and two encoders. The Totem is a 3x5
plus one outer pinky and three thumbs per side. The number row, the outer
column, and both encoders had to move.

- F-keys moved to Nav: F9–F12, F5–F8, then F1–F4 one key to the right.
  Apps, Space, and the app switcher are the Nav left thumbs. Zoom is off
  this layer. Brightness stays on Adjust.
- Lower, on either middle thumb, is the Leeloo Lower layer: symbols on the
  left, numpad and operators on the right. The Leeloo mouse stays off this
  layer. Raise, on the outer right thumb, puts that mouse block on the
  left hand and media on the right.
- Left thumbs are Enter/Command, next-sentence/Lower, and Tab/Command+Alt.
  Right thumbs are backtick, Space/Lower, and Delete/Raise. The Leeloo's
  repeat thumb is on Adjust, and play/pause is on Raise.
- The left outer pinky is Esc/Shift, `q` holds Cmd+Ctrl+Alt, position 21
  holds Hyper (Colemak and QWERTY Z, Canary W), and the right outer pinky is
  `'` on tap and Backspace on hold.
  Backslash is Lower's inner left thumb. `H+,` types `"`.
- Home-row mods replace the Leeloo's corner modifiers. Ring is Alt, middle
  is Shift, index is Ctrl, and the inner column is Cmd. The left home
  pinky holds Nav. The right home pinky is a plain letter.
- Encoders became keys: volume, brightness, zoom, undo/redo (combos), mic
  mute, play/pause, next track.
- Three alpha layouts stay. Switching them is `&to` on System: hold
  Lower and Raise, then tap Colemak, QWERTY, or Canary on the right top
  row (positions 5, 6, and 7). Adjust keeps the same three keys. `&to`
  leaves Colemak Base underneath, so transparent thumbs and pinkies stay
  the Base holds. Only the letters differ. Canary's Shift hold stays on
  position 21 (W). QWERTY's Shift hold stays on position 21 (Z).
- Bluetooth profile select, clear, next, previous, output toggle, bootloader,
  and sleep are on Adjust. System has select 0–4, clear, next, previous,
  output toggle, bootloader, reset, and sleep, and adds Save and Find.
  Mac is the left top key, Win is the home key under it, and the bootloader
  is the left outer pinky. Next and previous blink the new profile on the
  left LED. Adjust's copies stay, so one thumb still reaches Bluetooth.
- Shortcuts are written as Mac chords. The firmware boots in Windows mode
  (`CONFIG_TOTEM_OS_MODE_DEFAULT_WINDOWS` in `config/totem.conf`). A
  previously saved mode overrides that default. Press System's Win key
  once, or flash `settings_reset` and then this firmware, to get Windows
  again. System's Mac and Win keys swap Ctrl and Cmd at runtime, including
  home-row mods and the shortcut combos, and they keep the Leeloo
  exceptions (redo is Ctrl+Y on Windows, clipboard history is Win+V,
  browser back/forward are Alt+arrows). The Leeloo's compile-time
  `MAC_HOTKEYS` block and its `CG_SWAP` / `CG_NORM` magic keys are that
  story on the QMK side; see Mac and Windows above. The choice is saved
  across reboots.
- The TVPaint layers from the previous Totem keymap are not in the Leeloo
  map and are not in this one.
- Autocorrect is on. The Leeloo dictionary is checked in and matched on
  the central half. System's `AC` key, to the right of Canary, toggles it
  and the choice is saved.

## Autocorrect

On by default. The dictionary is the Leeloo list in
`config/autocorrect/autocorrection_dict.txt` (426 entries, a 6318-byte
trie checked in at `config/include/autocorrection_data.h`). Regenerate
that header with `config/autocorrect/make_autocorrection_data.py` after
editing the list.

A listener on the central half matches the keycodes hold-taps actually
produce, so a home-row tap is the letter and a hold is the modifier.
Adaptive-key replacements are matched as the letters they send. Matching
is case-insensitive. Ctrl, Alt, or Cmd, including a home-row hold, clears
the buffer so a shortcut is not corrected. Shift does not. Backspace
walks the buffer back one letter. The listener runs after caps word,
sticky key, and key repeat, and before the Windows Ctrl/Cmd swap.

System's `AC` key, the key to the right of Canary, toggles it. The choice
is stored in ZMK settings (`totem/ac/en`) and comes back after a reboot.
A board with no saved value leaves autocorrect on. Clearing settings
returns to on.

## Adaptive keys

Full write-up: [docs/adaptive-keys-analysis.md](docs/adaptive-keys-analysis.md).

The second key of a bigram is replaced when it follows its trigger within
350 ms. The first key is sent immediately. `sv` sends `sc`. `pf` sends `pt`.
The implemented set is the last enabled QMK rules (2025-07-24): `LJ LK`,
`JL JU`, `SV SC`, `CX CS`, `PF PT`, `FW FS`, `WP WR`, `BW BD`,
`UY UE`, and `DX DG`. (`E/ E,` was removed in v13.) The Leeloo operator-then-`0` rules are not in this
firmware: Lower's `0` is a plain digit. `FW`, not the older `FP` from the
Leeloo readme.

Ctrl, Alt, and Cmd suppress a substitution. Shift does not.

## Try these first

1. Forget the keyboard and pair it again. Mouse keys changed the HID report.
2. `sv` → `sc`, and `e/` → `e,`. Both start on a home-row mod.
3. `pf` → `pt`, `fw` → `fs`, `lj` → `lk`, `jl` → `ju`.
4. A fast Esc on the left outer pinky. On the right, a fast tap after a
   letter types `'`, and a fast tap after Space types `""` with the cursor
   between the quotes. Hold that pinky and Backspace speeds up until you
   let go. Hold the left pinky and a letter is Shifted. After a short
   pause, hold `z` and a right-hand key for Hyper (Ctrl+Alt+Shift+Cmd), or
   `q` for Cmd+Ctrl+Alt, in Mac mode and in Windows mode.
5. Enter on the outer left thumb, Command while it is held. On Raise that
   same thumb is Cmd+Enter, or Ctrl+Enter in Windows mode. One-shot Shift/Lower
   on the middle left thumb, Space/Lower on the middle right.
   Tab on the inner left thumb, Alt while it is held (v13). `/` on the
   inner right thumb, Command+Alt while it is held (Win+Alt in Windows
   mode), then Delete/Raise on the outer right thumb. Backspace is the
   key under `o`.
   Hold `a` and a right-hand arrow for Nav from the pinky.
6. A same-hand roll (`as` on QWERTY, `ar` on Colemak) stays letters. Hold
   `g` or `m` after a short pause, then a key on the other hand: that is
   Cmd in Mac mode and Ctrl in Windows mode. Hold `a` and tap a right-hand
   key for Nav.
7. Caps word from the two middle fingers (they are Shift), then a shifted bigram.
8. `U` and `Y` together produce `-`. A roll produces `UE`. `Y` and `;`
   together are Backspace, and holding both keeps deleting.
9. Hold Adjust, tap Lower, release Adjust. Lower should stay. `&to Base` clears it.
10. Hold either Lower thumb and the outer right Delete/Raise thumb together.
    System should come up. A fresh
    board is already in Windows mode: W+F is Ctrl+Z and F+P is Ctrl+Y.
    `Mac` puts those on Cmd+Z and Cmd+Shift+Z. `Win` puts them back, and
    one press is also how a previously saved Mac choice is replaced.
    Power-cycle and the last choice should still be selected.
    The right top row is Colemak, QWERTY, and Canary. Tap one to switch
    layouts. Clear is the pinky of that row. Mac is the left top key and
    Win is the home key under it. Next profile is the key beside Mac.
    Previous profile is under Reset. The left LED blinks the new slot:
    once for profile 0, twice for profile 1, up to five times for profile 4.
11. Type `becuase`. The last letter should correct it to `because`.
    System's AC key, to the right of Canary, turns autocorrect off, and
    that choice survives a reboot.
