# Text Objects Practice

## Quoted Strings

The config says name="production-server" and env="staging" in the header.
She said "I can't believe it's not butter" and he replied "well, it is."
The path is '/usr/local/bin/python3' and the backup is "/var/backups/db.sql".
Error: "unexpected token 'EOF' at line 42" — see "docs/troubleshooting.md" for help.

## Parenthesized Expressions

The result is (x + y) * (z - w) and we need (a * (b + c)) for the denominator.
Call the function with calculate(sum(a, b), product(c, d)) to get the answer.
See the documentation (chapter 3, section 2 (paragraph 4)) for more details.
The formula is ((base_price * tax_rate) + shipping) * discount_factor.

## Bracketed Arrays

config = [1, 2, 3, 4, 5]
matrix = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
tags = ["python", "vim", "linux", "git", "docker"]
nested = [["alpha", "beta"], ["gamma", "delta"], ["epsilon", "zeta"]]
indices = [0, 2, 4, 6, 8, 10, 12, 14, 16]

## Braced Blocks

server {
    listen 80;
    server_name example.com;
    location / {
        proxy_pass http://localhost:3000;
        proxy_set_header Host $host;
    }
    location /api {
        proxy_pass http://localhost:8080;
        limit_req zone=api burst=20;
    }
}

user_settings = {
    "theme": "dark",
    "font_size": 14,
    "plugins": {
        "linter": true,
        "formatter": {
            "on_save": true,
            "style": "black"
        }
    }
}

## Mixed Nesting

The command `grep -r "pattern" (dir1 dir2)` searches [all files] in {both directories}.
Parse the expression: func("hello world", [1, 2, 3], {key: "value", count: (x+1)})
Template: <div class="container">[item.name] costs ("$" + item.price)</div>
SQL: SELECT * FROM users WHERE (age > 18 AND name IN ("Alice", "Bob", "Charlie"))
