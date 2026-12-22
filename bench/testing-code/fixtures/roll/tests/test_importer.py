import unittest

from roll.importer import read_members


class ReadMembersTest(unittest.TestCase):
    def test_reads_a_member(self):
        members, problems = read_members("name,email,level\nAda Marsh,ada@example.com,adult\n")
        self.assertEqual(members, [{"name": "Ada Marsh", "email": "ada@example.com", "level": "adult"}])
        self.assertEqual(problems, [])
