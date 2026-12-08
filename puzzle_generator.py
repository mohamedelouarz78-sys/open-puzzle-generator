import random
import string


def generate_puzzle(words, size=15):
    grid = [["" for _ in range(size)] for _ in range(size)]
    directions = [(0, 1), (1, 0), (1, 1), (-1, 1)]

    for word in words:
        word = word.upper().strip()

        if not word or len(word) > size:
            raise ValueError("Invalid word length")

        for attempt in range(1000):
            row = random.randrange(size)
            col = random.randrange(size)
            dr, dc = random.choice(directions)

            positions = [
                (row + i * dr, col + i * dc)
                for i in range(len(word))
            ]

            if all(
                0 <= r < size
                and 0 <= c < size
                and grid[r][c] in ("", letter)
                for (r, c), letter in zip(positions, word)
            ):
                for (r, c), letter in zip(positions, word):
                    grid[r][c] = letter
                break
        else:
            raise ValueError(f"Could not place {word}")

    for row in range(size):
        for col in range(size):
            if not grid[row][col]:
                grid[row][col] = random.choice(
                    string.ascii_uppercase
                )

    return grid


if _name_ == "_main_":
    words = [
        "LION", "TIGER", "ELEPHANT",
        "MONKEY", "ZEBRA", "GIRAFFE"
    ]

    puzzle = generate_puzzle(words)

    print("WORD SEARCH PUZZLE\n")

    for row in puzzle:
        print(" ".join(row))

    print("\nFind these words:")
    print(", ".join(words))
