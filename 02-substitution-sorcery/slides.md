# Substitution Sorcery

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Substitution Sorcery" | figlet -f small -w 90
```

<!-- end_slide -->

# #1 Reuse Last Search

> <span style="color: #00d7ff">WHAT:</span> Use empty pattern to repeat last `/search`
> <span style="color: #00d7ff">WHY:</span> Search first, verify matches, then replace with confidence

| Command | What it does |
|---------|--------------|
| `/pattern` then `:%s//new/g` | Replace last search match |
| `:%s/~/new/g` | Reuse last *replacement* string |
| `:%s//\=@a/g` | Last search -> register `a` contents |
| `&` or `:&&` | Repeat last substitution |

```bash +exec +acquire_terminal
nvim demo-patterns.md
```

<!-- end_slide -->

# #2 Clean Up Whitespace

> <span style="color: #00d7ff">WHAT:</span> Strip trailing spaces, DOS returns, and blank line spam
> <span style="color: #00d7ff">WHY:</span> Every linter complains, every diff is noisy — fix it in one pass

| Command | What it does |
|---------|--------------|
| `:%s/\s\+$//` | Remove trailing whitespace |
| `:%s/\r//g` | Strip DOS carriage returns `^M` |
| `:%s/^\n\+/\r/` | Compress consecutive blank lines to one |
| `:%s/\t/    /g` | Convert tabs to 4 spaces |

```bash +exec +acquire_terminal
nvim demo-cleanup.md
```

<!-- end_slide -->

# #3 Expression Substitution `\=`

> <span style="color: #00d7ff">WHAT:</span> Use `\=` to evaluate Vimscript in the replacement
> <span style="color: #00d7ff">WHY:</span> Increment numbers, insert dates, compute values on the fly

| Command | What it does |
|---------|--------------|
| `:%s/\d\+/\=submatch(0)+1/g` | Increment every number by 1 |
| `:%s/\$\d\+/\="$".string(submatch(0)[1:]+10)/g` | Add $10 to prices |
| `:s/__date__/\=strftime("%Y-%m-%d")/` | Insert today's date |
| `:%s/item_\zs\d\+/\=line(".")` | Number items by line number |

```bash +exec +acquire_terminal
nvim demo-expressions.md
```

<!-- end_slide -->

# #4 Register in Substitution

> <span style="color: #00d7ff">WHAT:</span> Paste register contents into the replacement string
> <span style="color: #00d7ff">WHY:</span> Replace with yanked text without retyping it

| Command | What it does |
|---------|--------------|
| `:s/pattern/\=@a/g` | Replace with contents of register `a` |
| `:s/pattern/\=@"/g` | Replace with last yank |
| `:s/pattern/\=@0/g` | Replace with yank register |
| `:s/fred/<C-R>a/g` | Insert register `a` literally on cmdline |

```bash +exec +acquire_terminal
nvim demo-expressions.md
```

<!-- end_slide -->

# #5 Swap Fields

> <span style="color: #00d7ff">WHAT:</span> Capture groups `\(\)` to rearrange columns or fields
> <span style="color: #00d7ff">WHY:</span> Restructure data without leaving Vim

| Command | What it does |
|---------|--------------|
| `:s/\(.*\):\(.*\)/\2:\1/` | Swap around colon |
| `:s/\(\w\+\),\(\w\+\)/\2,\1/` | Swap CSV columns |
| `:%s/^\(\S\+\)\s\+\(\S\+\)/\2 \1/` | Swap first two words |
| `:s/\(.*\)=\(.*\)/\2=\1/` | Swap around `=` sign |

```bash +exec +acquire_terminal
nvim demo-fields.md
```

<!-- end_slide -->

# #6 Non-greedy Match `\{-}`

> <span style="color: #00d7ff">WHAT:</span> Vim's non-greedy quantifier — match as little as possible
> <span style="color: #00d7ff">WHY:</span> Stop `.*` from gobbling your entire line

| Command | What it does |
|---------|--------------|
| `:%s/^.\{-}pdf/new.pdf/` | Replace up to FIRST "pdf" |
| `:%s/<.\{-}>//g` | Remove HTML tags (non-greedy) |
| `:%s/".\{-}"/(&)/g` | Wrap each quoted string in parens |
| `:%s/src.\{-}\//dest\//` | Replace first path component |

