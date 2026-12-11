# What a small rate-limit test establishes

## Question

Can an in-process fixed-clock test support a claim about the rate limit applied to one API principal?

## Method and observation

The synthetic API fixture gave one test principal a budget of three requests per 30 seconds. Three authenticated requests returned ordinary control decisions. The next returned 429 with Retry-After. An independent principal still received the expected object-level decision. At the boundary the original principal could make a request again. A separate regression test checks that two ephemeral tokens for one principal share one budget. [Captured control results](../evidence/api-control-results.json)

## Interpretation

The statuses demonstrate the behavior of one in-process fixed-window implementation for tested cases. Counting invalid authenticated requests against a budget is deliberate here. Authentication failures and per-route budgets would require independent design decisions. A fixed window permits a burst across adjacent windows even if each window is within its limit.

For a deployment review, inspect the chosen principal key, shared state across workers, window boundary behavior, and failover policy. Record the expected concurrency and access scope before validating. The local fixture does not establish a distributed rate limit, resource consumption bound or production resilience. [OWASP API Security Top 10](https://api-security.owasp.org/editions/2023/en/0x11-t10/)
