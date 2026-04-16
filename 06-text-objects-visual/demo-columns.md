# Column Editing Practice

## Server Inventory (try visual block to add/remove columns)

HOSTNAME        IP_ADDRESS       OS            CPU   RAM    STATUS
web-prod-01     192.168.1.10     Ubuntu 22.04  8     32GB   active
web-prod-02     192.168.1.11     Ubuntu 22.04  8     32GB   active
web-staging     192.168.1.20     Ubuntu 22.04  4     16GB   active
api-prod-01     192.168.1.30     Debian 12     16    64GB   active
api-prod-02     192.168.1.31     Debian 12     16    64GB   active
db-primary      192.168.1.50     Rocky 9       32    128GB  active
db-replica-01   192.168.1.51     Rocky 9       32    128GB  active
db-replica-02   192.168.1.52     Rocky 9       32    128GB  standby
cache-01        192.168.1.60     Alpine 3.18   4     32GB   active
cache-02        192.168.1.61     Alpine 3.18   4     32GB   active
monitor         192.168.1.70     Ubuntu 22.04  2     8GB    active
jump-host       192.168.1.1      Ubuntu 22.04  2     4GB    active

## CSV Data (try <C-V> to select and delete columns)

id,first_name,last_name,email,department,salary,start_date
1001,Alice,Johnson,alice.johnson@corp.com,Engineering,95000,2019-03-15
1002,Bob,Martinez,bob.martinez@corp.com,Marketing,72000,2020-07-01
1003,Carol,Williams,carol.williams@corp.com,Engineering,105000,2018-01-20
1004,David,Brown,david.brown@corp.com,Sales,68000,2021-09-12
1005,Eve,Taylor,eve.taylor@corp.com,Engineering,98000,2019-11-30
1006,Frank,Anderson,frank.anderson@corp.com,Marketing,75000,2020-02-14
1007,Grace,Thomas,grace.thomas@corp.com,Sales,71000,2021-04-22
1008,Henry,Jackson,henry.jackson@corp.com,Engineering,110000,2017-06-08
1009,Iris,White,iris.white@corp.com,Marketing,69000,2022-01-10
1010,Jack,Harris,jack.harris@corp.com,Sales,73000,2020-08-25

## Commented Code (try block delete to uncomment)

// const express = require('express');
// const app = express();
// const port = 3000;
//
// app.get('/', (req, res) => {
//     res.send('Hello World!');
// });
//
// app.get('/api/users', (req, res) => {
//     res.json({ users: [] });
// });
//
// app.listen(port, () => {
//     console.log(`Server running on port ${port}`);
// });

## Numbered List (try block insert to add/change prefixes)

  TODO: Refactor the authentication module
  TODO: Write unit tests for payment service
  TODO: Update API documentation
  TODO: Fix memory leak in websocket handler
  TODO: Migrate database to new schema
  TODO: Add rate limiting to public endpoints
  TODO: Set up CI/CD pipeline for staging
  TODO: Review pull request #247
  TODO: Deploy hotfix for login bug
  TODO: Schedule meeting with frontend team

## Alignment Practice (try block mode to fix alignment)

name:         Alice
age:    28
city:             San Francisco
occupation:  Software Engineer
hobby:                  Rock climbing
language:    Python
editor:              Neovim
os:       macOS
