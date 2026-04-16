# 10 Neovim Features You're Probably Not Using

<!-- new_lines: 3 -->

```bash +exec_replace
echo "10 Neovim Tricks" | figlet -f small -w 90
```

<!-- end_slide -->

# The Rules

- <span style="color: #00d7ff">BUILT-IN:</span> Built into Vim/Neovim - no plugins
- <span style="color: #00d7ff">VANILLA:</span> Works in vanilla config
- <span style="color: #00d7ff">PRACTICAL:</span> Actually useful in daily editing
- <span style="color: #00d7ff">UNCOMMON:</span> Not commonly known or used

<!-- end_slide -->

# #1 Shell Filter: `!` and `!!`

> <span style="color: #00d7ff">WHAT:</span> Pipe text through external commands
> <span style="color: #00d7ff">WHY:</span> Use any Unix tool as a text processor

| Command | What it does |
|---------|--------------|
| `:.!date` | Replace line with date output |
| `!ip sort` | Sort paragraph |
| `!ap jq .` | Format JSON in paragraph |
| `:%!column -t` | Align entire file |

```bash +exec +acquire_terminal
nvim demo-filter.md
```

<!-- end_slide -->

# #2 Visual Block Increment: `g Ctrl-a`

> <span style="color: #00d7ff">WHAT:</span> Create incrementing sequences in visual block
> <span style="color: #00d7ff">WHY:</span> Generate numbered lists, indices, IDs instantly

Select column of zeros, press `g Ctrl-a`.

```bash +exec +acquire_terminal
nvim demo-increment.md
```

<!-- end_slide -->

# #3 Global Command: `:g/pattern/cmd`

> <span style="color: #00d7ff">WHAT:</span> Run Ex command on all matching lines
> <span style="color: #00d7ff">WHY:</span> Surgical bulk operations without regex gymnastics

| Command | Effect |
|---------|--------|
| `:g/TODO/d` | Delete all TODOs |
| `:g/^$/d` | Delete empty lines |
| `:g/error/t$` | Copy error lines to end |
| `:g/func/norm A;` | Append `;` to all functions |

```bash +exec +acquire_terminal
nvim demo-global.md
```

<!-- end_slide -->

# #4 Command-line Registers: `Ctrl-r`

> <span style="color: #00d7ff">WHAT:</span> Insert register contents in : or / prompt
> <span style="color: #00d7ff">WHY:</span> No more typing long paths or search terms

| Shortcut | Inserts |
|----------|---------|
| `Ctrl-r Ctrl-w` | Word under cursor |
| `Ctrl-r "` | Last yank |
| `Ctrl-r /` | Last search pattern |
| `Ctrl-r =` | Expression (e.g., `system('date')`) |

```bash +exec +acquire_terminal
nvim demo-ctrlr.md
```

<!-- end_slide -->

# #5 Normal on Selection: `:'<,'>norm`

> <span style="color: #00d7ff">WHAT:</span> Run normal mode commands on each selected line
> <span style="color: #00d7ff">WHY:</span> Multi-cursor without plugins

Select lines, then:

| Command | Effect |
|---------|--------|
| `:'<,'>norm A,` | Append comma to each line |
| `:'<,'>norm I#` | Comment each line |
| `:'<,'>norm @q` | Run macro on each line |
| `:'<,'>norm f=lD` | Delete after = on each |

```bash +exec +acquire_terminal
nvim demo-norm.md
```

<!-- end_slide -->

# #6 The `g` Commands You Need

> <span style="color: #00d7ff">WHAT:</span> Navigation jumps with g prefix
> <span style="color: #00d7ff">WHY:</span> Jump to exactly where you need to be

| Command | Effect |
|---------|--------|
| `gi` | Go to last insert position + insert mode |
| `g;` | Jump to previous change |
| `g,` | Jump to next change |
| `gv` | Reselect last visual selection |

```bash +exec +acquire_terminal
nvim demo-norm.md
```

<!-- end_slide -->

# #7 Marks: Hidden Power

> <span style="color: #00d7ff">WHAT:</span> Auto-marks vim sets for you
> <span style="color: #00d7ff">WHY:</span> Jump to last edit, yank boundaries, etc.

| Mark | Jumps to |
|------|----------|
| ``` `` ``` | Previous position (toggle back!) |
| `` `. `` | Last change position |
| `` `" `` | Position when file was last closed |
| `` `[ `` / `` `] `` | Start/end of last yank or change |

```bash +exec +acquire_terminal
nvim demo-marks.md
```

<!-- end_slide -->

# #8 Command History Window: `q:`

> <span style="color: #00d7ff">WHAT:</span> Editable command history in buffer
> <span style="color: #00d7ff">WHY:</span> Compose complex commands with full editing

| Shortcut | Effect |
|----------|--------|
| `q:` | Opens command history window |
| `q/` | Opens search history window |
| `Ctrl-f` | In cmdline switches to window mode |

Edit any line, hit Enter to execute.

```bash +exec +acquire_terminal
nvim demo-norm.md
```

<!-- end_slide -->

# #9 Live Substitution Preview: `inccommand`

> <span style="color: #00d7ff">WHAT:</span> See substitution results before executing
> <span style="color: #00d7ff">WHY:</span> No more "oops wrong regex"

In your config:

```lua
vim.opt.inccommand = "split"
```

| Setting | Effect |
|---------|--------|
| `split` | Shows preview in split window |
| `nosplit` | Shows preview inline only |

```bash +exec +acquire_terminal
nvim demo-subst.md
```

<!-- end_slide -->

# #10 Copy/Move Lines: `:t` and `:m`

> <span style="color: #00d7ff">WHAT:</span> Duplicate or relocate lines without registers
> <span style="color: #00d7ff">WHY:</span> Keep your yank register untouched

| Command | Effect |
|---------|--------|
| `:t.` | Duplicate current line below |
| `:t0` | Copy line to top of file |
| `:t$` | Copy line to end of file |
| `:m+2` | Move line 2 lines down |
| `:'<,'>t.` | Duplicate selection below |

```bash +exec +acquire_terminal
nvim demo-copy.md
```

<!-- end_slide -->

# Bonus: Remote Control with `--listen`

> <span style="color: #00d7ff">WHAT:</span> Control Neovim from terminal
> <span style="color: #00d7ff">WHY:</span> Integration with external tools and scripts

- Left pane: `nvim --listen /tmp/nvim.sock file.txt`
- Right pane: `nvim --server /tmp/nvim.sock --remote-send ':e new.txt<CR>'`

```bash +exec +acquire_terminal
nvim --listen /tmp/nvim-demo.sock demo-listen.md \
  +'vsplit | terminal' \
  +'wincmd h'
```

<!-- end_slide -->

# Recap

| # | Feature | One-liner |
|---|---------|-----------|
| 1 | `!` / `!!` | Pipe through shell |
| 2 | `g Ctrl-a` | Visual block increment |
| 3 | `:g/pat/cmd` | Global command |
| 4 | `Ctrl-r` | Insert registers in cmdline |
| 5 | `:'<,'>norm` | Normal on selection |
| 6 | `gi`/`g;`/`gv` | g-command jumps |
| 7 | `` `. `` | Auto-marks / mark ranges |
| 8 | `q:` | Command history window |
| 9 | `inccommand` | Live substitution preview |
| 10 | `:t` / `:m` | Copy/move lines |

<!-- end_slide -->

# That's All Folks!

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Thanks!" | figlet -f small -w 90
```
