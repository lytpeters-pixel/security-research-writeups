# Comparing API authorization denial evidence

## Question

How much evidence supports the claim that the API uses consistent responses for another user's record and an absent record?

## Method and observations

Inspect the two fixed denial cases from the synthetic WSGI application. Compare status, decoded response body and captured response headers. Both cases produced 404 with identical captured headers and the same generic error body. In the same evidence, the owner read succeeded. The positive control establishes that the referenced fixture record existed in this model.

[Captured API observations](../evidence/api-observations.json)

## Interpretation and next validation

Matching captured fields narrow the difference an API consumer can observe in this model. The evidence leaves timing, intermediary behavior, list endpoints under other roles, and asynchronous state outside scope. An authorized follow-up should verify that authorization decisions apply consistently across each supported operation and role. [OWASP API Security Top 10:2023](https://api-security.owasp.org/editions/2023/en/0x11-t10/)
