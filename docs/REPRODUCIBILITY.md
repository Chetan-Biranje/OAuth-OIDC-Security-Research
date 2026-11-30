# Research protocol: OAuth OIDC Security Research

Status: planned reproducibility work; AI-assisted protocol, not historical evidence or a completed experiment.

## Research question
Does a mock authorization server enforce registered redirects, state binding and token validation?

## Method and scope
Use an offline test fixture with invented clients. Test exact redirect matching, state expiry and rejection of unsupported algorithms.
Only owned or explicitly authorized environments. Default to offline fixtures; never use production credentials or third-party private data.

## Required evidence
Positive and negative test results; no real tokens or live provider requests.
Record tool versions, date, environment, expected and actual results, limitations and independent retest status. Keep confidential evidence outside the public repository.

## Acceptance criteria
- Positive and negative controls are documented.
- A second run reproduces the result.
- Remediation has a corresponding regression test.
- Unverified hypotheses are labeled as such; no CVE, bounty or impact claim without evidence and authorization.

## Reference to consult
RFC 9700; OpenID Connect Core. Reference listed for further reading, not a claim of completed review.

## Publication checklist
- [ ] Recover original material and confirm rights to publish.
- [ ] Implement or recover a synthetic lab.
- [ ] Execute and record tests.
- [ ] Review secrets, identifiers and disclosure permissions.
- [ ] Publish reviewed results and limitations.
