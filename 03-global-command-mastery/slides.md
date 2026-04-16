# Global Command Mastery

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Global Command" | figlet -f small -w 90
```

<!-- end_slide -->

# #1 Basic `:g` and `:v`

> <span style="color: #00d7ff">WHAT:</span> `:g/pattern/cmd` runs a command on every matching line; `:v` targets NON-matching lines
> <span style="color: #00d7ff">WHY:</span> The foundation of everything — filter, delete, or display lines by pattern

| Command | What it does |
|---------|--------------|
| `:g/pattern/d` | Delete every line matching pattern |
| `:v/pattern/d` | Delete every line NOT matching pattern (keep only matches) |
| `:g/pattern/#` | Display matching lines with line numbers |
| `:g/pattern/p` | Print matching lines (like grep inside Vim) |

```bash +exec +acquire_terminal
nvim demo-filter.md
```

<!-- end_slide -->

# #2 Delete Blank Lines

> <span style="color: #00d7ff">WHAT:</span> Remove or compress empty lines in one pass
> <span style="color: #00d7ff">WHY:</span> Clean up pasted output, log files, or code with too much vertical whitespace

| Command | What it does |
|---------|--------------|
| `:g/^\s*$/d` | Delete all blank lines (including whitespace-only) |
| `:v/\S/d` | Delete lines with no non-whitespace (same effect) |
| `:v/./,/./-j` | Compress runs of blank lines into a single blank line |

```bash +exec +acquire_terminal
nvim demo-transform.md
```

<!-- end_slide -->

# #3 Range-based `:g`

> <span style="color: #00d7ff">WHAT:</span> Use address ranges with `:g` to operate on blocks between two patterns
> <span style="color: #00d7ff">WHY:</span> Delete or join entire sections — like folding code blocks without a fold plugin

| Command | What it does |
|---------|--------------|
| `:g/START/,/END/d` | Delete all lines from START to END (inclusive) |
| `:g/START/,/END/j` | Join all lines between START and END into one line |
| `:g/BEGIN/,/END/s/old/new/g` | Substitute only within matched blocks |
| `:g/<<<<<<</,/>>>>>>>/d` | Delete all merge conflict markers |

```bash +exec +acquire_terminal
nvim demo-ranges.md
```

<!-- end_slide -->

# #4 Copy and Move with `:g`

> <span style="color: #00d7ff">WHAT:</span> `:t` (copy) and `:m` (move) lines matched by `:g`
> <span style="color: #00d7ff">WHY:</span> Collect scattered lines, reorder a file, or reverse it entirely

| Command | What it does |
|---------|--------------|
| `:g/pattern/t$` | Copy every matching line to end of file |
| `:g/pattern/m$` | Move every matching line to end of file |
| `:g/stage/t'a` | Copy matches to the line marked `a` |
| `:g/^/m0` | Reverse the entire file! |

```bash +exec +acquire_terminal
nvim demo-transform.md
```

<!-- end_slide -->

# #5 `:g` with Substitution

> <span style="color: #00d7ff">WHAT:</span> Combine `:g` to select lines, then `:s` to transform them
> <span style="color: #00d7ff">WHY:</span> Surgical edits — change values only on lines that match a context pattern

| Command | What it does |
|---------|--------------|
| `:g/fred/s/dick/joe/g` | On lines with "fred", replace "dick" with "joe" |
| `:'a,'bg/error/s/status=\d/status=0/g` | Fix status codes only on error lines in range |
| `:g/class/s/private/public/g` | Make fields public only in class declarations |
| `:g/test/s/enabled=true/enabled=false/g` | Disable only test-related flags |

```bash +exec +acquire_terminal
nvim demo-nested.md
```

<!-- end_slide -->

# #6 `:g` with Normal Commands

> <span style="color: #00d7ff">WHAT:</span> Execute normal-mode keystrokes on every matching line
> <span style="color: #00d7ff">WHY:</span> Use the full power of normal mode edits, applied globally

