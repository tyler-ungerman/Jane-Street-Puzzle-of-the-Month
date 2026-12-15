"""Reconstruct the diamonds from a small, curated vocabulary.

This is a refactoring of the November search, not a general word puzzle solver.
"""
import json
import re
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path

DATA = Path(__file__).parent / 'data'


def letters(word):
    return Counter(c for c in word.upper() if 'A' <= c <= 'Z')


def edits(block, word):
    given, target = letters(block), letters(word)
    return ''.join(sorted((given - target).elements())), ''.join(sorted((target - given).elements()))


def read_puzzle(path=DATA / 'problem.txt'):
    blocks, themes = [], []
    for line in path.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or re.fullmatch(r'\(\d+ \d+\)', line):
            continue
        if line == 'Ø' or re.fullmatch('[A-Z]+', line):
            blocks.append(line)
        else:
            themes.append(line)
    if len(blocks) != 76 or len(set(blocks)) != 76 or len(set(themes)) != 19 or len(themes) != 19:
        raise ValueError('Unexpected puzzle inventory')
    return blocks, themes


def candidates(blocks, vocabulary):
    """A diamond has two exact anagrams, one extra letter and one missing letter."""
    by_kind = defaultdict(list)
    for block, word in product(blocks, vocabulary):
        extra, missing = edits(block, word)
        kind = (len(extra), len(missing))
        if kind in ((0, 0), (1, 0), (0, 1)):
            by_kind[kind].append((block, word))
    for exact in combinations(by_kind[0, 0], 2):
        for extra, missing in product(by_kind[1, 0], by_kind[0, 1]):
            group = (extra, *exact, missing)
            if len({block for block, _ in group}) == len({word for _, word in group}) == 4:
                yield group


def maximum_cover(options):
    """Search compatible groups, branching on the most constrained theme first."""
    order = sorted(options, key=lambda theme: len(options[theme]))
    best, winners = 0, []

    def visit(index, used, chosen):
        nonlocal best, winners
        if len(chosen) + len(order) - index < best:
            return
        if index == len(order):
            if len(chosen) > best:
                best, winners = len(chosen), []
            if len(chosen) == best:
                winners.append(chosen.copy())
            return
        theme = order[index]
        for group in options[theme]:
            inventory = {block for block, _ in group}
            if inventory.isdisjoint(used):
                chosen[theme] = group
                visit(index + 1, used | inventory, chosen)
                del chosen[theme]
        visit(index + 1, used, chosen)

    visit(0, set(), {})
    return winners


def search():
    blocks, themes = read_puzzle()
    vocabulary = json.loads((DATA / 'themes.json').read_text())
    options = {theme: list(candidates(blocks, words)) for theme, _, words in vocabulary}
    if set(options) != set(themes):
        raise ValueError('Vocabulary does not match the puzzle')
    winners = maximum_cover(options)
    print(f'Maximum compatible diamonds: {len(winners[0])}/{len(themes)}')
    print(f'Maximum-cover assignments: {len(winners)}')
    for theme in themes:
        choices = {winner.get(theme) for winner in winners}
        if choices == {None}:
            continue
        if len(choices) == 1:
            group = choices.pop()
            print(theme, ', '.join(word for _, word in group))
        else:
            print(theme, f'{len(choices)} alternatives')
    return winners


if __name__ == '__main__':
    search()
