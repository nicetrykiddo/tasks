# PassGuard · Week 4

Local password analysis and secure passphrase generation, extending Week 2's heuristic strength checker and Week 3's HIBP k-anonymity breach check.

## Quick start (from the `tasks` repository root)

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r week4/requirements.txt -r week3/requirements.txt
python -m pytest --import-mode=importlib -q week1 week2 week3 week4
python -m streamlit run week4/app.py --server.address 127.0.0.1
```

Visit http://127.0.0.1:8501. On Arch Linux, use a virtual environment instead of `--break-system-packages`. Run with **sample passwords only**.

## Features

- One-page dark Streamlit interface with Check, Generate, and Privacy tabs.
- Password input masked; submitting clears the server-side widget value and retains only derived results.
- Opt-in HIBP lookup; no external breach request by default.
- 4–12 words, four separators, `secrets.choice()` and a bundled 2,048-word unique list.
- Generated passphrase displayed only on the generation render; changing a control hides it. Treat it as a secret while visible.
- Separate **generator entropy** and **legacy character-model entropy**: `n × log2(2048)` = 11 bits per independently selected word, e.g. 6 words = 66 bits. Legacy strength scores may underrate passphrases.
- Offline unit tests with mocked HIBP responses; no live secrets used in tests.

## Security & privacy model

**Protected against:** accidental application-level plaintext logging and disk persistence; sending the full password or full hash to HIBP; misleading 'safe' status when the breach API is down.

**Not protected against:** compromised browsers, extensions, OS clipboard/screen capture, malicious local processes, remote Streamlit servers, browser/Streamlit in-memory copies, or infrastructure logging. The browser transmits the input to the Streamlit server even without HIBP consent. **Use locally, not as a public hosted password checker.**

HIBP k-anonymity: the client sends only the first five SHA-1 hash hex characters over HTTPS and compares the returned suffixes locally. The prefix and connection metadata are visible to the service; this is not anonymity. SHA-1 is used solely for compatibility with the Pwned Passwords range API, not for password storage. A zero count means no match in the queried dataset, **not proof of safety**.

The character-model estimate assumes uniformly random character choices and overestimates predictable passwords. Only the generator's word-choice entropy is justified by the generator algorithm and unmodified list. The existing heuristic score is not a modern password-cracking estimator.

## Tests

```bash
python -m pytest --import-mode=importlib -q week1 week2 week3 week4
```

## 60-second demo script

0–10s: Show local-only Streamlit app and its three tabs. 10–20s: Analyze a **sample** password without HIBP; show masked input and cleared widget. 20–30s: Opt into HIBP and explain: "Only the first five SHA-1 hex characters are sent, while the suffix comparison happens locally." 30–45s: Generate a six-word passphrase and show the 66-bit generator entropy. 45–60s: Show privacy tab, tests, and README. Never demo a real password or reuse a generated demo phrase.

## Submission checklist

- [ ] All Week 1–4 tests pass locally
- [ ] Streamlit opens and both tabs work
- [ ] Capture 2–3 screenshots with **sample** data
- [ ] Commit `week4/` and push
- [ ] LinkedIn post with GitHub link and @SkillMe tag
- [ ] Submit the LinkedIn post URL on the dashboard
