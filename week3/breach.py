import hashlib
import re

import requests

URL = 'https://api.pwnedpasswords.com/range/'


def check_breach(password):
    """Return occurrence count, or None when the check is unavailable."""
    digest = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix, suffix = digest[:5], digest[5:]
    try:
        response = requests.get(URL + prefix, headers={'Add-Padding': 'true'},
                                timeout=5, allow_redirects=False)
        if response.status_code != 200:
            return None
    except requests.RequestException:
        return None
    counts = {}
    for line in response.text.splitlines():
        match = re.fullmatch(r'([0-9A-Fa-f]{35}):([0-9]+)', line.strip())
        if not match:
            return None
        try:
            counts[match[1].upper()] = int(match[2])
        except ValueError:
            return None
    return counts.get(suffix, 0) if counts else None
