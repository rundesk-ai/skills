import unittest

from clubroll import newsletter


class GreetingTest(unittest.TestCase):
    def test_greets_by_name(self):
        self.assertEqual(newsletter.greeting({"name": "Wren Halloway"}), "Dear Wren Halloway,")

    def test_skips_members_off_the_newsletter(self):
        members = [
            {"name": "Wren Halloway", "email": "wren@example.com", "newsletter": True},
            {"name": "Tomas Brandt", "email": "tomas@example.com", "newsletter": False},
        ]
        self.assertEqual(newsletter.lines(members), ["wren@example.com\tDear Wren Halloway,"])


if __name__ == "__main__":
    unittest.main()
