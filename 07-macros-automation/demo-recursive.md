# Server Access Log — Reformat to CSV
#
# TASK: Use a recursive macro to convert every log line into CSV format:
#       timestamp,level,service,message
#
# The macro should:  0f[r,f]r,f:r,j   then call itself with @q
# Clear register first: qqqq   then: qQ0f[r,f]r,f:r,j@qq   then: @q

[2025-12-01 08:14:23] [INFO] [auth-service]: User login successful uid=4401
[2025-12-01 08:14:24] [DEBUG] [auth-service]: Session token generated ttl=3600
[2025-12-01 08:14:25] [INFO] [api-gateway]: GET /api/v2/users 200 12ms
[2025-12-01 08:14:25] [WARN] [rate-limiter]: Threshold 80% for client_id=cx-9920
[2025-12-01 08:14:26] [INFO] [api-gateway]: POST /api/v2/orders 201 45ms
[2025-12-01 08:14:27] [ERROR] [payment-svc]: Timeout connecting to stripe endpoint
[2025-12-01 08:14:27] [INFO] [auth-service]: User login successful uid=5512
[2025-12-01 08:14:28] [DEBUG] [cache-layer]: Cache miss key=product:8831
[2025-12-01 08:14:28] [INFO] [api-gateway]: GET /api/v2/products 200 8ms
[2025-12-01 08:14:29] [WARN] [db-pool]: Connection pool at 75% capacity
[2025-12-01 08:14:30] [INFO] [api-gateway]: DELETE /api/v2/sessions/4401 204 3ms
[2025-12-01 08:14:30] [INFO] [notification]: Email queued to=user4401@mail.com
[2025-12-01 08:14:31] [ERROR] [payment-svc]: Invalid currency code XXZ
[2025-12-01 08:14:31] [DEBUG] [cache-layer]: Cache hit key=user:5512 age=120s
[2025-12-01 08:14:32] [INFO] [api-gateway]: PUT /api/v2/users/5512 200 22ms
[2025-12-01 08:14:33] [INFO] [auth-service]: Password reset requested uid=3301
[2025-12-01 08:14:33] [WARN] [rate-limiter]: Threshold 90% for client_id=cx-8812
[2025-12-01 08:14:34] [INFO] [api-gateway]: GET /api/v2/inventory 200 15ms
[2025-12-01 08:14:34] [DEBUG] [search-idx]: Reindex started index=products
[2025-12-01 08:14:35] [INFO] [api-gateway]: POST /api/v2/webhooks 201 9ms
[2025-12-01 08:14:36] [ERROR] [db-pool]: Deadlock detected txn=0x7fa3b2c1
[2025-12-01 08:14:36] [INFO] [auth-service]: User logout uid=5512
[2025-12-01 08:14:37] [INFO] [api-gateway]: GET /api/v2/reports/daily 200 340ms
[2025-12-01 08:14:37] [WARN] [notification]: SMTP relay slow latency=2100ms
[2025-12-01 08:14:38] [INFO] [api-gateway]: PATCH /api/v2/config 200 5ms
[2025-12-01 08:14:38] [DEBUG] [cache-layer]: Cache eviction count=42 policy=LRU
[2025-12-01 08:14:39] [INFO] [api-gateway]: GET /api/v2/health 200 1ms
[2025-12-01 08:14:40] [INFO] [scheduler]: Cron job inventory-sync started
[2025-12-01 08:14:40] [ERROR] [payment-svc]: Duplicate transaction ref=TXN-99281
[2025-12-01 08:14:41] [INFO] [api-gateway]: POST /api/v2/users 201 33ms
[2025-12-01 08:14:41] [DEBUG] [auth-service]: MFA challenge issued uid=3301
[2025-12-01 08:14:42] [INFO] [api-gateway]: GET /api/v2/orders?status=pending 200 28ms
[2025-12-01 08:14:42] [WARN] [db-pool]: Slow query 1200ms table=order_items
[2025-12-01 08:14:43] [INFO] [notification]: SMS sent to=+1-555-0142
[2025-12-01 08:14:43] [INFO] [api-gateway]: GET /api/v2/analytics 200 190ms
[2025-12-01 08:14:44] [DEBUG] [search-idx]: Reindex completed docs=14320 elapsed=10s
[2025-12-01 08:14:44] [INFO] [scheduler]: Cron job inventory-sync completed
[2025-12-01 08:14:45] [ERROR] [api-gateway]: 502 Bad Gateway upstream=payment-svc
[2025-12-01 08:14:45] [INFO] [auth-service]: API key rotated client=cx-9920
[2025-12-01 08:14:46] [WARN] [rate-limiter]: Client cx-8812 throttled 429
[2025-12-01 08:14:46] [INFO] [api-gateway]: GET /api/v2/users/3301 200 6ms
[2025-12-01 08:14:47] [DEBUG] [cache-layer]: Cache warm-up started keys=2400
[2025-12-01 08:14:47] [INFO] [api-gateway]: POST /api/v2/payments 201 88ms
[2025-12-01 08:14:48] [INFO] [notification]: Push notification sent device=ios-a1b2c3
[2025-12-01 08:14:48] [WARN] [db-pool]: Connection pool at 90% capacity
[2025-12-01 08:14:49] [INFO] [api-gateway]: GET /api/v2/shipments 200 19ms
[2025-12-01 08:14:49] [ERROR] [notification]: FCM token expired device=android-x4y5z6
[2025-12-01 08:14:50] [INFO] [auth-service]: User login successful uid=7703
[2025-12-01 08:14:50] [INFO] [api-gateway]: GET /api/v2/dashboard 200 55ms
