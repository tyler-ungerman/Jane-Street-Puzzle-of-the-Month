"""Check the original partial reconstruction or the published completion."""
import argparse
import json
from collections import Counter

from solve import DATA, edits, read_puzzle


def verify(published=False):
    blocks, themes = read_puzzle()
    filename = 'published_diamonds.json' if published else 'original_diamonds.json'
    diamonds = json.loads((DATA / filename).read_text())
    used, extra_letters, missing_letters = [], [], []
    for index, theme in enumerate(themes):
        if theme not in diamonds:
            extra_letters.append('?')
            missing_letters.append('?')
            continue
        group = diamonds[theme]
        if set(group) != set('NESW'):
            raise ValueError(f'Wrong vertices: {theme}')
        differences = {direction: edits(*pair) for direction, pair in group.items()}
        extra, missing = differences['N']
        assert len(extra) == 1 and not missing, (theme, differences)
        # The original partial certificate did not resolve the star orientation.
        missing_direction = 'E' if index < 6 else 'W' if index < (11 if published else 12) else 'S'
        extra2, missing2 = differences[missing_direction]
        assert not extra2 and len(missing2) == 1, (theme, differences)
        assert all(differences[d] == ('', '') for d in 'ESW' if d != missing_direction)
        used.extend(block for block, _ in group.values())
        extra_letters.append(extra)
        missing_letters.append(missing2)
    assert not Counter(used) - Counter(blocks), 'Repeated or unknown clue'
    if published:
        assert Counter(used) == Counter(blocks)
    return len(diamonds), len(used), ''.join(extra_letters), ''.join(missing_letters)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--original', action='store_true', help='Check only the pre-release reconstruction')
    args = parser.parse_args()
    count, used, extra, missing = verify(published=not args.original)
    print(f'{count}/19 diamonds; {used}/76 clues')
    print('Extra:  ', extra)
    print('Missing:', missing)
    if not args.original:
        print('The published interpretation identifies Antwerpsche Diamantkring.')


if __name__ == '__main__':
    main()
