# Buffer Navigation Practice

Open this file in Vim, then load the other demo files into buffers.

## Step 1 -- Load files into buffers

```
:e demo-sessions.md
:e demo-filenames.md
:e demo-project/main.py
:e demo-project/utils.py
```

## Step 2 -- List and navigate

- `:ls` to see all open buffers
- `:bn` / `:bp` to cycle through them
- `:b3` to jump to buffer number 3
- `:b main` to fuzzy-match the filename

## Step 3 -- Manage buffers

- `:bd` to close the current buffer
- `:bd 4` to close buffer number 4 by its number
- `:%bd` to close ALL buffers (nuclear option)
- `:b#` to toggle back to the previous buffer

## Things to notice

When you run `:ls` look at the flags:
- `%a` means current (active) buffer
- `#` means the alternate buffer (toggled with C-^)
- `+` means modified but not saved
- `h` means hidden (not displayed in any window)

## Related files to explore

- demo-project/main.py
- demo-project/utils.py
- demo-project/config.py
- demo-project/README.md
