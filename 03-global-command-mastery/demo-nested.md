# Application Configuration
# Last updated: 2024-03-15
# Environment: production

[database]
host = db-primary.internal.net
port = 5432
name = app_production
user = app_service
password = s3cur3_pr0d_pa55
max_connections = 50
pool_timeout = 30
ssl_mode = require
debug = false

[database.replica]
host = db-replica-01.internal.net
port = 5432
name = app_production
user = app_readonly
password = r3ad_0nly_pa55
max_connections = 100
pool_timeout = 15
ssl_mode = require
debug = false

[cache]
host = redis-cluster.internal.net
port = 6379
password = r3d1s_s3cr3t
db = 0
ttl = 3600
max_connections = 200
debug = false

[cache.sessions]
host = redis-sessions.internal.net
port = 6379
password = s3ss10n_s3cr3t
db = 1
ttl = 86400
max_connections = 50
debug = false

[api]
host = 0.0.0.0
port = 8080
workers = 8
timeout = 30
max_request_size = 10485760
cors_origins = https://app.company.com,https://admin.company.com
rate_limit = 100
debug = false

[api.internal]
host = 0.0.0.0
port = 9090
workers = 4
timeout = 60
rate_limit = 1000
debug = false

[logging]
level = WARNING
format = json
output = /var/log/app/production.log
max_size = 100MB
rotation = daily
debug = false

[monitoring]
enabled = true
endpoint = https://metrics.company.com/ingest
interval = 60
debug = false
api_key = m0n1t0r_k3y_pr0d

[feature_flags]
new_checkout = true
dark_mode = true
beta_search = false
experimental_api = false
debug = false
