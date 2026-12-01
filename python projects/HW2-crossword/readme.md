# Crossword Solver

Artificial Intelligence, Fall 2026 · Homework 2, Problem 4

**Instructor** Maryam Abdolali  
**Team** Mohammad Sina Ranjbarzadeh, Parsa Mortezaei, and Seyed Ali Miri

## Run

Unzip the project and run the following command from the folder containing
`solver.py`. The solver uses only the Python 3 standard library.

```sh
python3 solver.py data/structure0.txt data/words0.txt
```

The first input uses `_` for open cells and `#` for blocks. Short rows
are padded with blocks. The second input contains one word per line. The
solver trims whitespace, skips blank lines, and converts words to uppercase
before removing duplicates.

## Algorithm

The solver scans the grid from top to bottom and left to right. At each
cell, it finds any across slot and then any down slot that starts there.
Each slot stores its starting row and column, direction, and ordered list
of cells. The number of cells gives the slot's length. All indices start
at zero. A shared cell gives the two letter indices of a crossing.

Each slot has a fixed, alphabetically ordered domain of vocabulary words
with the matching length. The recursive search fills slots in scan order.
It checks each candidate's length, whether the word is already in use, and
whether its crossing letters agree with the words assigned earlier. A
consistent word goes into the assignment list and the set of used words.
If the recursive call fails, the solver removes it from both and tries the
next candidate.

The search stops at the first full assignment. If it runs out of
candidates at the first slot, it prints `No solution`. An open cell
outside every slot stays as `_`. The reported time covers the recursive
search. The candidate count includes every word tried, even candidates
rejected by the consistency check.

## Tests

Run all five cases from the project folder.

```sh
python3 solver.py data/structure0.txt data/words0.txt
python3 solver.py data/structure1.txt data/words1.txt
python3 solver.py data/structure2.txt data/words2.txt
python3 solver.py data/structure3.txt data/words3.txt
python3 solver.py data/structure4.txt data/words4.txt
```

| Case | Expected status | Candidate assignments |
| --- | --- | ---: |
| 0, supplied | Solved | 11 |
| 1, supplied | Solved | 76 |
| 2, supplied | Solved | 3932 |
| 3, ragged grid with backtracking | Solved | 8 |
| 4, two separate slots with one usable word | No solution | 2 |

See `report.pdf` for the measured search times, completed grids, and a
failed branch from case 3.
