# Multi-line Search Demo

## Try: /begin\_.*end/  /open\_s*close/  /<div\_.\{-}<\/div>/

### HTML Template

<div class="card">
  <h2>Dashboard Overview</h2>
  <p>System metrics for the last 24 hours.</p>
</div>

<div class="alert alert-warning">
  <strong>Warning:</strong>
  Disk usage on node-07 has exceeded
  the configured threshold of 85%.
  Please investigate immediately.
</div>

<div class="footer">
  <span>Last updated: 2024-01-15</span>
</div>

### Python Functions

def begin_transaction(conn, isolation_level="READ COMMITTED"):
    cursor = conn.cursor()
    cursor.execute(f"SET TRANSACTION ISOLATION LEVEL {isolation_level}")
    cursor.execute("BEGIN")
    return cursor
    # end transaction is handled by context manager

def open_connection(host, port=5432):
    retries = 3
    while retries > 0:
        try:
            conn = psycopg2.connect(host=host, port=port)
            return conn
        except OperationalError:
            retries -= 1
            time.sleep(1)
    raise ConnectionError(f"Failed to connect to {host}:{port}")
    # close connection in finally block

def process_batch(items):
    results = []
    for item in items:
        begin = time.time()
        result = transform(item)
        end = time.time()
        results.append((result, end - begin))
    return results

### Config Block

[database]
begin_config = true
host = db-primary.internal
port = 5432
max_connections = 100
pool_size = 20
end_config = true

[cache]
begin_config = true
backend = redis
host = cache-01.internal
port = 6379
ttl = 3600
end_config = true

### Exercises

1. /begin\_.*end/     -> matches "begin" to "end" spanning newlines
2. /def\_s*open/      -> matches "def" followed by whitespace/newlines then "open"
3. /<div\_.\{-}<\/div>/ -> non-greedy match of div blocks
