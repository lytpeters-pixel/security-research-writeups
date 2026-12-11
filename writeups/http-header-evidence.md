# Interpreting browser-header hardening evidence

## Question

Which controls change between the baseline and hardened HTML fixtures, and which still require browser or deployment evidence?

## Method and observations

Compare the status of each rule across the saved baseline and hardened CLI outputs. The baseline has five absences and one inapplicable rule. Hardening produces three passes, two review items and one inapplicable rule.

- Framing moves to pass because the enforced policy contains a restrictive `frame-ancestors` directive. The separate CSP control stays under review because script and resource behavior were outside the sampled evidence.
- HSTS is inapplicable for both HTTP fixtures. Its omission says nothing about the site's HTTPS responses.
- Permissions-Policy moves from missing to review. Its presence warrants checking feature allowances against expected use.

[Baseline observation](../evidence/headers-baseline.json) · [Hardened observation](../evidence/headers-hardened.json)

## Interpretation and next validation

A raw count of configured headers would conflate reviewed controls with passing ones. The pair of captures demonstrates the effect of a controlled configuration change. To qualify a finding in an authorized deployment, record the route, response condition, application behavior and relevant browser context. Verify intended embedding with a browser and compare HTTPS captures separately. [OWASP HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
