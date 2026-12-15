# 01 — Multicursor (Neovim 0.13) — Plan

Goal: a standalone deck on Neovim 0.13's built-in multicursor. Show what it
does well, then briefly place it next to the familiar Vim idioms people
already reach for. Keep the tone friendly - not a debate.

## Outline

1. Title
2. What is Multicursor?
3. #1 Placing Cursors: `Q` — `demo-place.md`
4. #2 Cursors from a Motion: `zq{motion}` — `demo-zq.md`
5. #3 Acting on Cursors + Follow Mode — `demo-follow.md`
6. #4 Managing Cursors — `demo-manage.md`
7. Every Cursor Finds Its Own Target (text objects on ragged lines) — `demo-semantic.md`
8. Per-Cursor Registers (collect / reuse yanks) — `demo-registers.md`
9. Cursors + Macros (+ atomic undo) — `demo-macro.md`
10. vs. `*` + `cgn` + `.` — `demo-vs-cgn.md`
11. vs. Visual Block — `demo-vs-block.md`
12. Recap: When to Reach for Which
13. That's All Folks!

## To verify in 0.13

- Per-cursor register behavior: how yanks are joined on exit, and that
  `p` at each cursor pastes that cursor's own yank (`:h multicursor`).
