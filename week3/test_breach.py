import hashlib
from unittest.mock import patch, Mock

import pytest
import requests

from week3.breach import URL, check_breach

SUFFIX = '1E4C9B93F3F0682250B6CF8331B7EE68FD8'


def response(body, status=200):
    return Mock(text=body, status_code=status)


def test_breached_and_prefix_only():
    with patch('week3.breach.requests.get', return_value=response(f'{SUFFIX}:12345\r\n' + 'A'*35 + ':0')) as get:
        assert check_breach('password') == 12345
        get.assert_called_once_with(URL + '5BAA6', headers={'Add-Padding': 'true'}, timeout=5, allow_redirects=False)


@pytest.mark.parametrize('body,expected', [('A'*35 + ':4', 0), (SUFFIX + ':0', 0), ('', None), ('invalid', None), (SUFFIX + ':bad', None)])
def test_responses(body, expected):
    with patch('week3.breach.requests.get', return_value=response(body)):
        assert check_breach('password') == expected


@pytest.mark.parametrize('error', [requests.Timeout, requests.ConnectionError, requests.exceptions.SSLError])
def test_network_errors(error):
    with patch('week3.breach.requests.get', side_effect=error):
        assert check_breach('password') is None


@pytest.mark.parametrize('status', [302, 429, 503])
def test_http_errors(status):
    with patch('week3.breach.requests.get', return_value=response(SUFFIX + ':5', status)):
        assert check_breach('password') is None


def test_unicode():
    pw = 'Dummy☃7!'
    digest = hashlib.sha1(pw.encode('utf-8')).hexdigest().upper()
    with patch('week3.breach.requests.get', return_value=response(digest[5:] + ':9')) as get:
        assert check_breach(pw) == 9
        assert get.call_args.args == (URL + digest[:5],)
