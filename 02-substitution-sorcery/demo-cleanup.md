# Server Configuration Notes   

## Database Settings   

host = 192.168.1.100   
port = 5432   
database = production_db   
username = app_service   
password = ********   

## Connection Pool   

max_connections = 50   
idle_timeout = 300   
retry_attempts = 3   



## Logging   



log_level = INFO   
log_format = json   
log_output = /var/log/app/server.log   



## Cache Settings



redis_host = 10.0.0.42   
redis_port = 6379
ttl = 3600	
max_memory = 256mb	



## Feature Flags



enable_new_ui = true	
enable_beta_api = false	
enable_dark_mode = true	
maintenance_mode = false	



## Deployment Notes

Last deployed: 2025-03-15   
Deployed by: jenkins-ci   
Build number: #4892   
Git hash: a3f7b2c   

## TODO

- [ ] Rotate credentials   
- [ ] Update SSL certs   
- [ ] Migrate to new DB cluster	
- [ ] Increase connection pool	
- [ ] Enable rate limiting   
