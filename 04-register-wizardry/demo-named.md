# Register Wizardry — Named Registers Demo

## Practice: Yank to named registers and collect text

### Database Configuration
host: db-primary.internal.corp
port: 5432
database: analytics_prod
user: svc_analytics
password: ••••••••

### Redis Configuration
host: cache-01.internal.corp
port: 6379
database: 0
timeout: 3000
max_connections: 50

### Elasticsearch Configuration
host: search-cluster.internal.corp
port: 9200
index: logs-2026.04
shards: 5
replicas: 1

---

## Exercise 1: Named registers
# Yank the DB host line into register a:     "ayy  (on the db host line)
# Yank the Redis host line into register b:  "byy  (on the redis host line)
# Now paste them elsewhere:                  "ap   "bp

## Exercise 2: Append with uppercase
# Yank the DB port into register c:   "cyy   (on port: 5432)
# APPEND Redis port to register c:    "Cyy   (on port: 6379)
# APPEND ES port to register c:       "Cyy   (on port: 9200)
# Now paste all three ports:           "cp

## Exercise 3: Numbered registers
# Delete several lines one at a time with dd
# Then use "1p to paste the most recent delete
# Press u to undo, then "2p for the one before that
# Or: "1p then press . to cycle through "2, "3, "4...

---

## Migration Checklist

- [ ] Export user table from PostgreSQL
- [ ] Transform JSON fields to new schema
- [ ] Import into new cluster
- [ ] Validate row counts match
- [ ] Update connection strings in vault
- [ ] Run integration test suite
- [ ] Switch DNS to new endpoint
- [ ] Monitor error rates for 30 minutes
- [ ] Decommission old cluster
