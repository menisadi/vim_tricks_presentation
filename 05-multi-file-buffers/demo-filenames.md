# Filename Modifiers Practice

Open this file in Vim and experiment with filename register expansions.

## Modifier reference

In command mode, `%` refers to the current file. Try these:

| Modifier | Meaning              | Example result                                      |
|----------|----------------------|-----------------------------------------------------|
| `%`      | Current filename     | demo-filenames.md                                   |
| `%:p`    | Full absolute path   | /Users/meni/Code/personal/vim_tricks/.../demo-filenames.md |
| `%:t`    | Tail (name only)     | demo-filenames.md                                   |
| `%:r`    | Root (no extension)  | demo-filenames                                      |
| `%:e`    | Extension only       | md                                                  |
| `%:h`    | Head (directory)     | .                                                   |
| `%:p:h`  | Full directory path  | /Users/meni/Code/personal/vim_tricks/...            |

## Exercise 1 -- Echo modifiers

Try each of these in command mode:

```
:echo expand('%')
:echo expand('%:p')
:echo expand('%:t')
:echo expand('%:r')
:echo expand('%:h')
```

## Exercise 2 -- Use in commands

Save a backup with a different extension:
```
:w %:r.bak
```

Open the directory containing this file:
```
:e %:h
```

## Exercise 3 -- gf (go to file)

Place your cursor on any path below and press `gf` to jump to it:

- demo-project/main.py
- demo-project/utils.py
- demo-project/config.py
- demo-buffers.md
- demo-sessions.md

Use `<C-^>` to jump back after visiting a file with `gf`.
