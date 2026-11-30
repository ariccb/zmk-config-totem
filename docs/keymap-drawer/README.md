# Layout diagram

`docs/images/TOTEM_layout.svg` is drawn from `config/totem.keymap` with
[keymap-drawer](https://github.com/caksoylar/keymap-drawer) 0.23.0:

```
keymap -c docs/keymap-drawer/config.yaml parse -z config/totem.keymap > docs/keymap-drawer/totem.yaml
sed -i "s/{t: LSHFT, h: Lower}/{t: '⇧ 1-shot', h: Lower}/" docs/keymap-drawer/totem.yaml
keymap -c docs/keymap-drawer/config.yaml draw docs/keymap-drawer/totem.yaml \
  -s Colemak Lower Nav Raise Adjust System > docs/images/TOTEM_layout.svg
```

QWERTY and Canary are left out (same layout, other letters). A shaded key
is the key held to reach that layer.
