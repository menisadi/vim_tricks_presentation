# Search Offsets Demo

## Try: /joe/e  /joe/s-2  /joe/+3  /joe/b+2

### Server Access Log

[2024-01-15 08:23:11] joe.martinez logged in from 192.168.1.42
[2024-01-15 08:24:05] System check initiated by joe.martinez
[2024-01-15 08:25:30] joe uploaded report_q4.pdf to /shared/reports
[2024-01-15 08:27:44] Alert: disk usage at 89% on node-03
[2024-01-15 08:30:12] joe.martinez ran backup job #4417
[2024-01-15 08:31:58] Cron job completed: /etc/cron.d/cleanup
[2024-01-15 08:33:07] joe approved merge request !231 in project atlas
[2024-01-15 08:35:22] Deploy pipeline triggered by joe for staging-env
[2024-01-15 08:40:01] Health check passed: api-gateway (response 42ms)
[2024-01-15 08:42:19] joe.martinez updated DNS record for api.example.com
[2024-01-15 08:45:33] Certificate renewal scheduled for joe-dev.internal
[2024-01-15 08:50:00] joe rotated API keys for service account svc-billing

### Configuration Snippet

upstream backend_joe {
    server 10.0.1.10:8080 weight=5;
    server 10.0.1.11:8080 weight=3;
    server 10.0.1.12:8080 backup;
}

location /api/joe/v2 {
    proxy_pass http://backend_joe;
    proxy_set_header X-User joe;
    proxy_connect_timeout 30s;
}

### Exercises

1. /joe/e    -> cursor lands on the 'e' of joe. Try pressing `cw` to change next word.
2. /joe/s-2  -> cursor lands 2 chars before 'j'. Useful for grabbing context.
3. /joe/+3   -> cursor lands 3 lines below the match. Good for editing related config.
4. /joe/e+1  -> cursor one char past 'joe'. Ready to insert right after.
