# Week 2: Entropy and Common Password Detection

A local Python CLI extending the Week 1 password checker. No network access, password logging, or breach database lookup.

## Run

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python passguard.py
python -m pytest -v
```

## How it works

- Entropy estimate: `length * log2(pool_size)`, with an approximate pool of 26 lowercase, 26 uppercase, 10 digits, 32 punctuation, and one whitespace character when present. This is an ASCII-oriented uniform-random model, not measured entropy or a reliable prediction of real cracking time.
- The original six-point rules are retained. Each detected pattern subtracts two points (minimum zero); exact case-insensitive matches in `common.txt` score zero. The small illustrative blocklist includes the earlier demo input `works123`.
- A limited dictionary, four-character keyboard/alphabet/digit sequences (including reverse sequences), three repeated characters, and standalone four-digit years from 1900 through 2099 are detected. This is a heuristic, not a comprehensive password security audit.
- Guess time assumes an average half of the uniform search space at one billion guesses per second. Actual guessing rates and strategies vary significantly.
- Input uses `getpass` and is never intentionally displayed, logged or written to a file; it cancels if hidden input cannot be used.

## Demo inputs (never use these as actual passwords)

| Input | Score | Rating | Patterns |
| --- | --- | --- | --- |
| `Password2024!` | 1/6 | Weak | Common word, year |
| `Samosa@777` | 3/6 | Medium | Repeated characters |
| `N7!vQ2#kL9@xR5$mT` | 6/6 | Strong | None detected |
| `Qwerty1234!` | 1/6 | Weak | Keyboard and numeric sequence |

## Ethics

Only test systems you own or have explicit written permission to test. Unauthorized scanning or attacks can be illegal. This project runs locally; use only dummy passwords for screenshots and demos.
