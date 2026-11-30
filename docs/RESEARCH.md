# OAuth and OIDC security: technical research notes

## Scope

Defensive review and authorized lab work only.

## Technical analysis and remediation

Use exact registered redirect matching, authorization code flow with PKCE, state and nonce checks where applicable, and an explicit signature algorithm allowlist. Treat candidate observations as hypotheses until proven.

## Evidence and verification

Historical notes record candidate observations about redirect validation, token algorithms, state and configuration exposure. Exploitability was not established; no live target details are included.

Future verification should preserve sanitized test cases, expected and observed results, environment versions and remediation checks. No new test execution is claimed in these notes.

## Reference

- https://www.rfc-editor.org/rfc/rfc9700
