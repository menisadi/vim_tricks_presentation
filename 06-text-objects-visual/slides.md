# Text Objects & Visual Mode

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Text Objects" | figlet -f small -w 90
```

<!-- end_slide -->

# #1 Inner vs Around

> <span style="color: #00d7ff">WHAT:</span> `i` (inner) selects inside delimiters, `a` (around) includes them
> <span style="color: #00d7ff">WHY:</span> The most fundamental Vim text object concept — master this and everything else clicks

| Command | What it does |
|---------|--------------|
| `diw` | Delete inner word (just the word) |
| `daw` | Delete a word (word + surrounding space) |
| `di"` | Delete inside double quotes |
| `da"` | Delete quoted string including the quotes |
| `ci(` | Change inside parentheses |
| `da(` | Delete everything including the parens |

```bash +exec +acquire_terminal
nvim demo-objects.md
```

<!-- end_slide -->

# #2 Block Text Objects

> <span style="color: #00d7ff">WHAT:</span> Target content inside `{}`, `[]`, `()` — Vim finds the matching pair
> <span style="color: #00d7ff">WHY:</span> Rewrite function bodies, array contents, or argument lists in one motion

| Command | What it does |
|---------|--------------|
| `di{` / `diB` | Delete inside curly braces |
| `da{` / `daB` | Delete braces and their contents |
| `di[` | Delete inside square brackets |
| `da[` | Delete brackets and contents |
| `ci(` / `cib` | Change inside parentheses |
| `vi{V` | Select brace block then expand to full lines |

```bash +exec +acquire_terminal
nvim demo-code.md
```

<!-- end_slide -->

# #3 Tag Text Objects

> <span style="color: #00d7ff">WHAT:</span> `it`/`at` operate on HTML/XML tag pairs, `i<`/`a<` on angle brackets
> <span style="color: #00d7ff">WHY:</span> Edit HTML content without destroying markup structure

| Command | What it does |
|---------|--------------|
| `dit` | Delete content between matching tags |
| `dat` | Delete the entire tag including open/close |
| `cit` | Change the text inside a tag pair |
| `vat` | Visually select entire tag block |
| `di<` | Delete inside angle brackets (tag name) |
| `ci<` | Change the tag name inside `<...>` |

```bash +exec +acquire_terminal
nvim demo-html.md
```

<!-- end_slide -->

# #4 Sentence and Paragraph

> <span style="color: #00d7ff">WHAT:</span> `s` = sentence (ends at `.!?`), `p` = paragraph (separated by blank lines)
> <span style="color: #00d7ff">WHY:</span> Reorganize prose, move paragraphs, delete sentences — write at the speed of thought

| Command | What it does |
|---------|--------------|
| `das` | Delete a sentence (including trailing space) |
| `cis` | Change inner sentence |
| `dap` | Delete a paragraph (including trailing blank line) |
| `vip` | Visually select inner paragraph (no blank lines) |
| `yap` | Yank a full paragraph |
| `}` / `{` | Jump to next/previous paragraph boundary |

```bash +exec +acquire_terminal
nvim demo-prose.md
```

<!-- end_slide -->

# #5 Visual Block Mode

> <span style="color: #00d7ff">WHAT:</span> `<C-V>` selects a rectangular column — then insert, append, change, or delete
> <span style="color: #00d7ff">WHY:</span> Edit tabular data, add prefixes to many lines, or modify aligned columns

| Command | What it does |
|---------|--------------|
| `<C-V>` | Enter visual block mode |
| `<C-V>jjjI` + text + `<Esc>` | Insert text at the start of each selected line |
| `<C-V>jjjA` + text + `<Esc>` | Append text at the end of each selected line |
| `<C-V>jjjc` + text + `<Esc>` | Replace the selected column with new text |
| `<C-V>jjjr-` | Replace every character in selection with `-` |
| `<C-V>jjjd` | Delete the selected column |

```bash +exec +acquire_terminal
nvim demo-columns.md
```

<!-- end_slide -->

# #6 Visual Block Tricks

> <span style="color: #00d7ff">WHAT:</span> Combine block selection with motions for surgical column editing
> <span style="color: #00d7ff">WHY:</span> Remove comment prefixes, reorder columns, fix alignment — all without regex

