# Vim Tricks Presentation (Fork)

This presentation is a fork (a slightly modified version) of the presentation by
[Piotr1215](https://github.com/Piotr1215/youtube/blob/main/10-nvim-tricks/presentation.md).

## What changed

- Modified slide formatting and layout for presenterm (so it won't use `ccze`).
- Adjusted how some command examples are presented.
- Changed demo execution blocks.
- Switched the bonus demo setup to use a single Neovim session instead of tmux.

## Main presentation file

- `ten_nvim_tips.md`

## How to run

You need [presenterm](https://github.com/mfontanini/presenterm) installed. Run:

```sh
presenterm -xX ten_nvim_tips.md
```

Notes:
- To execute the `nvim` commands in the presentation, press `Ctrl-e`.
- Install `figlet` so the first and last slides render properly.
