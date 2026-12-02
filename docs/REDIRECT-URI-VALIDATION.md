# redirect_uri validation: what to test and what to prove

Educational write-up. It describes a general class of issue and contains no real target, request or token.

## Why it matters

In the authorization code flow, the authorization server sends the user back to the client with a short-lived code in the URL. If the server accepts a `redirect_uri` that the client never registered, an attacker may be able to receive that code instead of the client.

The OAuth 2.0 Security Best Current Practice (RFC 9700) says authorization servers must compare redirect URIs by exact string match. The only common exception is the port of a loopback address used by native apps.

## Matching patterns

| Pattern | Example of what it wrongly accepts |
|---|---|
| Prefix match | `https://client.invalid.evil.invalid/cb` against the base `https://client.invalid` |
| Userinfo trick with a prefix check | `https://client.invalid@evil.invalid/cb` |
| Wildcard or regex without anchors | a registered domain used as a substring of another domain |
| Path not pinned | `/callback/../other` |

The lab in [`labs/test_redirect_uri_matching.py`](../labs/test_redirect_uri_matching.py) shows exact matching rejecting all of these, and prefix matching accepting two of them.

## What counts as evidence

A login form that loads when you send an unregistered `redirect_uri` is only a configuration observation. A triager will usually treat it as informational, because it does not show that anything reaches an attacker.

| What you observed | What you can claim |
|---|---|
| Login form renders | Nothing about impact yet |
| Server issues a redirect to the unregistered origin | A likely issue; delivery is not shown |
| The authorization code arrives on an origin you control (your own test client, your own account) | A demonstrated issue |

The `evidence_level` function in the lab encodes this table.

## Testing rules

- Test only programs whose policy allows it, and only with your own accounts.
- Use a callback host you control. Do not send codes of other users anywhere.
- Stop once you have shown the code reaching your own origin. Do not use the code.
- Keep the same discipline for `state`: show the missing check with your own session, not with a victim.

## Defensive checklist

- Register full redirect URIs and compare them exactly.
- Require `state` (or PKCE) and check it server side.
- Use PKCE for public clients.
- Reject requests that carry an unregistered `redirect_uri` before showing a login page.

## References

- RFC 6749, section 3.1.2 (redirection endpoint)
- RFC 9700, OAuth 2.0 Security Best Current Practice