| Command | What it does |
|---------|--------------|
| `:%norm jdd` | Delete every other line |
| `:g/^\d/norm! ^A` | Increment the first number on lines starting with a digit |
| `:g/TODO/norm! I/* ` | Prepend `/* ` to every TODO line |
| `:g/^#/norm! A {#id}` | Append `{#id}` to every heading |

```bash +exec +acquire_terminal
nvim demo-transform.md
```

<!-- end_slide -->

# #7 Collect to Register

> <span style="color: #00d7ff">WHAT:</span> Yank matching lines into a named register (uppercase = append)
> <span style="color: #00d7ff">WHY:</span> Gather scattered TODOs, errors, or notes — then paste or export them

| Command | What it does |
|---------|--------------|
| `:let @a=""` | Clear register `a` first |
| `:g/TODO/y A` | Append every TODO line to register `a` |
| `:g/FIXME/y A` | Keep appending — FIXME lines too |
| `"ap` or `:let @*=@a` | Paste register or copy to system clipboard |

```bash +exec +acquire_terminal
nvim demo-collect.md
```

<!-- end_slide -->

# #8 Filter to File

> <span style="color: #00d7ff">WHAT:</span> Write matching lines to an external file with `:w>>`
> <span style="color: #00d7ff">WHY:</span> Extract errors, warnings, or sections into a separate file for analysis

| Command | What it does |
|---------|--------------|
| `:g/^Error/ .w >> errors.txt` | Append error lines to errors.txt |
| `:g/WARNING/ .w >> warnings.txt` | Append warning lines to warnings.txt |
| `:'a,'bg/pattern/ .w >> out.txt` | Filter within a range to file |
| `:g/TODO/ .w >> todo-list.txt` | Extract all TODOs into a file |

```bash +exec +acquire_terminal
nvim demo-filter.md
```

<!-- end_slide -->

# #9 Double-space and Duplicate

> <span style="color: #00d7ff">WHAT:</span> Structural transforms — add blank lines or duplicate every line
> <span style="color: #00d7ff">WHY:</span> Format text for readability or create before/after pairs for editing

| Command | What it does |
|---------|--------------|
| `:g/^/put _` | Double-space the file (insert blank line after each line) |
| `:g/^/t.` | Duplicate every line |
| `:g/^/t.\|s/.*/-- &/` | Duplicate and comment-prefix the copy |
| `:g/./put _` | Double-space only non-blank lines |

```bash +exec +acquire_terminal
nvim demo-transform.md
```

<!-- end_slide -->

# #10 Display with Context

> <span style="color: #00d7ff">WHAT:</span> Show matching lines with surrounding context using `:z`
> <span style="color: #00d7ff">WHY:</span> Like `grep -C` but inside Vim — see matches in context without jumping around

| Command | What it does |
|---------|--------------|
| `:g/pattern/z#.5` | Show each match with 5 lines of context + line numbers |
| `:g/pattern/z#.3` | Same with 3 lines of context |
| `:g/ERROR/z#.5` | Spot errors with surrounding log context |
| `:g/def /z#.3` | Browse all function definitions with context |

```bash +exec +acquire_terminal
nvim demo-collect.md
```

<!-- end_slide -->

# Recap

| # | Technique | One-liner |
|---|-----------|-----------|
| 1 | `:g` and `:v` | Filter, delete, or display lines by pattern |
| 2 | Blank line cleanup | `:g/^\s*$/d` or compress with `:v/./,/./-j` |
| 3 | Range-based `:g` | Operate on blocks between two patterns |
| 4 | `:t` and `:m` | Copy or move matched lines; `:g/^/m0` reverses file |
| 5 | `:g` + `:s` | Substitute only on lines matching a context |
| 6 | `:g` + `norm` | Execute normal-mode commands on matched lines |
| 7 | Collect to register | `:g/pattern/y A` to gather lines |
| 8 | Filter to file | `:g/pattern/ .w >> file.txt` to export matches |
| 9 | Double-space / duplicate | `:g/^/put _` or `:g/^/t.` for structural transforms |
| 10 | Display with context | `:g/pattern/z#.5` for grep-like context view |

<!-- end_slide -->

# That's All Folks!

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Thanks!" | figlet -f small -w 90
```
