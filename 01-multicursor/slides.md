# Multicursor in Neovim 0.13

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Multicursor" | figlet -f small -w 90
```

<!-- end_slide -->

## What is Multicursor?

> <span style="color: #00d7ff">WHAT:</span> Extra cursors that repeat your edits as you type
> <span style="color: #00d7ff">WHY:</span> Built into Neovim 0.13 - no plugin needed

- <span style="color: #00d7ff">SEMANTIC:</span> Replays *actions*, not keys - `viw` picks each cursor's own word
- <span style="color: #00d7ff">EVERYTHING:</span> Normal commands, insert mode, mappings, even macros
- <span style="color: #00d7ff">ATOMIC:</span> One `u` undoes the edit at all cursors
- <span style="color: #00d7ff">LOCAL:</span> Each cursor has its own registers - yanks are joined on exit

Help: `:h multicursor`

<!-- end_slide -->

## #1 Placing Cursors: `Q`

> <span style="color: #00d7ff">WHAT:</span> Drop cursors by hand or on every selected line
> <span style="color: #00d7ff">WHY:</span> The quickest way to start a session

| Command | Effect |
|---------|--------|
| `Q` | Toggle a cursor at current position |
| `{Visual}Q` | Cursor on each selected line (same column) |
| `1Q` / `2Q` | Force add / force remove |

Heads up: `Q` used to replay the last macro - not anymore!

```bash +exec +acquire_terminal
nvim demo-place.md
```

<!-- end_slide -->

## #2 Cursors from a Motion: `zq{motion}`

> <span style="color: #00d7ff">WHAT:</span> Place a cursor at every target of a motion
> <span style="color: #00d7ff">WHY:</span> Think `:g` - but as an operator

| Command | Cursors at |
|---------|------------|
| `zq*` | Every match of word under cursor |
| `zqw` | Every word (to end of buffer) |
| `vipzqw` | Every word in paragraph |
| `Ctrl-v ... zqw` | Every word inside the block |
| `zq*ciw` | ...then change every match |

`gv` selects the match at each cursor - until you move with `]C`.

```bash +exec +acquire_terminal
nvim demo-zq.md
```

<!-- end_slide -->

## #3 Follow Mode: `q=`

> <span style="color: #00d7ff">WHAT:</span> Choose whether motions move every cursor or just the primary
> <span style="color: #00d7ff">WHY:</span> Edits always run everywhere - motions only when you ask

- `q=` toggles follow mode, status line shows `=3×`
- `{Visual}Q` turns follow **on**, plain `Q` turns it **off**

| Follow | Motions (`w`, `f=`, `*`) | Edits (`D`, `A`, `cw`) |
|--------|--------------------------|------------------------|
| off | move primary only - others stay put | run at every cursor |
| on | move every cursor | run at every cursor |

```bash +exec +acquire_terminal
nvim demo-follow.md
```

<!-- end_slide -->

## #4 Managing Cursors

> <span style="color: #00d7ff">WHAT:</span> Clear, restore, jump, count
> <span style="color: #00d7ff">WHY:</span> Fix mistakes without starting over

| Command | Effect |
|---------|--------|
| `Ctrl-L` | Clear all cursors (and search highlight) |
| `gQ` | Restore last cursors |
| `]C` / `[C` | Jump to next / previous cursor |
| `]CQ` | Remove cursors one at a time |
| `g Ctrl-a` | Insert 1, 2, 3, ... at the cursors |

```bash +exec +acquire_terminal
nvim demo-manage.md
```

<!-- end_slide -->

## Every Cursor Finds Its Own Target

> <span style="color: #00d7ff">TASK:</span> Change values that have different lengths

Cursors replay *actions*, so text objects and motions adapt per line

| Keys | Effect |
|------|--------|
| `vip Q ci"` | Each cursor changes its own `"..."` |
| `vip Q f(ci(` | Each cursor changes its own `(...)` |
| `vip Q f=lD` | Each cursor deletes from its own `=` |

```bash +exec +acquire_terminal
nvim demo-semantic.md
```

<!-- end_slide -->

## Per-Cursor Registers

> <span style="color: #00d7ff">TASK:</span> Gather or reuse text from many places

- Every cursor yanks into its own registers - joined when you exit
- Paste *before* you exit, and each cursor puts back its own yank

| Keys | Effect |
|------|--------|
| `vip Q yi"` `Ctrl-L` `p` | Paste every yanked value as a list |
| `vip Q yiw A  #` `Esc` `p` | Each line pastes its own yank |

```bash +exec +acquire_terminal
nvim demo-registers.md
```

<!-- end_slide -->

## Cursors + Macros

> <span style="color: #00d7ff">TASK:</span> A multi-step edit on several lines

| Step | Keys |
|------|------|
| Record once | `qq` `0` ...your edits... `q` |
| Run at every cursor | `{Visual}Q` `@q` |
| Undo everywhere | `u` |

- Macros are keys, cursors are actions - start macros with `0` or `^`

```bash +exec +acquire_terminal
nvim demo-macro.md
```

<!-- end_slide -->

## vs. `*` + `cgn` + `.`

> <span style="color: #00d7ff">TASK:</span> Rename a variable in a few places

| Way | Keys |
|-----|------|
| Classic | `*` `cgn` new `Esc`, then `.` / `n` to skip |
| Multicursor | `zq*ciw` new `Esc` |

- Skip a match: `]C` to it, `Q` to drop it, `]C` back to a cursor

<span style="color: #00d7ff">VERDICT:</span> `cgn` to pick one by one, `zq*` to do them all at once

```bash +exec +acquire_terminal
nvim demo-vs-cgn.md
```

<!-- end_slide -->

## vs. Visual Block

> <span style="color: #00d7ff">TASK:</span> Same edit on a column of lines

| Task | Classic | Multicursor |
|------|---------|-------------|
| Append `;` | `Ctrl-v` select, `$A;` | `{Visual}Q` `A;` |
| Number lines | `Ctrl-v` select, `g Ctrl-a` (on existing numbers) | `{Visual}Q` `0` `g Ctrl-a` |

- Block edits a rectangle: the same columns on every line
- Cursors take any command, even when targets don't line up

<span style="color: #00d7ff">VERDICT:</span> Block for simple columns, cursors once you need motions

```bash +exec +acquire_terminal
nvim demo-vs-block.md
```

<!-- end_slide -->

## Remember These

> <span style="color: #00d7ff">IDEA:</span> Cursors replay *actions*, not keys - each one finds its own target

| Keys | What it does | Use it when |
|------|--------------|-------------|
| `Q` | Drop a cursor here | The spots are scattered |
| `{Visual}Q` | Cursor on every selected line | Same edit on a list of lines |
| `zq{motion}` | Cursor on every match of a motion | Same edit on every target, e.g. `zq*` for a word |
| `q=` | Motions move all cursors, or just one | Cursors don't move with you |
| `Ctrl-L` | Clear the cursors | You're done, or lost |

Forgot the rest? `:h multicursor`

<!-- end_slide -->

## That's All Folks

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Thanks!" | figlet -f small -w 90
```
