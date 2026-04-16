# Macros & Automation

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Macros" | figlet -f small -w 90
```

<!-- end_slide -->

# #1 Recording Basics

> <span style="color: #00d7ff">WHAT:</span> Record a sequence of keystrokes into a register, then replay it
> <span style="color: #00d7ff">WHY:</span> Turn any repetitive editing task into a one-key replay

| Command | What it does |
|---------|--------------|
| `qq` | Start recording into register `q` |
| `q` | Stop recording |
| `@q` | Play back register `q` |
| `@@` | Repeat the last played macro |
| `5@q` | Play macro `q` five times |

```bash +exec +acquire_terminal
nvim demo-record.md
```

<!-- end_slide -->

# #2 Edit a Macro

> <span style="color: #00d7ff">WHAT:</span> Paste a macro's register, edit the text, then yank it back
> <span style="color: #00d7ff">WHY:</span> Fix a typo or tweak a long macro without re-recording from scratch

| Command | What it does |
|---------|--------------|
| `"qp` | Paste the contents of register `q` |
| *(edit the pasted text)* | Fix the mistake in the macro sequence |
| `"qdd` | Delete-yank the corrected line back into register `q` |
| `"Qdd` | Append a line to register `q` (uppercase = append) |
| `:reg q` | Inspect what register `q` currently holds |

```bash +exec +acquire_terminal
nvim demo-record.md
```

<!-- end_slide -->

# #3 Recursive Macros

> <span style="color: #00d7ff">WHAT:</span> A macro that calls itself — runs until it hits an error
> <span style="color: #00d7ff">WHY:</span> Process an entire file without knowing how many lines there are

| Command | What it does |
|---------|--------------|
| `qqqq` | Clear register `q` first (record empty macro) |
| `qQ...@qq` | Record into `Q` (append to `q`), end with `@q` |
| `@q` | Launch — it recurses until a motion fails |
| `qQ` vs `qq` | Append mode preserves existing content |

```bash +exec +acquire_terminal
nvim demo-recursive.md
```

<!-- end_slide -->

# #4 Apply to Visual Selection

> <span style="color: #00d7ff">WHAT:</span> Run a macro on every line in a visual selection
> <span style="color: #00d7ff">WHY:</span> Scope a macro to exactly the lines you want, not the whole file

| Command | What it does |
|---------|--------------|
| `:'<,'>norm @q` | Run macro `q` on each selected line |
| `:'<,'>norm! @q` | Same, ignoring user mappings |
| `V5j:norm @q` | Select 6 lines, run macro on each |
| `:'<,'>g/pattern/norm @q` | Run only on matching selected lines |

```bash +exec +acquire_terminal
nvim demo-norm.md
```

<!-- end_slide -->

# #5 The Dot Command

> <span style="color: #00d7ff">WHAT:</span> `.` repeats the last change — pair with `n` for search-and-repeat
> <span style="color: #00d7ff">WHY:</span> Selective find-and-replace with full control over each occurrence

| Command | What it does |
|---------|--------------|
| `.` | Repeat last change (insert, delete, replace, etc.) |
| `/pattern` then `cgn replacement <ESC>` | Change next match |
| `n.n.n.` | Skip forward, apply, skip, apply... |
| `dgn` | Delete next search match |
| `u` | Undo if you applied `.` to the wrong spot |

```bash +exec +acquire_terminal
nvim demo-dotcmd.md
```

<!-- end_slide -->

# #6 Repeat Last Ex Command

> <span style="color: #00d7ff">WHAT:</span> `@:` replays the last `:` command, then `@@` keeps going
> <span style="color: #00d7ff">WHY:</span> Iterate an Ex command (`:next`, `:bnext`, `:s/...`) without retyping

| Command | What it does |
|---------|--------------|
| `@:` | Repeat last Ex (command-line) command |
| `@@` | Repeat whatever `@` just ran (including `@:`) |
| `:bnext` then `@:` `@@` `@@` | Walk through buffers |
| `:s/old/new/` then `@:` | Repeat substitution on next line |

