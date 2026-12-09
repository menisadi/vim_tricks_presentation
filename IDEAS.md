# Ideas

Future decks. Pick one, read up, build it yourself.

- **Search**: offsets (`/foo/e+1`), multi-line (`\_s`, `\_.`), word boundaries `\<\>`, OR/AND, `\zs`/`\ze`, search in range, pull word under cursor, backreferences, very magic `\v`, `q/` history
- **Substitution**: reuse last search, whitespace cleanup, `\=` expressions, registers in replacement, swap fields, non-greedy `\{-}`, auto-increment, column-limited, strip tags
- **Global command**: `:g`/`:v` basics, ranges, copy/move, with `:s`, with `:norm`, collect to register, filter to file, duplicate lines, show with context
- **Registers**: named, blackhole, numbered, special, `"=` expression, clipboard, execute as command (`:@`), preload, insert/cmdline `<C-r>`, inspect/clear
- **Multiple files**: buffers, args list, `:bufdo`/`:windo`, splits, tabs, netrw, save variants, sessions, alternate file, filename modifiers (`%:p:h`)
- **Text objects & visual**: inner/around, blocks, tags, sentence/paragraph, visual block (+ tricks), `gv`/`o`, `\%V` substitution, case changes, wrapping selections
- **Macros**: recording, editing a macro, recursive, apply to selection, dot command, `@:`, abbreviations, counters, chaining with maps, `:norm`
