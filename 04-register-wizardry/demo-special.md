# Register Wizardry — Special Registers Demo

## This file: demo-special.md
## Try "% to paste the filename, or <C-R>% in insert mode

---

## Current Task Log

2026-04-16  Refactored auth middleware — see commit a3f9c1d
2026-04-16  Fixed N+1 query in /api/users endpoint
2026-04-15  Added rate limiting to public API routes

### Notes
- The filename of this file is: ___________  (use "%p to fill in)
- The last command I ran was: ___________   (use ":p to fill in)
- The last thing I searched was: __________ (use "/p to fill in)

---

## Expression Register Exercises

### Calculator mode
# In insert mode, type <C-R>= then enter an expression:
#   <C-R>=128*1024<CR>        → inserts 131072
#   <C-R>=2**16<CR>           → inserts 65536
#   <C-R>=printf("0x%x",255)<CR>  → inserts 0xff

### Inline computations
Server memory: 64 GB
Per-container limit: _____ GB   (use <C-R>=64/12<CR> for 12 containers)
Cache allocation (25%): _____ GB  (use <C-R>=64*0.25<CR>)

### Dynamic content
Build timestamp: __________  (use <C-R>=strftime("%Y-%m-%d %H:%M")<CR>)
Working directory: _________  (use <C-R>=getcwd()<CR>)
Line count: ________  (use <C-R>=line('$')<CR>)
Current line: ________  (use <C-R>=line('.')<CR>)

---

## Useful Special Register Reference

| Register | Contains                    | Example               |
|----------|-----------------------------|-----------------------|
| `"%`     | Current filename            | `demo-special.md`     |
| `"#`     | Alternate filename          | (previous file)       |
| `":`     | Last Ex command             | `:%s/old/new/g`       |
| `"/`     | Last search pattern         | `\vfunction\(`        |
| `".`     | Last inserted text          | (whatever you typed)  |
| `"=`     | Expression result           | `5*5` → `25`          |

---

## Real-world scenario: Generating a report header

# 1. Search for something:  /api/users
# 2. Run a command:         :%s/TODO/DONE/g
# 3. Now open a blank line and build a report:
#    i
#    File: <C-R>%
#    Last search: <C-R>/
#    Last command: <C-R>:
#    Generated: <C-R>=strftime("%Y-%m-%d %H:%M:%S")<CR>
#    <Esc>
