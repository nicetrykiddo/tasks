import getpass
import math
import re
import string
import warnings
from pathlib import Path


def check_length(pw):
    return 2 if len(pw) >= 15 else int(len(pw) >= 8)


def check_lowercase(pw):
    return int(any(c.islower() for c in pw))


def check_uppercase(pw):
    return int(any(c.isupper() for c in pw))


def check_digits(pw):
    return int(any(c.isdigit() for c in pw))


def check_symbols(pw):
    return int(any(not c.isalnum() and not c.isspace() for c in pw))


COMMON_WORDS = (
    'password', 'admin', 'welcome', 'letmein', 'iloveyou', 'india',
    'secret', 'login', 'monkey', 'dragon', 'football', 'cricket',
)
KEYBOARD_ROWS = ('qwertyuiop', 'asdfghjkl', 'zxcvbnm')
GUESSES_PER_SECOND = 1_000_000_000


def load_common_passwords():
    path = Path(__file__).with_name('common.txt')
    return {line.strip().casefold() for line in path.read_text(encoding='utf-8').splitlines() if line.strip()}


def estimate_entropy(pw):
    if not pw:
        return 0.0
    pool = (26 * check_lowercase(pw) + 26 * check_uppercase(pw)
            + 10 * check_digits(pw) + 32 * check_symbols(pw)
            + int(any(c.isspace() for c in pw)))
    # Non-ASCII characters outside these classes count as observed extras.
    pool += len({c for c in pw if not c.islower() and not c.isupper()
                 and not c.isdigit() and not c.isspace() and c.isalnum()})
    return len(pw) * math.log2(max(pool, 1))


def has_sequence(pw, rows, length=4):
    return any(row[i:i+length] in pw or row[i:i+length][::-1] in pw
               for row in rows for i in range(len(row)-length+1))


def detect_patterns(pw):
    lower = pw.casefold()
    patterns = []
    if any(word in lower for word in COMMON_WORDS):
        patterns.append(('common word', 'Avoid common dictionary words.'))
    if has_sequence(lower, KEYBOARD_ROWS):
        patterns.append(('keyboard sequence', 'Avoid keyboard sequences such as qwerty.'))
    if has_sequence(lower, (string.digits, string.ascii_lowercase)):
        patterns.append(('sequential characters', 'Avoid predictable sequences such as 1234 or abcd.'))
    if re.search(r'(.)\1{2,}', lower, flags=re.DOTALL):
        patterns.append(('repeated characters', 'Avoid repeating the same character three or more times.'))
    if re.search(r'(?<!\d)(?:19|20)\d{2}(?!\d)', lower):
        patterns.append(('year pattern', 'Avoid predictable years such as birth years.'))
    return patterns


def assess_password(pw):
    score = check_length(pw)
    tips = []
    if len(pw) < 15:
        tips.append('Use at least 15 characters.')
    for check, tip in (
        (check_lowercase, 'Add at least one lowercase letter.'),
        (check_uppercase, 'Add at least one uppercase letter.'),
        (check_digits, 'Add at least one digit.'),
        (check_symbols, 'Add at least one symbol.'),
    ):
        points = check(pw)
        score += points
        if not points:
            tips.append(tip)
    patterns = detect_patterns(pw)
    score = max(0, score - 2 * len(patterns))
    tips.extend(tip for _, tip in patterns)
    if pw.casefold() in load_common_passwords():
        score = 0
        tips.insert(0, 'This password is on the local common-password blocklist.')
    if len(pw) < 8 or score <= 2:
        rating = 'Weak'
    elif len(pw) >= 15 and score >= 5:
        rating = 'Strong'
    else:
        rating = 'Medium'
    return score, rating, tips


def estimate_guess_time(bits, guesses_per_second=GUESSES_PER_SECOND):
    """Average exhaustive-search time under the uniform random model."""
    if guesses_per_second <= 0 or not math.isfinite(guesses_per_second):
        raise ValueError('Guess rate must be positive and finite.')
    if bits < 0 or not math.isfinite(bits):
        raise ValueError('Entropy must be nonnegative and finite.')
    log_seconds = (bits - 1) * math.log10(2) - math.log10(guesses_per_second)
    log_years = log_seconds - math.log10(31_557_600)
    if log_years >= 6:
        return f'about 10^{log_years:.1f} years'
    seconds = 10 ** log_seconds
    if seconds < 1:
        return 'less than a second'
    for unit, size in (('year', 31_557_600), ('day', 86400), ('hour', 3600), ('minute', 60)):
        if seconds >= size:
            return f'{seconds / size:.1f} {unit}s'
    return f'{seconds:.1f} seconds'


def main():
    print('PassGuard - Week 2 Password Strength Checker')
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('error', getpass.GetPassWarning)
            password = getpass.getpass('Enter password: ')
    except (getpass.GetPassWarning, EOFError, KeyboardInterrupt):
        print('\nCancelled: hidden input unavailable or interrupted.')
        return
    entropy = estimate_entropy(password)
    score, rating, tips = assess_password(password)
    patterns = detect_patterns(password)
    del password
    print(f'Estimated entropy: {entropy:.2f} bits (uniform random model)')
    print(f'Score: {score}/6')
    print(f'Strength: {rating}')
    print('Patterns: ' + (', '.join(name for name, _ in patterns) or 'None detected'))
    print(f'Idealized guessing time at {GUESSES_PER_SECOND:,} guesses/sec: {estimate_guess_time(entropy)}')
    print('Real guessing can be much faster, especially for predictable passwords.')
    if tips:
        print('Improvement tips:')
        for tip in tips:
            print(f'- {tip}')
    else:
        print('No basic issues detected. Use a unique, randomly generated password.')


if __name__ == '__main__':
    main()
