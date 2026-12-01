import argparse
import sys
from pathlib import Path
from time import perf_counter


def find_slots(grid):
    rows, cols = len(grid), len(grid[0]) if grid else 0

    def is_open(row, col):
        return 0 <= row < rows and 0 <= col < cols and grid[row][col] == "_"

    slots = []
    for row in range(rows):
        for col in range(cols):
            if not is_open(row, col):
                continue
            for direction, dr, dc in (("across", 0, 1), ("down", 1, 0)):
                if is_open(row - dr, col - dc):
                    continue
                cells = []
                r, c = row, col
                while is_open(r, c):
                    cells.append((r, c))
                    r, c = r + dr, c + dc
                if len(cells) >= 2:
                    slots.append((row, col, direction, cells))
    return slots


def find_crossings(slots):
    seen = {}
    crossings = [[] for _ in slots]
    for slot, (_, _, _, cells) in enumerate(slots):
        for index, cell in enumerate(cells):
            if cell in seen:
                other, other_index = seen[cell]
                crossings[slot].append((other, index, other_index))
            else:
                seen[cell] = (slot, index)
    return crossings


def solve(slots, words):
    lengths = [len(cells) for _, _, _, cells in slots]
    words = sorted(words)
    domains = [[word for word in words if len(word) == length] for length in lengths]
    crossings = find_crossings(slots)
    assignment = []
    used = set()
    attempts = 0

    def consistent(slot, word):
        if len(word) != lengths[slot] or word in used:
            return False
        return all(word[i] == assignment[other][j] for other, i, j in crossings[slot])

    def search():
        nonlocal attempts
        slot = len(assignment)
        if slot == len(slots):
            return True

        for word in domains[slot]:
            attempts += 1
            if consistent(slot, word):
                assignment.append(word)
                used.add(word)
                if search():
                    return True
                used.remove(word)
                assignment.pop()
        return False

    start = perf_counter()
    solved = search()
    return assignment if solved else None, perf_counter() - start, attempts


def main():
    parser = argparse.ArgumentParser(description="Solve a crossword by backtracking.")
    parser.add_argument("structure", type=Path)
    parser.add_argument("vocabulary", type=Path)
    args = parser.parse_args()

    rows = args.structure.read_text(encoding="utf-8").splitlines()
    width = max(map(len, rows), default=0)
    grid = [list(row.ljust(width, "#")) for row in rows]
    lines = args.vocabulary.read_text(encoding="utf-8").splitlines()
    words = {line.strip().upper() for line in lines if line.strip()}
    slots = find_slots(grid)
    sys.setrecursionlimit(max(sys.getrecursionlimit(), len(slots) + 100))
    assignment, elapsed, attempts = solve(slots, words)

    if assignment is None:
        print("No solution")
    else:
        for (_, _, _, cells), word in zip(slots, assignment):
            for (row, col), letter in zip(cells, word):
                grid[row][col] = letter
        for row in grid:
            print("".join(row))
    print(f"Search time: {elapsed:.9f} seconds")
    print(f"Candidate assignments: {attempts}")


if __name__ == "__main__":
    main()
