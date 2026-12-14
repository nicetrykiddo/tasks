import getpass
import warnings

from week2.passguard import (assess_password, detect_patterns, estimate_entropy,
                             estimate_guess_time, GUESSES_PER_SECOND)
from week3.breach import check_breach


def main():
    print('PassGuard - Week 3 | Strength & Breach Checker')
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
    count = check_breach(password) if password else None
    del password
    print(f'Estimated entropy: {entropy:.2f} bits (uniform random model)')
    print(f'Score: {score}/6 | Strength: {rating}')
    print('Patterns: ' + (', '.join(name for name, _ in patterns) or 'None detected'))
    print(f'Idealized guessing time at {GUESSES_PER_SECOND:,} guesses/sec: {estimate_guess_time(entropy)}')
    if count is None:
        print('Breach check unavailable. Check your connection or enter a non-empty password.')
    elif count > 0:
        print(f'BREACHED: found {count:,} times in the HIBP dataset. Do not use this password.')
    else:
        print('Not found in known breaches. This does not guarantee safety.')
    for tip in tips:
        print(f'- {tip}')


if __name__ == '__main__':
    main()
