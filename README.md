# Vim Tricks Presentations

A collection of [presenterm](https://github.com/mfontanini/presenterm) slide decks covering Vim/Neovim tips and tricks, each with interactive demo files.

## Decks

| # | Deck | Description |
|---|------|-------------|
| 00 | **Ten Neovim Tips** | 10 built-in Neovim features you're probably not using |
| 01 | **Search Kung Fu** | Search offsets, multi-line search, boundaries, `\zs`/`\ze`, very magic mode |
| 02 | **Substitution Sorcery** | Expression substitution, field swapping, auto-increment, non-greedy matching |
| 03 | **Global Command Mastery** | `:g`/`:v` with ranges, collecting to registers, filtering, structural transforms |
| 04 | **Register Wizardry** | Named, special, and expression registers; clipboard; executing registers as commands |
| 05 | **Multi-File & Buffers** | `:argdo`/`:bufdo`, splits, tabs, sessions, filename modifiers |
| 06 | **Text Objects & Visual** | Inner vs around, block mode, tag objects, case changes, visual substitution |
| 07 | **Macros & Automation** | Recording, recursive macros, dot command, abbreviations, `:norm` |

## How to run

You need [presenterm](https://github.com/mfontanini/presenterm) and `figlet` installed. Then `cd` into a deck folder and run:

```sh
cd 01-search-kung-fu
presenterm -xX slides.md
```

Press `Ctrl-e` to execute the interactive `nvim` demos within the presentation.

## Credits

- **Deck 00** is a fork of the presentation by [Piotr1215](https://github.com/Piotr1215/youtube/blob/main/10-nvim-tricks/presentation.md), with modified formatting for presenterm, adjusted examples, and a reworked bonus demo.
- **Decks 01-07** are based on tips from the classic [Best of Vim Tips](https://www.ele.uri.edu/faculty/vetter/Other-stuff/vi/vimtips.html) page by strstrstr/strstrstr, reorganized into themed presentations with interactive demos.
