# Search Kung Fu

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Search Kung Fu" | figlet -f small -w 90
```

<!-- end_slide -->

# #1 Search Offsets

> <span style="color: #00d7ff">WHAT:</span> Position cursor relative to a search match
> <span style="color: #00d7ff">WHY:</span> Land exactly where you need to edit, not just where the match starts

| Command | What it does |
|---------|--------------|
| `/joe/e` | Cursor on end of match |
| `/joe/e+1` | One char after end of match |
| `/joe/s-2` | Two chars before start of match |
| `/joe/+3` | Three lines below the match |
| `/joe/-2` | Two lines above the match |
| `/joe/b+2` | Two chars from beginning of match |

```bash +exec +acquire_terminal
nvim demo-offsets.md
```

<!-- end_slide -->

# #2 Multi-line Search

> <span style="color: #00d7ff">WHAT:</span> Match patterns that span across line breaks
> <span style="color: #00d7ff">WHY:</span> Search for code blocks, HTML tags, and structures that wrap lines

| Command | What it does |
|---------|--------------|
| `/begin\_.*end/` | Match "begin" to "end" across lines |
| `/fred\_s*joe/` | "fred" then whitespace/newlines then "joe" |
| `/open\_.\{-}close/` | Non-greedy multi-line match |
| `\_s` | Whitespace including newlines |
| `\_.*` | Any characters including newlines |

```bash +exec +acquire_terminal
nvim demo-multiline.md
```

<!-- end_slide -->

# #3 Word Boundaries

> <span style="color: #00d7ff">WHAT:</span> Match whole words only, not partial matches
> <span style="color: #00d7ff">WHY:</span> Stop matching "alfred" when you search for "fred"

| Command | What it does |
|---------|--------------|
| `/\<fred\>/` | Exact word "fred" only |
| `/\<\d\d\d\d\>/` | Exactly 4 digits (e.g., year) |
| `/\<pre\w*\>/` | Words starting with "pre" |
| `/\<\w*ing\>/` | Words ending with "ing" |
| `*` | Search word under cursor (whole word) |
| `g*` | Search word under cursor (partial) |

```bash +exec +acquire_terminal
nvim demo-boundaries.md
```

<!-- end_slide -->

# #4 OR and AND Search

> <span style="color: #00d7ff">WHAT:</span> Combine multiple search patterns with boolean logic
> <span style="color: #00d7ff">WHY:</span> Find lines matching multiple criteria in one search

| Command | What it does |
|---------|--------------|
| `/fred\|joe/` | Match "fred" OR "joe" |
| `/error\|warn\|fatal/` | Match any of three patterns |
| `/.*fred\&.*joe/` | Both "fred" AND "joe" on same line |
| `/.*joe\&.*fred/` | Same — AND is order-independent |
| `/\(error\|warn\).*server/` | "error" or "warn" followed by "server" |

```bash +exec +acquire_terminal
nvim demo-patterns.md
```

<!-- end_slide -->

# #5 Zero-width Delimiters: `\zs` and `\ze`

> <span style="color: #00d7ff">WHAT:</span> Set the start/end of the actual match within a larger pattern
> <span style="color: #00d7ff">WHY:</span> Match only what you want to change, while using context to find it

| Command | What it does |
|---------|--------------|
| `/<\zs[^>]*\ze>/` | Match tag contents (not the brackets) |
| `/href="\zs[^"]*\ze"/` | Match URL inside href attribute |
| `/def \zs\w\+\ze(/` | Match function name only |
| `/\$\zs\d\+\.\d\+/` | Match digits after dollar sign |

Use with `:s` — only the `\zs..\ze` part gets replaced!

```bash +exec +acquire_terminal
nvim demo-patterns.md
```

<!-- end_slide -->

# #6 Search in Range

> <span style="color: #00d7ff">WHAT:</span> Restrict search to specific line numbers or columns
> <span style="color: #00d7ff">WHY:</span> Focus on a section of a large file without noise from elsewhere

