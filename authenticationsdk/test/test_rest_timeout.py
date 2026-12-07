# coding: utf-8

"""
Regression tests for the request-timeout handling in CyberSource/rest.py.

Covers the fix for resilience findings #4229 / #4194: a request with no
explicit _request_timeout must never fall back to an unbounded (blocking
forever) urllib3 timeout, and valid caller-supplied timeouts (int, float,
or a (connect, read) tuple) must still be honoured.
"""

from __future__ import absolute_import

import unittest
from unittest.mock import MagicMock

from CyberSource.rest import RESTClientObject
from authenticationsdk.util.GlobalLabelParameters import GlobalLabelParameters
from authenticationsdk.core.MerchantConfiguration import MerchantConfiguration


class TestRestTimeout(unittest.TestCase):

    def setUp(self):
        self.rest_client = RESTClientObject(mconfig=MerchantConfiguration())
        self.rest_client.pool_manager = MagicMock()
        self.rest_client.pool_manager.request.return_value = MagicMock(status=200)

    def _last_timeout(self):
        return self.rest_client.pool_manager.request.call_args.kwargs['timeout']

    def test_no_request_timeout_falls_back_to_bounded_default(self):
        """A caller that passes no _request_timeout must get a finite timeout, not None."""
        self.rest_client.request('GET', 'https://example.com')

        timeout = self._last_timeout()
        self.assertEqual(
            timeout.connect_timeout,
            GlobalLabelParameters.DEFAULT_CONNECT_TIMEOUT_SECONDS
        )
        self.assertEqual(
            timeout.read_timeout,
            GlobalLabelParameters.DEFAULT_READ_TIMEOUT_SECONDS
        )

    def test_zero_request_timeout_is_rejected(self):
        with self.assertRaises(ValueError):
            self.rest_client.request(
                'GET',
                'https://example.com',
                _request_timeout=0
            )

    def test_explicit_int_request_timeout_is_honoured(self):
        self.rest_client.request('GET', 'https://example.com', _request_timeout=5)

        timeout = self._last_timeout()
        self.assertEqual(timeout.total, 5)

    def test_explicit_float_request_timeout_is_honoured(self):
        """Floats used to be silently dropped (isinstance only checked for int)."""
        self.rest_client.request('GET', 'https://example.com', _request_timeout=2.5)

        timeout = self._last_timeout()
        self.assertEqual(timeout.total, 2.5)

    def test_explicit_tuple_request_timeout_is_honoured(self):
        self.rest_client.request('GET', 'https://example.com', _request_timeout=(3, 9))

        timeout = self._last_timeout()
        self.assertEqual(timeout.connect_timeout, 3)
        self.assertEqual(timeout.read_timeout, 9)


if __name__ == '__main__':
    unittest.main()
