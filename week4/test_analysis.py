from unittest.mock import patch
import pytest
from week4.analysis import analyze_password


def test_breach_opt_in_default():
    with patch('week4.analysis.check_breach') as lookup:
        result = analyze_password('sample-test-password')
    lookup.assert_not_called()
    assert result['breach_status'] == 'not_checked'
    assert 'sample-test-password' not in repr(result)


@pytest.mark.parametrize('count,status', [(None,'unavailable'), (0,'not_found'), (125,'found')])
def test_breach_results(count, status):
    with patch('week4.analysis.check_breach', return_value=count) as lookup:
        result = analyze_password('sample-test-password', breach_lookup=True)
    lookup.assert_called_once_with('sample-test-password')
    assert result['breach_status'] == status
    assert result['breach_count'] == count


def test_generated_entropy_distinct_from_character_heuristic():
    result = analyze_password('alpha-bravo-charlie-delta', generated_words=4, wordlist_size=2048)
    assert result['generator_entropy'] == 44.0
    assert result['character_entropy'] != result['generator_entropy']


def test_rejects_empty():
    with pytest.raises(ValueError):
        analyze_password('')


def test_no_secret_in_returned_data():
    password = 'unique-example-secret-8!'
    result = analyze_password(password)
    assert password not in repr(result)
