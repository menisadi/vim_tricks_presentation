# Search in Range Demo

## Try: /\%>20l\%<30lgoat/  /\%>35l\%<45lerror/

### Infrastructure Inventory

hostname: web-01
  role: frontend
  region: us-east-1
  status: healthy
  uptime: 42 days

hostname: web-02
  role: frontend
  region: us-west-2
  status: healthy
  uptime: 38 days

hostname: db-primary
  role: database
  region: us-east-1
  status: error — replication lag detected
  uptime: 120 days
  note: the scapegoat for last week's outage

hostname: db-replica
  role: database
  region: us-west-2
  status: healthy
  uptime: 120 days
  note: goat herder Bob manages this node

hostname: cache-01
  role: cache
  region: us-east-1
  status: warning — memory at 91%
  uptime: 67 days

hostname: worker-01
  role: background
  region: us-east-1
  status: error — job queue stuck
  uptime: 14 days
  note: error started after deploy v2.4.1

hostname: worker-02
  role: background
  region: us-west-2
  status: healthy
  uptime: 14 days

hostname: monitor
  role: observability
  region: us-east-1
  status: healthy
  uptime: 200 days
  note: the GOAT of our infrastructure

hostname: lb-01
  role: load-balancer
  region: us-east-1
  status: healthy
  uptime: 365 days
  note: no errors in the last quarter

hostname: lb-02
  role: load-balancer
  region: us-west-2
  status: error — health check failing
  uptime: 90 days

### Exercises

1. /\%>20l\%<30lgoat/     -> finds "goat" only between lines 20-30
2. /\%>35l\%<45lerror/     -> finds "error" only in the worker section
3. /\%>1l\%<60lhealthy/    -> finds "healthy" across the whole inventory
4. /\%3lhostname/          -> matches "hostname" only on line 3
