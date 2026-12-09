# 09 — Multicursor (Neovim 0.13) — Plan

Goal: a closing deck that comes *after* all existing decks and the weekly log.
Existing decks stay unchanged. First explain multicursor, then compare it to
the "Vim way" techniques already covered — only where they solve the same problem.

Status: blocked on Neovim 0.13 (installed: 0.12.7). Multicursor keymaps/commands
must be verified against `:help` in 0.13 before writing Part 1.

## Files

- `slides.md` — the deck
- `demo-multicursor.md` — Part 1 playground
- `demo-compare.md` — shared text for Part 2 (same task, both ways)

## Part 1 — Multicursor basics

1. Title slide (figlet banner)
2. Adding cursors — TODO(0.13): keymaps/commands
3. Acting on all cursors — TODO(0.13)
4. Exiting / managing cursors — TODO(0.13)
5. Demo: `nvim demo-multicursor.md`

## Part 2 — Multicursor vs. the Vim way

One slide per comparison: task, classic solution (with back-reference),
multicursor solution, one-line verdict.

| Task | Classic way | Covered in |
|------|-------------|------------|
| Rename a few occurrences | `*` then `cgn` + `.` | `07` #5 The Dot Command; weekly "Search as a motion" (backlog) |
| Edit a column / aligned lines | `Ctrl-v` … `I`/`A`, `g Ctrl-a` | `06` #5–#6 Visual Block; `00` #2 |
| Same edit on matching lines | `:g/pat/norm …` | `03` #6 `:g` with Normal Commands |
| Same edit on a selection | `:'<,'>norm …` | `07` #10 `:norm`; `00` #5 |
| Irregular multi-step edit | Macro (`qa…q`, `@a`) | `07` #1, #4 |
| Targeted substitution | `:s` with `\zs`/`\ze` | `01` #5; `02` #9 Substitute in Column |

Out of scope (multicursor doesn't replace them): registers, buffers/args,
folds, diff, quickfix, undo tree.

7. Recap: "when to reach for which"
8. That's All Folks!

## Ongoing

- When a new weekly slide overlaps with multicursor, add a row above and a
  comparison slide.
- Add `09-multicursor` to the deck index in `CLAUDE.md` once the deck exists.
