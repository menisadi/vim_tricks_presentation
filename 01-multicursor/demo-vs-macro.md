# vs. Macro Demo

Turn `let` into `const` and add `;`:
- Classic: `qq0cwconst<Esc>A;<Esc>q`, then `j@q` `j@q`
- `u` until back, then
- Multicursor: `Vjj` `Q` `0cwconst` `Esc` `A;` `Esc`
- Both: record `q` on line 1, then `j` `Vj` `Q` `@q`

let a = foo()
let b = bar()
let c = baz()
