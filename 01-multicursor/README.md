# Multicursor in Neovim 0.13

A short slide deck with hands-on demos of Neovim's built-in multicursor. No plugin needed.

<img src="demo.gif" alt="Multicursor demo" width="80%">

Cursors replay *actions*, not keys, so each one finds its own target.

| Keys | What it does | Use it when |
|------|--------------|-------------|
| `Q` | Drop a cursor here | The spots are scattered |
| `{Visual}Q` | Cursor on every selected line | Same edit on a list of lines |
| `zq{motion}` | Cursor on every match of a motion | Same edit on every target |
| `q=` | Motions move all cursors, or just one | Cursors don't move with you |
| `Ctrl-L` | Clear the cursors | You're done, or lost |

Full reference: `:h multicursor`

## Run the deck

You need Neovim 0.13 or later, [presenterm](https://github.com/mfontanini/presenterm), and `figlet`.

```sh
presenterm -xX slides.md
```

Press `Ctrl-e` on a slide to open its demo.
