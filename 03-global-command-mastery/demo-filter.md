2024-03-15 08:01:12 [INFO]  Application starting up, loading configuration...
2024-03-15 08:01:13 [INFO]  Database connection pool initialized (max=20, idle=5)
2024-03-15 08:01:13 [DEBUG] Loading plugin: auth-middleware v2.4.1
2024-03-15 08:01:14 [INFO]  HTTP server listening on 0.0.0.0:8080
2024-03-15 08:01:14 [WARNING] TLS certificate expires in 12 days
2024-03-15 08:01:15 [INFO]  Worker pool started (threads=8)
2024-03-15 08:02:01 [INFO]  GET /api/v1/users 200 43ms
2024-03-15 08:02:01 [DEBUG] Cache hit for user_list (TTL: 300s)
2024-03-15 08:02:05 [INFO]  POST /api/v1/auth/login 200 127ms
2024-03-15 08:02:05 [DEBUG] JWT token issued for user_id=4421, expires=3600s
2024-03-15 08:02:18 [ERROR] Connection refused to redis-primary:6379 (attempt 1/3)
2024-03-15 08:02:19 [ERROR] Connection refused to redis-primary:6379 (attempt 2/3)
2024-03-15 08:02:20 [ERROR] Connection refused to redis-primary:6379 (attempt 3/3)
2024-03-15 08:02:20 [ERROR] Redis failover triggered — switching to redis-secondary:6379
2024-03-15 08:02:21 [WARNING] Cache invalidated — all sessions will re-authenticate
2024-03-15 08:02:21 [INFO]  Redis connection restored via secondary node
2024-03-15 08:02:30 [INFO]  GET /api/v1/orders?status=pending 200 89ms
2024-03-15 08:02:31 [INFO]  GET /api/v1/orders/7842 200 22ms
2024-03-15 08:02:45 [WARNING] Slow query detected: SELECT * FROM orders WHERE ... (1247ms)
2024-03-15 08:02:45 [DEBUG] Query plan: full table scan on orders (missing index on status)
2024-03-15 08:03:01 [INFO]  POST /api/v1/orders 201 312ms
2024-03-15 08:03:01 [INFO]  Order #7843 created for user_id=4421
2024-03-15 08:03:15 [ERROR] Unhandled exception in /api/v1/payments: NullPointerException
2024-03-15 08:03:15 [ERROR] Stack trace: PaymentService.process(PaymentService.java:142)
2024-03-15 08:03:15 [ERROR]   at OrderController.checkout(OrderController.java:87)
2024-03-15 08:03:15 [ERROR]   at RequestHandler.dispatch(RequestHandler.java:221)
2024-03-15 08:03:16 [WARNING] Payment processing degraded — falling back to sync mode
2024-03-15 08:03:30 [INFO]  GET /api/v1/products?category=electronics 200 67ms
2024-03-15 08:03:31 [DEBUG] Elasticsearch query took 45ms, 342 results
2024-03-15 08:04:00 [INFO]  Health check: all systems operational
2024-03-15 08:04:00 [INFO]  Memory usage: 1.2GB / 4.0GB (30%)
2024-03-15 08:04:00 [INFO]  Active connections: 147 / 1000
2024-03-15 08:04:01 [WARNING] Disk usage at 82% on /var/log — consider rotation
2024-03-15 08:04:15 [INFO]  DELETE /api/v1/sessions/expired 200 534ms
2024-03-15 08:04:15 [INFO]  Purged 2,847 expired sessions
2024-03-15 08:04:30 [ERROR] DNS resolution failed for analytics.external-svc.io
2024-03-15 08:04:30 [WARNING] Analytics event queue backing up (depth: 1,247)
2024-03-15 08:04:45 [INFO]  GET /api/v1/users/4421/profile 200 31ms
2024-03-15 08:05:00 [INFO]  Scheduled job: daily-report started
2024-03-15 08:05:12 [INFO]  Daily report generated: 1,247 orders, $89,421.50 revenue
2024-03-15 08:05:12 [INFO]  Report emailed to ops-team@company.com
