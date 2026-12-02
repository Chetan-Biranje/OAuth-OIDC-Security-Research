"""New AI-assisted offline synthetic regression example; not recovered research evidence."""
import hmac
import unittest


def callback_allowed(registered_uri, requested_uri, expected_state, received_state, age_seconds):
    # Synthetic policy illustration, not a complete OAuth implementation.
    return (registered_uri == requested_uri and bool(expected_state)
            and isinstance(received_state, str)
            and hmac.compare_digest(expected_state, received_state)
            and 0 <= age_seconds <= 300)

class Tests(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(callback_allowed("https://client.invalid/callback","https://client.invalid/callback","abc","abc",10))
    def test_wrong_redirect(self):
        self.assertFalse(callback_allowed("https://client.invalid/callback","https://other.invalid/callback","abc","abc",10))
    def test_state_and_expiry(self):
        uri = "https://client.invalid/callback"
        for state, age in [("wrong",10),("abc",301),("abc",-1),("",10)]:
            self.assertFalse(callback_allowed(uri,uri,"abc",state,age))

if __name__ == "__main__":
    unittest.main()
