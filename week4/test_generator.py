import math
from unittest.mock import patch

import pytest
from week4.generator import generate_passphrase, load_words, passphrase_entropy


def test_wordlist():
    words = load_words()
    assert len(words) == 2048
    assert len(set(words)) == 2048


def test_uses_secrets_choice():
    words = load_words()
    with patch('week4.generator.secrets.choice', side_effect=lambda pool: pool[0]) as choice:
        assert generate_passphrase(4, '.', words) == '.'.join([words[0]] * 4)
        assert choice.call_count == 4


def test_entropy():
    assert passphrase_entropy(6, 2048) == 66


@pytest.mark.parametrize('count', [0, 3, 13, 4.5, True])
def test_invalid_counts(count):
    with pytest.raises(ValueError):
        generate_passphrase(count)


def test_invalid_separator():
    with pytest.raises(ValueError):
        generate_passphrase(6, '\n')


def test_generated_word_count():
    words = load_words()
    result = generate_passphrase(8, '-', words)
    assert len(result.split('-')) == 8
    assert all(word in words for word in result.split('-'))
