# PassGuard

Week 1 of the SkillMe cybersecurity internship: a local command-line password strength checker written in Python.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
python passguard.py
```

No third-party packages are required. Enter a sample password at the hidden prompt.

## How it works

- Length: 0 points below 8 characters, 1 for 8–14, and 2 for 15 or more.
- Lowercase, uppercase, digits and symbols: 1 point each.
- Weak: below 8 characters, 2 points or fewer, or a match in the local common-password list (which resets the score to 0).
- Strong: at least 15 characters and at least 5 points, unless blocked by the common-password list.
- Medium: all other cases.

The program prints the score, rating and improvement tips. It reads passwords using `getpass` and does not print, log or save entered passwords. It runs locally without network requests.

The score is an educational heuristic, not a guarantee of password security. The small common-password list is not a comprehensive breach database. Use unique passwords and a password manager in practice.

## Sample demo

Run `python passguard.py` separately for each sample:

| Sample password | Expected rating |
| --- | --- |
| `abc123` | Weak |
| `Maple2026!` | Medium |
| `Cedar!Orbit7_Mango` | Strong |

These are public demo passwords; never use them for real accounts.

## Tests

```bash
python -m unittest -v
```

## Ethics and legal note

Only test systems you own or have explicit written permission to test. Unauthorized scanning or attacks may be illegal. This project runs only on your own machine and does not attack or scan other systems.
