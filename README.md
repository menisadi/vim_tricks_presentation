# Vim Tricks Presentations

A collection of [presenterm](https://github.com/mfontanini/presenterm) slide decks covering Vim/Neovim tips and tricks, each with interactive demo files.

## Decks

| # | Deck | Description |
|---|------|-------------|
| 00 | **Ten Neovim Tips** | 10 built-in Neovim features you're probably not using |
| 01 | [**Multicursor**](01-multicursor/) | Built-in multicursor editing in Neovim 0.13 |

Future topics are listed in [IDEAS.md](IDEAS.md).

## How to run

You need [presenterm](https://github.com/mfontanini/presenterm) and `figlet` installed. Deck 01 also needs Neovim 0.13 or later. Then `cd` into a deck folder and run:

```sh
cd 00-ten-nvim-tips
presenterm -xX slides.md
```

Press `Ctrl-e` to execute the interactive `nvim` demos within the presentation.

## Credits

- **Deck 00** is a fork of the presentation by [Piotr1215](https://github.com/Piotr1215/youtube/blob/main/10-nvim-tricks/presentation.md), with modified formatting for presenterm, adjusted examples, and a reworked bonus demo.
- **IDEAS.md** topics are drawn from the classic [Best of Vim Tips](https://www.ele.uri.edu/faculty/vetter/Other-stuff/vi/vimtips.html) page.
