import unittest

from solve import edits, candidates, maximum_cover, read_puzzle
from verify import verify


class PuzzleTests(unittest.TestCase):
    def test_inventory(self):
        blocks, themes = read_puzzle()
        self.assertEqual((len(blocks), len(themes)), (76, 19))

    def test_letter_edits(self):
        self.assertEqual(edits('EHNORT', 'NORTH'), ('E', ''))
        self.assertEqual(edits('AST', 'EAST'), ('', 'E'))
        self.assertEqual(edits('HOSTU', 'SOUTH'), ('', ''))
        self.assertEqual(edits('Ø', 'U'), ('', 'U'))

    def test_groups(self):
        groups = list(candidates(['EHNORT', 'AST', 'HOSTU', 'ESTW'], ['NORTH', 'EAST', 'SOUTH', 'WEST']))
        self.assertEqual(len(groups), 1)

    def test_cover_disallows_reuse(self):
        group = (('A', 'a'), ('B', 'b'), ('C', 'c'), ('D', 'd'))
        winners = maximum_cover({'one': [group], 'two': [group]})
        self.assertEqual([len(winner) for winner in winners], [1, 1])

    def test_original(self):
        self.assertEqual(verify(), (16, 64, '?EWESTROU?H?XCHANGE', '?EUVENGHE?T?RUSSELS'))

    def test_published(self):
        self.assertEqual(verify(published=True), (19, 76, 'NEWESTROUGHEXCHANGE', 'LEUVENGHENTBRUSSELS'))


if __name__ == '__main__':
    unittest.main()
