# Week 3: Safe Breach Check with k-Anonymity

PassGuard reuses Week 2's strength and entropy checks and adds a Pwned Passwords lookup.

## Run from the repository root

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r week3/requirements.txt
python -m week3.check
python -m pytest -q week2 week3
```

## Privacy

- Hash the password locally with SHA-1 for compatibility with the range API, not for password storage.
- Send only the first five hexadecimal hash characters over HTTPS; compare the remaining 35 locally.
- Request padded responses, disable redirects and use a five-second connect/read timeout.
- Never print the password or its full hash. The service still receives the prefix and normal request metadata; this is not complete anonymity.
- A positive count is the number of occurrences in the dataset, not the number of distinct breaches. A zero count is not a guarantee of safety. Errors are reported as unavailable, never as a clean result.

## Demo

Use only sample passwords, such as `password` and `N7!vQ2#kL9@xR5$mT`. The first should return a positive count on a live lookup. Disconnect the network to verify graceful failure. Tests use mocked HTTP responses, including padding, timeouts and HTTP errors. No network is required to run them once dependencies are installed.

API reference: https://haveibeenpwned.com/API/v3#PwnedPasswords