| Command | What it does |
|---------|--------------|
| `0<C-V>10j2ld` | Delete first 3 chars from 11 lines (e.g., `// ` comments) |
| `<C-V>}$A,<Esc>` | Append comma to every line in paragraph |
| `<C-V>jjj$` | Select to end of line (ragged right edge) |
| `<C-V>jjjg<C-A>` | Create incrementing sequence (1,2,3...) |
| `gv` | Reselect last visual block for adjustments |

```bash +exec +acquire_terminal
nvim demo-columns.md
```

<!-- end_slide -->

# #7 Reselect and Navigate

> <span style="color: #00d7ff">WHAT:</span> Jump between ends of a visual selection, reselect, or highlight last change
> <span style="color: #00d7ff">WHY:</span> Fine-tune selections without starting over — save time on complex edits

| Command | What it does |
|---------|--------------|
| `gv` | Reselect the last visual selection |
| `o` | Jump to the other end of the visual selection |
| `O` | Jump to the other corner (in block mode) |
| `` `[v`] `` | Select the region of last change/yank |
| `` `< `` / `` `> `` | Jump to start/end of last visual selection |
| `gn` | Select next search match (combine with `.` to repeat) |

```bash +exec +acquire_terminal
nvim demo-prose.md
```

<!-- end_slide -->

# #8 Visual Mode Substitution

> <span style="color: #00d7ff">WHAT:</span> Run substitutions only within a visual selection
> <span style="color: #00d7ff">WHY:</span> Change text in one section without affecting identical text elsewhere

| Command | What it does |
|---------|--------------|
| `:'<,'>s/old/new/g` | Substitute within visual line selection |
| `:'<,'>s/\%Vold/new/g` | Substitute only inside visual area (not full lines) |
| `:'<,'>normal @q` | Run macro on each selected line |
| `:'<,'>!sort` | Sort selected lines through external command |
| `:'<,'>s/^/# /` | Comment out selected lines |

```bash +exec +acquire_terminal
nvim demo-code.md
```

<!-- end_slide -->

# #9 Case Changes

> <span style="color: #00d7ff">WHAT:</span> Toggle, upper, or lowercase text with operators and visual mode
> <span style="color: #00d7ff">WHY:</span> Fix case without retyping — rename constants, normalize headings, toggle booleans

| Command | What it does |
|---------|--------------|
| `guu` / `gugu` | Lowercase entire line |
| `gUU` / `gUgU` | Uppercase entire line |
| `g~~` | Toggle case of entire line |
| `vEU` | Visually select word then uppercase |
| `Vu` | Select line in visual, lowercase |
| `VU` | Select line in visual, uppercase |
| `~` | Toggle case of character under cursor |

```bash +exec +acquire_terminal
nvim demo-prose.md
```

<!-- end_slide -->

# #10 Wrapping Selections

> <span style="color: #00d7ff">WHAT:</span> Visually select text, then wrap it in brackets, tags, or quotes
> <span style="color: #00d7ff">WHY:</span> Add surrounding delimiters without miscounting — see what you wrap before you wrap it

| Command | What it does |
|---------|--------------|
| `viwc"<C-R>""<Esc>` | Wrap word in double quotes |
| `V:s/.*/<p>&<\/p>/` | Wrap line in `<p>` tags |
| `:vmap sb "zdi<b><C-R>z</b><Esc>` | Map `sb` to wrap selection in `<b>` |
| `:vmap s" "zdi"<C-R>z"<Esc>` | Map `s"` to wrap selection in quotes |
| `vatJvitc` + new content | Collapse tag to one line, then change content |

```bash +exec +acquire_terminal
nvim demo-html.md
```

<!-- end_slide -->

# Recap

| # | Technique | One-liner |
|---|-----------|-----------|
| 1 | `iw` vs `aw` | Inner selects inside, around includes delimiters |
| 2 | `i{` / `i[` / `i(` | Block text objects for braces, brackets, parens |
| 3 | `it` / `at` | HTML tag text objects |
| 4 | `is` / `ip` | Sentence and paragraph objects |
| 5 | `<C-V>` | Visual block mode for column editing |
| 6 | `<C-V>` + motions | Block tricks: delete prefixes, append suffixes |
| 7 | `gv` / `o` | Reselect last visual, jump to other end |
| 8 | `:'<,'>s///` | Substitute within visual selection |
| 9 | `gu` / `gU` / `g~` | Case changes: lower, upper, toggle |
| 10 | Visual + wrap | Surround selections with tags or quotes |

<!-- end_slide -->

# That's All Folks!

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Thanks!" | figlet -f small -w 90
```
