# zq Demo

Commands to demo:
- On `user`: `zq*` - just look at the cursors, then `Ctrl-L`
- On `user`: `zq*ciw` account `Esc` - rename every match
- In the paragraph: `vipzqw`, then `gUl` - capitalize every word
- On `role`: `Ctrl-v` `jj` `$` `zqw`, then `gUl` - capitalize only the last two columns

const user = getUser()
log(user)
if (user) save(user)

one two
three four

name   role   city
alice  dev    boston
bob    ops    paris

