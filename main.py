import string
from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

alphabet = list(string.ascii_lowercase)


def extract_wordlist(file_path: str) -> list[str]:
    """
    Extract Word List from File
    """
    with Path(file_path).open("r") as f:
        return [word for line in f for word in line.split()]


def count_characters_with_positions(word_list: list[str]) -> list[list[int]]:
    """
    Count Characters with Positions from Word List
    """
    c = [[0] * 5 for _ in range(26)]
    for word in word_list:
        for n, char in enumerate(word):
            c[ord(char[0]) - ord("a")][n] += 1
    return c


def draw_characters_with_positions_graph(count_list):
    sns.heatmap(c, yticklabels=alphabet, annot=True, fmt="d")
    plt.xlabel("Position in Word")
    plt.ylabel("Letters in Alphabet")
    plt.title("Alphabet Positions")
    plt.show()


if __name__ == "__main__":
    w = extract_wordlist("src/word-list.txt")
    c = count_characters_with_positions(w)
    draw_characters_with_positions_graph(c)
