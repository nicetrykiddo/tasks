import getpass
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


def load_common_passwords():
    path = Path(__file__).with_name('common_passwords.txt')
    return set(path.read_text(encoding='utf-8').splitlines())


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

    if pw.casefold() in load_common_passwords():
        score = 0
        rating = 'Weak'
        tips.insert(0, 'This is a common password. Choose a different one.')
    elif len(pw) < 8 or score <= 2:
        rating = 'Weak'
    elif len(pw) >= 15 and score >= 5:
        rating = 'Strong'
    else:
        rating = 'Medium'

    return score, rating, tips


def main():
    print('PassGuard - Password Strength Checker')
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('error', getpass.GetPassWarning)
            password = getpass.getpass('Enter password: ')
    except (getpass.GetPassWarning, EOFError, KeyboardInterrupt):
        print('\nCancelled: hidden input unavailable or interrupted.')
        return

    score, rating, tips = assess_password(password)
    del password
    print(f'Score: {score}/6')
    print(f'Strength: {rating}')
    if tips:
        print('Improvement tips:')
        for tip in tips:
            print(f'- {tip}')
    else:
        print('All basic rules passed. Use a unique password for each account.')


if __name__ == '__main__':
    main()
