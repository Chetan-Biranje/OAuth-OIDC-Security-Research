"""Offline lab: redirect_uri matching and what counts as evidence.

Educational example written with AI assistance. All hosts use the reserved
.invalid suffix. No real service is contacted.
"""
import unittest

REGISTERED = "https://client.invalid/callback"


def exact_match(registered, requested):
    """Safe pattern: simple string comparison, as RFC 9700 recommends."""
    return registered == requested


def prefix_match(registered, requested):
    """Unsafe pattern, kept only to show why it fails."""
    return requested.startswith(registered)


def evidence_level(observed):
    """Map what a tester actually observed to the claim it supports."""
    if observed.get("code_received_on_other_origin"):
        return "proven: authorization code reached an origin the client did not register"
    if observed.get("server_redirected_to_other_origin"):
        return "likely: redirect issued, delivery of the code not yet shown"
    if observed.get("login_form_rendered"):
        return "not enough: the form loading says nothing about where the code goes"
    return "no evidence"


class RedirectMatchingTests(unittest.TestCase):
    def test_exact_match_accepts_registered_uri(self):
        self.assertTrue(exact_match(REGISTERED, REGISTERED))

    def test_exact_match_rejects_lookalikes(self):
        lookalikes = [
            REGISTERED + "/extra",
            REGISTERED + "?next=https://evil.invalid",
            "https://client.invalid/callback/../admin",
            "https://client.invalid.evil.invalid/callback",
            "https://client.invalid@evil.invalid/callback",
            "http://client.invalid/callback",
            "HTTPS://CLIENT.INVALID/callback",
        ]
        for uri in lookalikes:
            with self.subTest(uri=uri):
                self.assertFalse(exact_match(REGISTERED, uri))

    def test_prefix_match_is_bypassable(self):
        base = "https://client.invalid"
        bypasses = [
            "https://client.invalid.evil.invalid/callback",
            "https://client.invalid@evil.invalid/callback",
        ]
        for uri in bypasses:
            with self.subTest(uri=uri):
                self.assertTrue(prefix_match(base, uri))
                self.assertFalse(exact_match(base, uri))


class EvidenceTests(unittest.TestCase):
    def test_form_rendering_is_not_a_finding(self):
        self.assertTrue(evidence_level({"login_form_rendered": True}).startswith("not enough"))

    def test_redirect_without_delivery_is_not_proven(self):
        self.assertTrue(evidence_level({"server_redirected_to_other_origin": True}).startswith("likely"))

    def test_code_on_other_origin_is_proven(self):
        self.assertTrue(evidence_level({"code_received_on_other_origin": True}).startswith("proven"))

    def test_nothing_observed(self):
        self.assertEqual(evidence_level({}), "no evidence")


if __name__ == "__main__":
    unittest.main()
