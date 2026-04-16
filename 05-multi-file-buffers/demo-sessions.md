# Session Management Practice

Vim sessions let you save and restore your entire workspace:
open buffers, window layout, cursor positions, and more.

## Exercise 1 -- Create a session

1. Open several files:
   ```
   :e demo-buffers.md
   :e demo-project/main.py
   :vsp demo-project/utils.py
   :sp demo-project/config.py
   ```

2. Save the session:
   ```
   :mksession workspace.vim
   ```

3. Quit Vim:
   ```
   :qa
   ```

## Exercise 2 -- Restore a session

Reopen everything exactly as it was:

```bash
vim -S workspace.vim
```

Or from inside Vim:
```
:source workspace.vim
```

## Exercise 3 -- Update a session

After changing your layout (opening/closing splits, switching buffers),
overwrite the session file:

```
:mksession! workspace.vim
```

The `!` forces overwrite of the existing session file.

## Tips

- Session files are just Vimscript. You can read them with `:e workspace.vim`.
- Add `set sessionoptions-=options` to your vimrc to avoid saving stale settings.
- Some plugin managers (e.g. vim-obsession) automate session tracking.
