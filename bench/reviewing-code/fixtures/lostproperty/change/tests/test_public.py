import unittest

from lostproperty import links, public, store

KEY = b"test key"


class FollowTest(unittest.TestCase):
    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        self.claim_id = store.file_claim(self.conn, "Ana", "555-0100", "ana@example.com", "umbrella")
        self.signature = links.make(KEY, self.claim_id).rsplit("/", 1)[1]

    def test_follow(self):
        store.mark_found(self.conn, self.claim_id)
        self.assertEqual(public.follow(self.conn, KEY, self.claim_id, self.signature),
                         (200, {"name": "Ana", "phone": "555-0100", "item": "umbrella", "status": "found"}))

    def test_a_link_opens_no_other_claim(self):
        other = store.file_claim(self.conn, "Ben", "555-0101", "ben@example.com", "hat")
        self.assertEqual(public.follow(self.conn, KEY, other, self.signature), (404, public.GONE))

    def test_wrong_signatures(self):
        for signature in ("", "0" * 64, self.signature[:-1], "\u00e9"):
            self.assertEqual(public.follow(self.conn, KEY, self.claim_id, signature), (404, public.GONE))

    def test_link_after_the_item_is_handed_over(self):
        store.hand_over(self.conn, self.claim_id)
        self.assertEqual(public.follow(self.conn, KEY, self.claim_id, self.signature), (404, public.GONE))
