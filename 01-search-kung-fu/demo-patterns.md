# Patterns Demo — OR, AND, Zero-width, Backreferences, Very Magic

## OR/AND: /error\|warn/  /.*error\&.*server/
## Zero-width: /<\zs[^>]*\ze>/  /href="\zs[^"]*\ze"/
## Backrefs: /\(\w\+\) \1/
## Very magic: /\v(error|warn|fatal)/

### Application Log

2024-01-15 08:00:01 [INFO]  server=api-gateway pid=2241 msg="startup complete"
2024-01-15 08:00:03 [WARN]  server=api-gateway pid=2241 msg="TLS cert expires in 14 days"
2024-01-15 08:01:12 [ERROR] server=auth-svc pid=3307 msg="connection refused to db-primary"
2024-01-15 08:01:13 [ERROR] server=auth-svc pid=3307 msg="retry 1/3 for db-primary"
2024-01-15 08:01:15 [INFO]  server=auth-svc pid=3307 msg="connected to db-replica"
2024-01-15 08:02:44 [WARN]  server=billing pid=4102 msg="slow query detected (3200ms)"
2024-01-15 08:03:01 [ERROR] server=billing pid=4102 msg="payment gateway timeout"
2024-01-15 08:03:02 [FATAL] server=billing pid=4102 msg="circuit breaker open for payments"
2024-01-15 08:05:30 [INFO]  server=worker-01 pid=5580 msg="batch job completed: 4417 items"
2024-01-15 08:06:01 [WARN]  server=worker-01 pid=5580 msg="memory usage at 78%"
2024-01-15 08:10:00 [ERROR] server=api-gateway pid=2241 msg="upstream timeout from auth-svc"

### HTML Fragment

<a href="https://docs.example.com/api/v2" class="nav-link">API Docs</a>
<a href="https://status.example.com" class="nav-link active">Status</a>
<img src="/assets/logo.png" alt="Company Logo" width="120" height="40">
<link rel="stylesheet" href="/css/main.css" type="text/css">
<script src="/js/analytics.js" defer></script>
<meta name="description" content="Platform dashboard for monitoring">
<input type="text" name="username" placeholder="Enter username" value="">
<button class="btn btn-primary" data-action="submit">Save Changes</button>

### Repeated Words (for backreferences)

The the quick brown fox jumps over the lazy dog.
She said that that was not not what she meant.
It is is important to to proofread your your work carefully.
The server server responded with with a 502 error.
Please review the the configuration before before deploying.

### Mixed Patterns (for very magic mode)

email: ops-team@company.com, admin@company.com, fred@example.org
phone: (555) 123-4567, (555) 987-6543
dates: 2024-01-15, 2023-12-31, 2025-06-01
ips: 192.168.1.1, 10.0.0.254, 172.16.30.5
uuids: a3f4b21c-88ed-4702-bb10-2dee5517fa7f

### Exercises

1. /error\|warn/           -> highlights ERROR and WARN lines
2. /\v(error|warn|fatal)/  -> same but cleaner with very magic
3. /.*error\&.*server/     -> lines with BOTH error and server
4. /<\zs[^>]*\ze>/         -> match inside angle brackets (tag contents)
5. /href="\zs[^"]*\ze"/    -> match URLs inside href attributes
6. /\(\w\+\) \1/           -> find doubled words: "the the", "is is", etc.
7. /\v(\w+) \1/            -> same with very magic — much cleaner
8. /\v\w+\@\w+\.\w+/      -> match email addresses
