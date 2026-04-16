# Configuration and Data Files

## Environment Config (key:value -> value:key)

DATABASE_URL:postgresql://localhost:5432/myapp
REDIS_URL:redis://localhost:6379/0
SECRET_KEY:a8f3b2c7d1e9f4a6
API_ENDPOINT:https://api.example.com/v2
LOG_LEVEL:debug
CACHE_TTL:3600
MAX_RETRIES:5
WORKER_COUNT:4

## CSV Employee Records (last,first -> first,last)

Doe,John,Engineering,Senior Developer
Smith,Jane,Marketing,Director
Garcia,Carlos,Engineering,Staff Engineer
Chen,Wei,Product,Product Manager
Patel,Priya,Design,UX Lead
Novak,Thomas,Engineering,Junior Developer
Kim,Soo-yeon,Data Science,ML Engineer
Okafor,Amara,Engineering,DevOps Lead

## Apache Log Entries (swap IP and timestamp)

192.168.1.45 [2025-03-15T08:23:17Z] GET /api/users 200
10.0.0.12 [2025-03-15T08:23:18Z] POST /api/auth/login 200
172.16.0.88 [2025-03-15T08:23:19Z] GET /api/products?page=2 200
192.168.1.45 [2025-03-15T08:23:20Z] DELETE /api/sessions/abc123 204
10.0.0.33 [2025-03-15T08:23:21Z] PUT /api/users/42/profile 400
172.16.0.88 [2025-03-15T08:23:22Z] GET /static/bundle.js 304

## INI-Style Config (swap key = value)

timeout = 30
max_pool_size = 25
debug_mode = false
log_rotation = weekly
backup_interval = 86400
compression = gzip
auth_provider = ldap
session_ttl = 1800

## Makefile-Style Assignments

CC = gcc
CFLAGS = -Wall -O2
LDFLAGS = -lm -lpthread
SRC_DIR = ./src
BUILD_DIR = ./build
PREFIX = /usr/local
