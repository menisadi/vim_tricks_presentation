# vs. Visual Block Demo

Append `;` to each line:
- Classic: `Ctrl-v 2j $A;` `Esc`
- Multicursor: `Vjj` `Q` `A;` `Esc` (any visual mode works - `Q` only needs the lines)

Number the lines:
- Classic: `Ctrl-v 2j` `g Ctrl-a` (needs existing numbers)
- Multicursor: `vip` `Q` `0` `g Ctrl-a` (inserts them)

a = 1
bb = 22
ccc = 333

0. apples
0. bananas
0. cherries

. apples
. bananas
. cherries