```bash +exec +acquire_terminal
nvim demo-record.md
```

<!-- end_slide -->

# #7 Abbreviations

> <span style="color: #00d7ff">WHAT:</span> Auto-expand short strings as you type in insert or command mode
> <span style="color: #00d7ff">WHY:</span> Auto-correct typos, expand boilerplate, insert signatures

| Command | What it does |
|---------|--------------|
| `:ab teh the` | Auto-correct "teh" everywhere |
| `:iab sig -- Regards, Name` | Expand "sig" only in insert mode |
| `:cab Wq wq` | Fix common command typo |
| `:ab` | List all current abbreviations |
| `:una teh` | Remove the abbreviation for "teh" |

```bash +exec +acquire_terminal
nvim demo-record.md
```

<!-- end_slide -->

# #8 Auto-increment with Macros

> <span style="color: #00d7ff">WHAT:</span> Record a macro that duplicates a line and increments the number
> <span style="color: #00d7ff">WHY:</span> Generate numbered sequences, test data, or ID lists instantly

| Command | What it does |
|---------|--------------|
| `o1<ESC>` | Start by inserting the number 1 |
| `qqYp<C-A>q` | Record: yank line, paste below, increment |
| `20@q` | Replay 20 times to get 1..21 |
| `<C-A>` / `<C-X>` | Increment / decrement number under cursor |
| `g<C-A>` (visual) | Create an incrementing sequence from selection |

```bash +exec +acquire_terminal
nvim demo-increment.md
```

<!-- end_slide -->

# #9 Chaining with Maps

> <span style="color: #00d7ff">WHAT:</span> Combine macros with Ex commands in a single mapping
> <span style="color: #00d7ff">WHY:</span> Build one-key workflows: macro + save + close, macro + next file, etc.

| Command | What it does |
|---------|--------------|
| `:nnoremap <leader>r @q:update<bar>bnext<CR>` | Run macro, save, next buffer |
| `:nnoremap ] @q:update<bar>bd<CR>` | Run macro, save, close buffer |
| `:nnoremap <leader>m @q:s/done/true/<CR>` | Run macro then substitute |
| `:command! -range Macro '<,'>norm @q` | Custom command for macro on range |

```bash +exec +acquire_terminal
nvim demo-norm.md
```

<!-- end_slide -->

# #10 The Power of `:norm`

> <span style="color: #00d7ff">WHAT:</span> Execute normal-mode commands from the command line on many lines
> <span style="color: #00d7ff">WHY:</span> Apply any edit to matching lines, ranges, or the entire file at once

| Command | What it does |
|---------|--------------|
| `:g/pattern/norm @q` | Run macro `q` on every line matching pattern |
| `:%norm A;` | Append semicolon to every line in the file |
| `:%norm I// ` | Comment out every line (C-style) |
| `:g/^func/norm A {` | Append ` {` to lines starting with `func` |
| `:'<,'>norm 0f=lD` | Delete from `=` onward on selected lines |

```bash +exec +acquire_terminal
nvim demo-norm.md
```

<!-- end_slide -->

# Recap

| # | Technique | One-liner |
|---|-----------|-----------|
| 1 | `qq` / `@q` | Record and play back macros |
| 2 | `"qp` / `"qdd` | Paste, edit, and re-yank a macro |
| 3 | Recursive `@q` | Self-calling macro runs until error |
| 4 | `:'<,'>norm @q` | Apply macro to visual selection |
| 5 | `.` dot command | Repeat last change, pair with `n` |
| 6 | `@:` / `@@` | Repeat last Ex command |
| 7 | `:ab` / `:iab` | Auto-expand abbreviations |
| 8 | `Yp<C-A>` | Auto-increment with macros |
| 9 | `:nnoremap` | Chain macros with Ex commands |
| 10 | `:norm` / `:g/norm` | Run normal commands on matching lines |

<!-- end_slide -->

# That's All Folks!

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Thanks!" | figlet -f small -w 90
```
