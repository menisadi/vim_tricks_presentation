# Register Wizardry — Clipboard Demo

## Section 1: API Response (yank this to clipboard for use in another app)

```json
{
  "status": 200,
  "data": {
    "users": [
      {"id": 1, "name": "Alice Chen", "role": "admin", "active": true},
      {"id": 2, "name": "Bob Martinez", "role": "editor", "active": true},
      {"id": 3, "name": "Carol Singh", "role": "viewer", "active": false},
      {"id": 4, "name": "Dan Kowalski", "role": "editor", "active": true}
    ],
    "total": 4,
    "page": 1
  }
}
```

---

## Section 2: Environment Variables (copy to .env file)

export DATABASE_URL="postgres://app:secret@db.internal:5432/myapp"
export REDIS_URL="redis://cache.internal:6379/0"
export JWT_SECRET="change-me-in-production"
export LOG_LEVEL="info"
export MAX_WORKERS=8
export ALLOWED_ORIGINS="https://app.example.com,https://staging.example.com"

---

## Section 3: SQL Queries (copy to your database client)

SELECT u.name, u.email, COUNT(o.id) as order_count
FROM users u
LEFT JOIN orders o ON o.user_id = u.id
WHERE u.created_at > '2026-01-01'
GROUP BY u.name, u.email
HAVING COUNT(o.id) > 5
ORDER BY order_count DESC
LIMIT 20;

---

## Section 4: Nginx Config Snippet

```nginx
upstream api_backend {
    least_conn;
    server 10.0.1.10:8080 weight=5;
    server 10.0.1.11:8080 weight=3;
    server 10.0.1.12:8080 backup;
}

server {
    listen 443 ssl http2;
    server_name api.example.com;

    ssl_certificate     /etc/ssl/certs/api.example.com.pem;
    ssl_certificate_key /etc/ssl/private/api.example.com.key;

    location /api/ {
        proxy_pass http://api_backend;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

---

## Exercises

### 1. Yank to system clipboard
# Select the JSON block, then:  "+y
# Now paste it in your browser, terminal, or another editor

### 2. Yank entire file to clipboard
# :%y+   (yanks every line to the + register)

### 3. Copy a named register to clipboard
# First yank the SQL query into register q:
#   Go to the SELECT line, V select the query, "qy
# Then copy it to clipboard:
#   :let @+=@q

### 4. Paste from system clipboard
# Copy some text from another application
# Then in Vim:  "+p   (or "*p on macOS)

### 5. Register transfer
# Yank the env vars into register e:  (select them, "ey)
# Yank the nginx config into register n:  (select it, "ny)
# Combine both into clipboard:
#   :let @+= @e . "\n---\n" . @n
