# Register Wizardry

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Register Wizardry" | figlet -f small -w 90
```

<!-- end_slide -->

# #1 Named Registers

> <span style="color: #00d7ff">WHAT:</span> Store yanks/deletes in `"a`–`"z`, append with uppercase `"A`–`"Z`
> <span style="color: #00d7ff">WHY:</span> Keep multiple clipboard slots — collect text from different places

| Command | What it does |
|---------|--------------|
| `"ayy` | Yank current line into register `a` |
| `"ap` | Paste from register `a` |
| `"Ayy` | APPEND current line to register `a` |
| `"bdiw` | Delete word into register `b` |
| `"a3yy` | Yank 3 lines into register `a` |

```bash +exec +acquire_terminal
nvim demo-named.md
```

<!-- end_slide -->

# #2 The Blackhole Register

> <span style="color: #00d7ff">WHAT:</span> Delete text without overwriting your unnamed register
> <span style="color: #00d7ff">WHY:</span> Preserve your yank so the next `p` pastes what you expect

| Command | What it does |
|---------|--------------|
| `"_dd` | Delete line without polluting registers |
| `"_dw` | Delete word silently |
| `"_d$` | Delete to end of line, keep registers clean |
| `"_x` | Delete character without clobbering unnamed |
| `"_c$` | Change to EOL without overwriting yank |

```bash +exec +acquire_terminal
nvim demo-blackhole.md
```

<!-- end_slide -->

# #3 Numbered Registers

> <span style="color: #00d7ff">WHAT:</span> Vim auto-fills `"1`–`"9` with your delete history (newest first)
> <span style="color: #00d7ff">WHY:</span> Recover something you deleted 5 operations ago

| Command | What it does |
|---------|--------------|
| `"1p` | Paste most recent delete |
| `"3p` | Paste 3rd most recent delete |
| `"1p....` | Paste `"1`, then dot cycles to `"2`, `"3`... |
| `"0p` | Paste last YANK (not delete) |
| `:reg 0123` | Inspect yank + recent deletes |

```bash +exec +acquire_terminal
nvim demo-named.md
```

<!-- end_slide -->

# #4 Special Registers

> <span style="color: #00d7ff">WHAT:</span> Read-only registers that expose Vim internals
> <span style="color: #00d7ff">WHY:</span> Insert filenames, repeat commands, or grab search patterns without retyping

| Command | What it does |
|---------|--------------|
| `"%p` | Paste current filename |
| `":p` | Paste last Ex command |
| `"/p` | Paste last search pattern |
| `".p` | Paste last inserted text |
| `"#p` | Paste alternate (previous) filename |

```bash +exec +acquire_terminal
nvim demo-special.md
```

<!-- end_slide -->

# #5 Expression Register `"=`

> <span style="color: #00d7ff">WHAT:</span> Evaluate Vimscript expressions and insert the result
> <span style="color: #00d7ff">WHY:</span> Use Vim as a calculator, insert dynamic values, call shell commands

| Command | What it does |
|---------|--------------|
| `<C-R>=5*5<CR>` | Insert `25` in insert mode |
| `<C-R>=system('date')<CR>` | Insert current date |
| `<C-R>=expand('%:t')<CR>` | Insert current filename |
| `<C-R>=line('.')<CR>` | Insert current line number |
| `"=strftime("%Y-%m-%d")<CR>p` | Paste today's date in normal mode |

```bash +exec +acquire_terminal
nvim demo-special.md
```

<!-- end_slide -->

# #6 Clipboard Integration

> <span style="color: #00d7ff">WHAT:</span> Use `"*` (selection) and `"+` (clipboard) to talk to the OS
> <span style="color: #00d7ff">WHY:</span> Copy from Vim to browser, paste from Slack into Vim — seamlessly

