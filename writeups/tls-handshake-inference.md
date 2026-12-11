# What a verified TLS handshake establishes

## Question

Does a successful local handshake establish the TLS policy on the listener?

## Method and observations

Read the captured output of the one-connection TLS lab. The connection used the synthetic trust material and verified the name localhost. The recorded result was TLS 1.2 with ECDHE-RSA-CHACHA20-POLY1305 on LibreSSL 2.8.3. The certificate had 44 whole days left under the lab clock.

[Captured handshake](../evidence/tls-handshake.json)

## Interpretation and next validation

One negotiation establishes a usable combination for that client and endpoint at that time. The result is compatible with more than one server policy. The client build did not support TLS 1.3, and the result does not identify the minimum version or all acceptable server ciphers. Trust was scoped to the generated certificate. In an authorized review, reconcile observations with listener configuration, termination inventory and representative client capabilities. Use separate evidence for renewal practices and trust paths. [IETF RFC 9325](https://www.rfc-editor.org/rfc/rfc9325)
