"""Pure analysis helpers. Never log or persist supplied secrets."""
from week2.passguard import assess_password, detect_patterns, estimate_entropy
from week3.breach import check_breach
from week4.generator import passphrase_entropy


def analyze_password(password, *, breach_lookup=False, generated_words=None, wordlist_size=None):
    if not isinstance(password, str) or not password:
        raise ValueError('A nonempty password is required')
    score, rating, tips = assess_password(password)
    result = {
        'score': score, 'rating': rating, 'tips': tuple(tips),
        'patterns': tuple(name for name, _ in detect_patterns(password)),
        'character_entropy': estimate_entropy(password),
        'generator_entropy': None,
        'breach_status': 'not_checked', 'breach_count': None,
    }
    if generated_words is not None:
        if wordlist_size is None or generated_words < 1:
            raise ValueError('Generator metadata is incomplete')
        result['generator_entropy'] = passphrase_entropy(generated_words, wordlist_size)
    if breach_lookup:
        count = check_breach(password)
        result['breach_status'] = 'unavailable' if count is None else ('found' if count else 'not_found')
        result['breach_count'] = count
    return result
