# Multi-File Vim

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Multi-File Vim" | figlet -f small -w 90
```

<!-- end_slide -->

# #1 Buffer Navigation

> <span style="color: #00d7ff">WHAT:</span> List, switch, and manage open file buffers
> <span style="color: #00d7ff">WHY:</span> Buffers are Vim's native way to work with multiple files — faster than reopening

| Command | What it does |
|---------|--------------|
| `:ls` | List all open buffers with flags |
| `:bn` / `:bp` | Next / previous buffer |
| `:b3` | Jump to buffer number 3 |
| `:b main` | Fuzzy-match buffer by filename |
| `:bd` | Delete (close) current buffer |

```bash +exec +acquire_terminal
nvim demo-buffers.md
```

<!-- end_slide -->

# #2 Args List

> <span style="color: #00d7ff">WHAT:</span> Load a set of files and run commands across all of them
> <span style="color: #00d7ff">WHY:</span> Batch rename variables, fix imports, or reformat across an entire project

| Command | What it does |
|---------|--------------|
| `:args demo-project/*.py` | Load all Python files into the args list |
| `:args` | Show the current args list |
| `:argdo %s/data_pipeline/etl_engine/ge` | Rename module across all args |
| `:argdo exe '%!sort' \| w!` | Sort every file and force-save |
| `:argdo update` | Save only modified arg files |

```bash +exec +acquire_terminal
nvim demo-project/main.py
```

<!-- end_slide -->

# #3 Bufdo and Windo

> <span style="color: #00d7ff">WHAT:</span> Execute a command in every buffer or every visible window
> <span style="color: #00d7ff">WHY:</span> Apply the same fix everywhere without switching buffers manually

| Command | What it does |
|---------|--------------|
| `:bufdo %s/data_pipeline/etl_engine/ge` | Substitute in all buffers |
| `:bufdo update` | Save all modified buffers |
| `:windo %s/foo/bar/ge` | Substitute in all visible windows |
| `:windo set number` | Turn on line numbers in every window |
| `:tabdo windo set wrap` | Set wrap in every window of every tab |

```bash +exec +acquire_terminal
nvim demo-project/main.py
```

<!-- end_slide -->

# #4 Splits

> <span style="color: #00d7ff">WHAT:</span> View multiple files side by side in split windows
> <span style="color: #00d7ff">WHY:</span> Compare code, reference docs while editing, keep context visible

| Command | What it does |
|---------|--------------|
| `:sp file` | Horizontal split with file |
| `:vsp file` | Vertical split with file |
| `<C-W>h/j/k/l` | Navigate between splits |
| `<C-W>=` | Equalize split sizes |
| `:sball` | Open a split for every buffer |
| `<C-W>o` | Close all splits except current |

```bash +exec +acquire_terminal
nvim demo-project/main.py
```

<!-- end_slide -->

# #5 Tabs

> <span style="color: #00d7ff">WHAT:</span> Organize groups of splits into tab pages
> <span style="color: #00d7ff">WHY:</span> Keep separate contexts (e.g., src vs tests) one keystroke apart

| Command | What it does |
|---------|--------------|
| `:tabe file` | Open file in a new tab |
| `:tab ball` | Open a tab for every buffer |
| `gt` / `gT` | Next / previous tab |
| `:tabclose` | Close current tab |
| `vim -p file1 file2` | Open files in tabs from shell |
| `:tabmove 0` | Move current tab to first position |

```bash +exec +acquire_terminal
nvim demo-project/main.py
```

<!-- end_slide -->

# #6 File Explorer

> <span style="color: #00d7ff">WHAT:</span> Browse and open files using Vim's built-in netrw explorer
> <span style="color: #00d7ff">WHY:</span> Navigate a project tree without leaving Vim or installing plugins

| Command | What it does |
|---------|--------------|
| `:Explore` | Open explorer in current window |
| `:Sexplore` | Open explorer in a horizontal split |
| `:Vexplore` | Open explorer in a vertical split |
| `:e .` | Open the current directory |
| `:e %:h` | Open the directory of the current file |

```bash +exec +acquire_terminal
nvim demo-project/main.py
```

<!-- end_slide -->

# #7 Save Variants

> <span style="color: #00d7ff">WHAT:</span> Save files under different names, extensions, or with elevated privileges
> <span style="color: #00d7ff">WHY:</span> Create backups, rename on the fly, or rescue a read-only edit

| Command | What it does |
|---------|--------------|
| `:sav newname.py` | Save-as and switch to the new file |
| `:w newname.py` | Write a copy but stay on original |
| `:w !sudo tee %` | Save as root when you forgot `sudo` |
| `:w %:r.bak` | Save with a different extension |
| `:w >>append.log` | Append buffer to an existing file |

```bash +exec +acquire_terminal
nvim demo-project/config.py
```

<!-- end_slide -->

# #8 Sessions

> <span style="color: #00d7ff">WHAT:</span> Save and restore your full Vim workspace — buffers, splits, cursor positions
> <span style="color: #00d7ff">WHY:</span> Pick up exactly where you left off, even across reboots

| Command | What it does |
|---------|--------------|
| `:mksession` | Save session to `Session.vim` |
| `:mksession! project.vim` | Save (overwrite) to a named file |
| `vim -S Session.vim` | Restore session from shell |
| `:source project.vim` | Restore session from inside Vim |
| `:set sessionoptions-=options` | Exclude stale options from session |

```bash +exec +acquire_terminal
nvim demo-sessions.md
```

<!-- end_slide -->

# #9 Alternate File

> <span style="color: #00d7ff">WHAT:</span> Toggle between the current and previous file instantly
> <span style="color: #00d7ff">WHY:</span> Bounce between header/source, test/implementation, or any two files

| Command | What it does |
|---------|--------------|
| `<C-^>` | Toggle to the alternate (last) file |
| `:e #` | Same as `<C-^>` but as a command |
| `:set hidden` | Allow switching with unsaved changes |
| `:b#` | Switch to alternate via buffer command |
| `3<C-^>` | Jump to buffer number 3 directly |

```bash +exec +acquire_terminal
nvim demo-buffers.md
```

<!-- end_slide -->

# #10 Filename Modifiers

> <span style="color: #00d7ff">WHAT:</span> Expand the current filename into path components on the command line
> <span style="color: #00d7ff">WHY:</span> Build commands from the current file without typing full paths

| Command | What it does |
|---------|--------------|
| `%:p` | Full absolute path |
| `%:t` | Tail — filename only |
| `%:r` | Root — filename without extension |
| `%:e` | Extension only |
| `%:h` | Head — directory containing the file |
| `%:p:h` | Full path of the parent directory |

```bash +exec +acquire_terminal
nvim demo-filenames.md
```

<!-- end_slide -->

# Recap

| # | Technique | One-liner |
|---|-----------|-----------|
| 1 | `:ls` / `:bn` / `:bp` | List and navigate open buffers |
| 2 | `:args` + `:argdo` | Load files and batch-operate on all of them |
| 3 | `:bufdo` / `:windo` | Run a command across buffers or windows |
| 4 | `:sp` / `:vsp` | Side-by-side editing in split windows |
| 5 | `:tabe` / `gt` / `gT` | Organize workspaces with tab pages |
| 6 | `:Explore` / `:e .` | Browse the file tree without plugins |
| 7 | `:sav` / `:w %:r.bak` | Save-as, backup, and sudo-write |
| 8 | `:mksession` | Save and restore your entire workspace |
| 9 | `<C-^>` / `:e #` | Instantly toggle between two files |
| 10 | `%:p` / `%:t` / `%:r` | Expand filename parts on the command line |

<!-- end_slide -->

# That's All Folks!

<!-- new_lines: 3 -->

```bash +exec_replace
echo "Thanks!" | figlet -f small -w 90
```
