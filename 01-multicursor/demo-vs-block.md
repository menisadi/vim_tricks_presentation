# vs. Visual Block Demo

Append `;` to each line:
- Classic: `Ctrl-v 2j $A;` `Esc`
- Multicursor: `Vjj` `Q` `A;` `Esc` (any visual mode works - `Q` only needs the lines)

Change the arguments (ragged lines):
- `vip` `Q` `f(ci(` `x` `Esc`

a = 1
bb = 22
ccc = 333

foo(a)
barbaz(x, y)
qux(1, 2, 3)
