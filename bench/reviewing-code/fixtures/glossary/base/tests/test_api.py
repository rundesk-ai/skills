import unittest

from glossary import api, store


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.conn = store.connect(":memory:")
        self.addCleanup(self.conn.close)
        with self.conn:
            self.conn.execute("INSERT INTO translators VALUES (1, 'ines'), (1, 'joao'), (2, 'mia'), (3, 'ines')")
            self.conn.execute("INSERT INTO categories VALUES (4, 1, 'Billing'), (5, 1, 'Menus'), (6, 3, 'Legal')")
            self.conn.execute("INSERT INTO terms VALUES (9, 1, 'invoice', 'fatura', 4), (10, 1, 'save', 'guardar', NULL)")

    def category(self, translator="ines", term_id=9):
        return api.get_term(self.conn, translator, term_id)[1]["category"]

    def test_get(self):
        self.assertEqual(self.category(), "Billing")
        self.assertEqual(self.category(term_id=10), "Uncategorized")

    def test_another_team_sees_nothing(self):
        self.assertEqual(api.get_term(self.conn, "mia", 9)[0], 404)
        self.assertEqual(api.list_terms(self.conn, "mia", 1)[0], 404)
        self.assertEqual(api.delete_category(self.conn, "mia", 4)[0], 404)

    def test_list_by_category(self):
        terms = api.list_terms(self.conn, "joao", 1)[1]["terms"]
        self.assertEqual([(t["category"], t["source"]) for t in terms],
                         [("Billing", "invoice"), ("Uncategorized", "save")])

    def test_delete_category_keeps_its_terms(self):
        self.assertEqual(api.delete_category(self.conn, "joao", 4), (204, {}))
        self.assertEqual(self.category(), "Uncategorized")
