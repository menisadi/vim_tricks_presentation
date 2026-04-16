# Word Boundaries Demo

## Try: /\<fred\>/  /\<\d\d\d\d\>/  *  #

### Employee Directory

fred.johnson@company.com    | Engineer    | ID: 4821  | Joined: 2019
alfred.stone@company.com    | Designer    | ID: 38    | Joined: 2021
frederick.wu@company.com    | Manager     | ID: 551   | Joined: 2018
fred.garcia@company.com     | DevOps      | ID: 7734  | Joined: 2020
wilfred.chen@company.com    | Analyst     | ID: 12    | Joined: 2022
fred.nakamura@company.com   | SRE         | ID: 9001  | Joined: 2023

### Git Log

a3f4b21 fred: fix null pointer in auth middleware
c88ed02 alfred: update design tokens for dark mode
19bca47 frederick: refactor team permissions model
bb102de fred: add rate limiting to /api/v2 endpoints
e5517fa wilfred: migrate analytics to ClickHouse
7f3d890 fred: bump dependency versions for Q1 audit

### Metrics Report

Requests per second: 4521
Error count (5xx): 47
P99 latency (ms): 312
Active sessions: 8844
Cache hit ratio: 0.94
Uptime (seconds): 1728000
Port: 8080
Year: 2024
Build: 20240115
Ticket: PROJ-4417

### Source Code

function fredricksonSort(arr) {
    // Alfred's algorithm adapted by fred
    let fred_count = 0;
    for (let i = 0; i < arr.length; i++) {
        if (arr[i].name === "fred") {
            fred_count++;
        }
    }
    return arr.sort((a, b) => a.fred_score - b.fred_score);
}

const alfred_mode = process.env.ALFRED_MODE || "default";
const fred = getUserByName("fred");
const frederick = getUserByName("frederick");

### Exercises

1. /\<fred\>/        -> matches only "fred", not alfred/frederick/wilfred
2. /\<\d\d\d\d\>/   -> matches exactly 4-digit numbers: 4821, 7734, 9001, 8844, 8080, 2024
3. *  on "fred"      -> same as \<fred\> — whole word under cursor
4. g* on "fred"      -> matches fred inside alfred, frederick too
5. /\<fred\w*\>/     -> matches fred, frederick, fredricksonSort, fred_count, fred_score