| Command | What it does |
|---------|--------------|
| `"+yy` | Yank line to system clipboard |
| `"*p` | Paste from system selection |
| `:%y+` | Yank entire file to clipboard |
| `:let @+=@a` | Copy register `a` to clipboard |
| `"+gP` | Paste clipboard, cursor after text |

```bash +exec +acquire_terminal
nvim demo-clipboard.md
```

<!-- end_slide -->

# #7 Execute Register as Command

> <span style="color: #00d7ff">WHAT:</span> Run the contents of a register as a Vim command with `@`
> <span style="color: #00d7ff">WHY:</span> Turn any line of text into an executable command — macros on the fly

| Command | What it does |
|---------|--------------|
| `"ayy@a` | Yank line into `a`, execute it |
| `yy@"` | Execute current line via unnamed register |
| `@:` | Re-run last Ex command |
| `@@` | Repeat last `@` execution |
| `5@@` | Repeat last `@` execution 5 times |

```bash +exec +acquire_terminal
nvim demo-execute.md
```

<!-- end_slide -->

# #8 Preload Registers

> <span style="color: #00d7ff">WHAT:</span> Manually set register contents with `:let @x=`
> <span style="color: #00d7ff">WHY:</span> Store command templates, boilerplate, or reusable macros

| Command | What it does |
|---------|--------------|
| `:let @m=":'a,'bs/"` | Store a range-substitution template |
| `:let @s=":%!sort -u\n"` | Store sort command (ready to execute) |
| `:let @d=strftime("%Y-%m-%d")` | Store today's date |
| `:let @h="<div class=\"\">\n</div>"` | Store HTML snippet |
| `:let @c="I// \e"` | Store a "comment line" macro |

```bash +exec +acquire_terminal
nvim demo-execute.md
```

<!-- end_slide -->

# #9 Register in Insert/Command Mode

> <span style="color: #00d7ff">WHAT:</span> Paste register contents while typing with `<C-R>`
> <span style="color: #00d7ff">WHY:</span> Insert yanked text, filenames, or search terms without leaving insert mode

| Command | What it does |
|---------|--------------|
| `<C-R>a` | Insert register `a` in insert mode |
| `<C-R>/` | Insert last search pattern |
| `<C-R>:` | Insert last Ex command |
| `<C-R>%` | Insert current filename |
| `:<C-R>"` | Paste unnamed register on command line |

```bash +exec +acquire_terminal
nvim demo-special.md
```

<!-- end_slide -->

# #10 Clear and Inspect

> <span style="color: #00d7ff">WHAT:</span> View, filter, and reset register contents
> <span style="color: #00d7ff">WHY:</span> Debug your registers, clean up before a complex operation

| Command | What it does |
|---------|--------------|
| `:reg` | Show all register contents |
| `:reg abc` | Show only registers `a`, `b`, `c` |
| `qqq` | Record empty macro — clears register `q` |
| `:let @a=""` | Clear register `a` explicitly |
| `:let @a=@b` | Copy register `b` into `a` |

```bash +exec +acquire_terminal
nvim demo-named.md
```

<!-- end_slide -->

# Recap

| # | Technique | One-liner |
|---|-----------|-----------|
| 1 | Named `"a`–`"z` | Yank/delete into named slots, append with uppercase |
| 2 | Blackhole `"_` | Delete without polluting registers |
| 3 | Numbered `"0`–`"9` | Undo-history ring for deletes |
| 4 | Special `"%` `":` `"/` | Read-only access to Vim internals |
| 5 | Expression `"=` | Evaluate expressions, use Vim as calculator |
| 6 | Clipboard `"+` `"*` | System clipboard integration |
| 7 | Execute `@a` | Run register contents as commands |
| 8 | Preload `:let @x=` | Store command templates in registers |
| 9 | `<C-R>x` | Paste registers in insert/command mode |
| 10 | `:reg` / `qqq` | Inspect and clear registers |

<!-- end_slide -->

# That's All Folks!

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Thanks!" | figlet -f small -w 90
```