| Command | What it does |
|---------|--------------|
| `/\%>20l\%<30lgoat/` | "goat" between lines 20–30 |
| `/\%>10l\%<50lerror/` | "error" between lines 10–50 |
| `/\%>5cpattern/` | Match only after column 5 |
| `/\%3lpattern/` | Match only on line 3 |
| `/\%>20l\%<30l\%>10c\%<40cerr/` | Box region: lines + columns |

```bash +exec +acquire_terminal
nvim demo-range.md
```

<!-- end_slide -->

# #7 Pulling Words to Search

> <span style="color: #00d7ff">WHAT:</span> Grab text under cursor into search or command line
> <span style="color: #00d7ff">WHY:</span> Search for variables, functions, errors without typing them

| Command | What it does |
|---------|--------------|
| `*` | Search forward for exact word under cursor |
| `#` | Search backward for exact word under cursor |
| `/<C-r><C-w>` | Pull word under cursor into `/` prompt |
| `/<C-r><C-a>` | Pull WORD under cursor (includes punctuation) |
| `:<C-r><C-w>` | Pull word into `:` command line |
| `/<C-r>/` | Pull last search pattern into prompt |

```bash +exec +acquire_terminal
nvim demo-boundaries.md
```

<!-- end_slide -->

# #8 Regex Memory (Backreferences)

> <span style="color: #00d7ff">WHAT:</span> Capture groups and reuse them in the same search
> <span style="color: #00d7ff">WHY:</span> Find repeated words, swapped pairs, mirrored patterns

| Command | What it does |
|---------|--------------|
| `/\(\w\+\).*\1/` | Find a word repeated later on the same line |
| `/\(fred\).*\(joe\).*\2.*\1/` | fred..joe..joe..fred pattern |
| `:s/\(\w\+\) \(\w\+\)/\2 \1/` | Swap two words |
| `/^\(.*\)\n\1$/` | Find duplicate consecutive lines |

```bash +exec +acquire_terminal
nvim demo-patterns.md
```

<!-- end_slide -->

# #9 Very Magic Mode: `\v`

> <span style="color: #00d7ff">WHAT:</span> Make regex behave like Perl/Python — no backslash madness
> <span style="color: #00d7ff">WHY:</span> Write readable patterns without escaping every `(`, `|`, `+`

| Vim default | Very magic `\v` equivalent |
|-------------|---------------------------|
| `/\(fred\|joe\)/` | `/\v(fred|joe)/` |
| `/\d\{2,4}/` | `/\v\d{2,4}/` |
| `/\w\+@\w\+\.\w\+/` | `/\v\w+\@\w+\.\w+/` |
| `/\c\v([^aeiou]&\a){4}/` | Four consecutive consonants (case insensitive) |

`\v` = very magic, `\V` = very nomagic (literal search)

```bash +exec +acquire_terminal
nvim demo-patterns.md
```

<!-- end_slide -->

# #10 Search History Window: `q/`

> <span style="color: #00d7ff">WHAT:</span> Open a full buffer window of your search history
> <span style="color: #00d7ff">WHY:</span> Edit complex searches with full Vim editing power, not just arrow keys

| Command | What it does |
|---------|--------------|
| `q/` | Open search history window |
| `q:` | Open command history window |
| `<C-f>` | Switch from cmdline to history window |
| `Enter` | Execute the search under cursor |
| `j`/`k` | Navigate history entries |

Edit any previous search, press Enter to run it.

```bash +exec +acquire_terminal
nvim demo-patterns.md
```

<!-- end_slide -->

# Recap

| # | Technique | Key command |
|---|-----------|-------------|
| 1 | Search Offsets | `/joe/e`, `/joe/+3` |
| 2 | Multi-line Search | `/begin\_.*end/` |
| 3 | Word Boundaries | `/\<fred\>/`, `*` |
| 4 | OR and AND | `/fred\|joe/`, `\&` |
| 5 | Zero-width Delimiters | `\zs`, `\ze` |
| 6 | Search in Range | `/\%>20l\%<30l.../` |
| 7 | Pulling Words | `*`, `#`, `<C-r><C-w>` |
| 8 | Backreferences | `\(\w\+\).*\1` |
| 9 | Very Magic | `\v(fred|joe)` |
| 10 | Search History | `q/` |

<!-- end_slide -->

# That's All Folks!

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Thanks!" | figlet -f small -w 90
```