```bash +exec +acquire_terminal
nvim demo-html.md
```

<!-- end_slide -->

# #7 OR Substitution

> <span style="color: #00d7ff">WHAT:</span> Use `\|` to match multiple alternatives at once
> <span style="color: #00d7ff">WHY:</span> One command instead of three — replace several words in a single pass

| Command | What it does |
|---------|--------------|
| `:%s/goat\|cow/sheep/gc` | Replace either word with "sheep" |
| `:%s/true\|false/BOOL/g` | Normalize booleans |
| `:%s/TODO\|FIXME\|HACK/NOTE/g` | Unify comment tags |
| `:%s/\cwarning\|error/ISSUE/g` | Case-insensitive OR match |

```bash +exec +acquire_terminal
nvim demo-patterns.md
```

<!-- end_slide -->

# #8 Auto-increment in Substitution

> <span style="color: #00d7ff">WHAT:</span> Combine `:g` and `:let` to generate sequential numbers
> <span style="color: #00d7ff">WHY:</span> Number list items, generate IDs, create sequences

| Command | What it does |
|---------|--------------|
| `:let i=1 \| %g/item/s/xx/\=i/ \| let i=i+1` | Replace `xx` with 1,2,3... |
| `:let i=100 \| %g/^-/s/^/\=i." "/ \| let i=i+1` | Prefix lines with 100,101... |
| `:%s/ID_PLACEHOLDER/\="ID_".line(".")/g` | Number by line position |

```bash +exec +acquire_terminal
nvim demo-expressions.md
```

<!-- end_slide -->

# #9 Substitute in Column

> <span style="color: #00d7ff">WHAT:</span> Target a specific column position with counted groups
> <span style="color: #00d7ff">WHY:</span> Change the 3rd field in a table without touching the 1st

| Command | What it does |
|---------|--------------|
| `:%s/\(\(\w\+\s\+\)\{2}\)old/\1new/` | Replace "old" only in 3rd column |
| `:%s/\(\S\+\s\+\)\{2}\zs\S\+/REPLACED/` | Replace 3rd whitespace-separated field |
| `:'<,'>s/\%Vold/new/g` | Substitute only within visual selection |

```bash +exec +acquire_terminal
nvim demo-patterns.md
```

<!-- end_slide -->

# #10 Strip HTML Tags

> <span style="color: #00d7ff">WHAT:</span> Remove HTML/XML markup while preserving content
> <span style="color: #00d7ff">WHY:</span> Extract plain text from HTML without external tools

| Command | What it does |
|---------|--------------|
| `:%s/<[^>]\+>//g` | Strip single-line tags |
| `:%s/<\_.\{-1,}>//g` | Strip multi-line tags (`\_` matches newlines) |
| `:%s/<\(br\|hr\)[^>]*>/\r/g` | Replace `<br>` / `<hr>` with newlines |
| `:%s/&amp;\|&lt;\|&gt;/\={'&amp;':'&','&lt;':'<','&gt;':'>'}[submatch(0)]/g` | Decode entities |

```bash +exec +acquire_terminal
nvim demo-html.md
```

<!-- end_slide -->

# Recap

| # | Technique | One-liner |
|---|-----------|-----------|
| 1 | Empty pattern `//` | Reuse last search in substitution |
| 2 | `\s\+$` cleanup | Strip trailing whitespace & DOS returns |
| 3 | `\=expr` | Evaluate Vimscript in replacement |
| 4 | `\=@a` | Paste register into replacement |
| 5 | `\(\)` groups | Swap fields with capture groups |
| 6 | `\{-}` | Non-greedy matching |
| 7 | `\|` alternation | OR-match multiple words |
| 8 | `:let i` + `:g` | Auto-incrementing replacement |
| 9 | Column targeting | Substitute in specific column |
| 10 | `<[^>]\+>` | Strip HTML tags |

<!-- end_slide -->

# That's All Folks!

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Thanks!" | figlet -f small -w 90
```
