# vs. Visual Block Demo

Append `;` - then delete the values:
- Classic: `Ctrl-v 2j $A;` `Esc`
- Multicursor: `Vjj` `Q` `A;` `Esc`
- With cursors: `Vjj` `Q` `f=lD`

Change the arguments (ragged lines):
- `vip` `Q` `f(ci(` `x` `Esc`

a = 1
bb = 22
ccc = 333

foo(a)
barbaz(x, y)
qux(1, 2, 3)
