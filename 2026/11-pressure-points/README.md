# Pressure Points — November 2026

**Answer: ANTWERPSCHE DIAMANTKRING**

Solved and submitted on 7 November 2026. Accepted by Jane Street.

[Original puzzle](https://www.janestreet.com/puzzles/pressure-points-index/) · [Official solution](https://www.janestreet.com/puzzles/pressure-points-solution/)

## Solution

The puzzle consists of 19 emojis and 76 entries, including an empty entry. Each emoji represents a theme containing four related words arranged at the points of a diamond.

Within each diamond:

- Two entries are exact anagrams.
- The north entry contains one additional letter.
- One other entry is missing a letter.

For example, the compass represents the four cardinal directions:

| Entry | Word | Difference |
|---|---|---|
| EHNORT | NORTH | Extra E |
| AST | EAST | Missing E |
| HOSTU | SOUTH | None |
| ESTW | WEST | None |

The important information is the difference in letter counts between the supplied entries and their corresponding words.

## Computational approach

I modelled the reconstruction as a constraint satisfaction problem. For each theme, candidate words are compared against the supplied entries using letter frequencies.

Compatible groups are formed according to the required anagram and letter-difference rules, ensuring that no entry is assigned to more than one diamond.

The completed arrangement accounts for all 76 entries across the 19 themes.

## Extraction

Reading the additional letters from the north entries in the supplied emoji order gives:

`NEWESTROUGHEXCHANGE`

Reading the missing letters gives:

`LEUVENGHENTBRUSSELS`

Leuven, Ghent and Brussels are three cities forming the Flemish Diamond. The fourth city is Antwerp.

Combining this geographical clue with the reference to the newest exchange for rough diamonds identifies the Antwerpsche Diamantkring.

The name also satisfies the required answer lengths of (11, 12).

**ANTWERPSCHE DIAMANTKRING**

## Verification

The accompanying code verifies the complete reconstruction:

- All 19 diamonds.
- All 76 source entries, without duplication.
- The required letter differences within each diamond.
- Both extracted messages.

The implementation is a cleaned-up reconstruction of my original investigation, checked against the published solution.

## Running the code

Python 3.10 or later. No external dependencies required.

```sh
python3 solve.py
python3 verify.py
python3 -m unittest -v
```

The `data/` directory contains the original puzzle transcription, candidate vocabulary and solution certificates.