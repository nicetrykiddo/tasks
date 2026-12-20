"""Cryptographically secure passphrase generation."""
import math
import secrets
from pathlib import Path

WORDLIST = Path(__file__).with_name('words.txt')


def load_words(path=WORDLIST):
    words = [w.strip() for w in Path(path).read_text(encoding='utf-8').splitlines() if w.strip()]
    if len(words) < 256 or len(words) != len(set(words)) or any(not w.isalpha() for w in words):
        raise ValueError('Wordlist must contain at least 256 distinct alphabetic words')
    return tuple(words)


def generate_passphrase(count=6, separator='-', words=None):
    if type(count) is not int or not 4 <= count <= 12:
        raise ValueError('Word count must be between 4 and 12')
    if separator not in ('-', '.', '_', ' '):
        raise ValueError('Unsupported separator')
    pool = tuple(words) if words is not None else load_words()
    if len(pool) < 256 or len(set(pool)) != len(pool):
        raise ValueError('Wordlist must have at least 256 unique words')
    return separator.join(secrets.choice(pool) for _ in range(count))


def passphrase_entropy(count, wordlist_size):
    return count * math.log2(wordlist_size)
