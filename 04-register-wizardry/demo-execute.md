# Register Wizardry — Execute Register Demo

## Lines below ARE Vim commands — yank one and execute it with @

:set number relativenumber
:set cursorline cursorcolumn
:syntax on
:set tabstop=4 shiftwidth=4 expandtab
:set ignorecase smartcase
:set hlsearch incsearch
:%s/foo/bar/g
:g/^$/d
:sort u
:%!python3 -m json.tool

---

## Exercise 1: Execute a single line
# Position cursor on `:set number relativenumber`
# Type:  "ayy@a
# Line numbers should appear!

## Exercise 2: Execute with unnamed register
# Position cursor on `:set cursorline cursorcolumn`
# Type:  yy@"
# Cursorline and cursorcolumn should activate!

## Exercise 3: Preload and execute
# Run this on the command line:
#   :let @s=":%!sort -u\n"
# Then go to the Unsorted Data section below and type:  @s
# The lines will be sorted and deduplicated

## Exercise 4: Store a substitution template
# Run:  :let @r=":.,+5s/old/new/gc\n"
# Position on a line, then:  @r
# It will prompt you to replace "old" with "new" in the next 6 lines

---

## Unsorted Data (for Exercise 3)

cherry
apple
banana
apple
date
banana
fig
cherry
elderberry
date
apple

---

## Build-a-Macro on the Fly

# Sometimes you want a quick macro without recording one.
# Write the keystrokes as text, yank into a register, execute:

# This line comments out the current line and moves down:
I// ^[j

# To use it:
# 1. Yank that line:  "myy
# 2. But we need the raw text, so instead:
#    :let @m="I// \<Esc>j"
# 3. Now 5@m will comment out 5 lines

---

## Vim Configuration Snippets (yank and execute what you need)

:set foldmethod=indent foldlevel=99
:set colorcolumn=80,120
:set list listchars=tab:→\ ,trail:·,extends:»,precedes:«
:set spell spelllang=en_us
:highlight ExtraWhitespace ctermbg=red guibg=red
:match ExtraWhitespace /\s\+$/
:nnoremap <leader>w :w<CR>
:vnoremap < <gv
:vnoremap > >gv
