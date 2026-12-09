import math
import pytest
from passguard import (assess_password, check_length, check_symbols,
                       detect_patterns, estimate_entropy, estimate_guess_time, main)


def test_length():
    assert [check_length(p) for p in ('abc', 'abcdefgh', 'a'*15)] == [0, 1, 2]


def test_common_password_case_insensitive():
    assert assess_password('PASSWORD123!')[:2] == (0, 'Weak')


def test_week1_weak():
    assert assess_password('abc123')[:2] == (0, 'Weak')


def test_week1_medium_no_new_pattern():
    assert assess_password('Samosa@78')[:2] == (5, 'Medium')


def test_week1_strong():
    assert assess_password('Cedar!Orbit7_Mango')[:2] == (6, 'Strong')
    assert assess_password('Better#$pass_9931')[:2] == (6, 'Strong')


def test_empty_entropy():
    assert estimate_entropy('') == 0


def test_entropy_formula():
    assert estimate_entropy('abcd') == pytest.approx(4 * math.log2(26))
    assert estimate_entropy('aB1!') == pytest.approx(4 * math.log2(94))


def test_spaces_not_symbols():
    assert check_symbols('a b') == 0


def test_common_word_and_year():
    pw = 'Password2024!'
    assert {name for name, _ in detect_patterns(pw)} == {'common word', 'year pattern'}
    assert assess_password(pw)[:2] == (1, 'Weak')


@pytest.mark.parametrize('pw, expected', [('QwErTy!7', 'keyboard sequence'),
    ('!4321X', 'sequential characters'), ('aB777!', 'repeated characters'),
    ('abcD!7', 'sequential characters'), ('!ytrewq', 'keyboard sequence')])
def test_pattern_detection(pw, expected):
    assert expected in {name for name, _ in detect_patterns(pw)}


def test_long_password_downgrade():
    assert assess_password('Password2024!Qwerty')[:2] == (0, 'Weak')


def test_previous_demo_samples():
    assert assess_password('works123')[:2] == (0, 'Weak')
    assert assess_password('Samosa@777')[:2] == (3, 'Medium')


def test_missing_rules():
    _, _, tips = assess_password('abc')
    assert len(tips) == 4


def test_guess_time():
    assert estimate_guess_time(1, 1) == '1.0 seconds'
    assert estimate_guess_time(200).endswith('years')
    with pytest.raises(ValueError):
        estimate_guess_time(10, 0)


def test_cli_does_not_print_password(monkeypatch, capsys):
    sample = 'N7!vQ2#kL9@xR5$mT'
    monkeypatch.setattr('passguard.getpass.getpass', lambda _: sample)
    main()
    output = capsys.readouterr().out
    assert sample not in output
    assert 'Estimated entropy:' in output and 'Strength: Strong' in output
