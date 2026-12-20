"""Local-only Streamlit demo: run `python -m streamlit run week4/app.py`."""
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from week4.analysis import analyze_password
from week4.generator import generate_passphrase, load_words

st.set_page_config(page_title='PassGuard | Week 4', page_icon='🔐', layout='centered')

st.caption('PASSGUARD  /  WEEK 04  /  LOCAL SECURITY TOOLKIT')
st.title('🔐 PassGuard')
st.write('Password strength, breach checks, and secure passphrase generation.')
st.warning('Run locally on 127.0.0.1. Do not enter real account passwords into a hosted demo. Streamlit and the browser temporarily hold widget values in memory.')

if 'analysis_result' not in st.session_state:
    st.session_state.analysis_result = None
if 'analysis_error' not in st.session_state:
    st.session_state.analysis_error = None


def check_callback():
    secret = st.session_state.get('password_input', '')
    try:
        st.session_state.analysis_result = analyze_password(secret, breach_lookup=st.session_state.get('check_hibp', False))
        st.session_state.analysis_error = None
    except ValueError as exc:
        st.session_state.analysis_result = None
        st.session_state.analysis_error = str(exc)
    finally:
        # Clear the server-side widget value on submission. Copies may remain in browser memory.
        st.session_state.password_input = ''
        del secret


def clear_callback():
    st.session_state.password_input = ''
    st.session_state.analysis_result = None
    st.session_state.analysis_error = None


def show_result(result):
    a, b, c = st.columns(3)
    a.metric('Heuristic score', f"{result['score']}/6")
    b.metric('Heuristic rating', result['rating'])
    if result['generator_entropy'] is not None:
        c.metric('Generator entropy', f"{result['generator_entropy']:.1f} bits")
    else:
        c.metric('Character-model estimate', f"{result['character_entropy']:.1f} bits")
    st.progress(max(0, min(1, result['score']/6)))
    if result['generator_entropy'] is not None:
        st.info('The word-selection entropy is based on independently uniform selections from the bundled list. The legacy character heuristic can underrate multiword passphrases.')
    else:
        st.caption('Character-model estimate assumes uniform character sampling. It is NOT measured password entropy and can greatly overestimate predictable passwords.')
    status = result['breach_status']
    if status == 'not_checked':
        st.info('Breach lookup not requested.')
    elif status == 'unavailable':
        st.warning('Breach lookup unavailable. Safety has not been established.')
    elif status == 'found':
        st.error(f"Known breached password: {result['breach_count']:,} recorded occurrences. Do not use it.")
    else:
        st.success('Not found in the queried breach corpus. This does not guarantee safety.')
    if result['patterns']:
        st.caption('Detected patterns: ' + ', '.join(result['patterns']))
    if result['tips']:
        with st.expander('Heuristic improvement suggestions'):
            for tip in result['tips']:
                st.write('• ' + tip)


tab_check, tab_generate, tab_privacy = st.tabs(['🔎 Check', '🎲 Generate', '🛡️ Privacy'])
with tab_check:
    st.subheader('Analyze a password')
    st.text_input('Password or passphrase', type='password', key='password_input', autocomplete='off', placeholder='Use a sample password, not a real credential')
    st.checkbox('Check Have I Been Pwned (sends a 5-character SHA-1 prefix over HTTPS)', value=False, key='check_hibp')
    left, right = st.columns([1, 1])
    with left:
        st.button('Analyze & clear input', type='primary', on_click=check_callback, use_container_width=True)
    with right:
        st.button('Clear analysis', on_click=clear_callback, use_container_width=True)
    if st.session_state.analysis_error:
        st.warning(st.session_state.analysis_error)
    if st.session_state.analysis_result:
        show_result(st.session_state.analysis_result)

with tab_generate:
    st.subheader('Generate a secure passphrase')
    st.caption('Independent cryptographic word selections using Python secrets.choice().')
    count = st.slider('Number of words', 4, 12, 6)
    sep = st.selectbox('Separator', ['-', '.', '_', ' '])
    consent = st.checkbox('Check the generated phrase against HIBP', value=False, key='generator_hibp')
    if st.button('Generate fresh passphrase', type='primary'):
        words = load_words()
        phrase = generate_passphrase(count, sep, words)
        result = analyze_password(phrase, breach_lookup=consent, generated_words=count, wordlist_size=len(words))
        st.caption('Generated phrase (visible only for this render; regenerate to replace):')
        st.code(phrase, language=None)
        show_result(result)
        del phrase
    st.caption('Avoid screen-sharing or screenshots of generated phrases you intend to use. Refresh or change settings to hide the displayed phrase.')

with tab_privacy:
    st.subheader('Privacy & threat model')
    st.markdown('''**Local processing:** Strength checks and SHA-1 hashing run in the Python process. The app does not intentionally write passwords, hashes, or passphrases to files, databases, analytics, or application logs.

**Optional network lookup:** With your consent, the HIBP range API receives only the first five hexadecimal characters of a SHA-1 digest, plus normal connection metadata. The remaining suffix is compared locally. HTTPS and padded responses are used by the existing Week 3 implementation.

**Not zero retention:** The browser and Streamlit may temporarily hold input in memory; transport to the Streamlit server occurs even when HIBP is disabled. Running on a remote host exposes secrets to that host. Generated phrases are rendered in plaintext and may be copied or captured by the operating system or browser.

**Limitations:** A missing breach match does not prove safety. Legacy character-pool entropy is an idealized estimate, not a cracking prediction. Generator entropy applies only to phrases produced by this generator from its unmodified wordlist. Do not expose this demo to the public internet without further review.''')
