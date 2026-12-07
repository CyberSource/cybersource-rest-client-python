# coding: utf-8

"""
Regression tests for CyberSource/api_client.py's file-download timeout handling.

File downloads intentionally use a fixed _request_timeout of 3000, overriding
any caller-supplied timeout. Non-download requests pass the caller's timeout
through unchanged.
"""

from __future__ import absolute_import

import os
import tempfile
import unittest
from unittest.mock import MagicMock

from CyberSource.api_client import ApiClient
from authenticationsdk.core.MerchantConfiguration import MerchantConfiguration


class FakeResponse(object):
    """Minimal stand-in for the urllib3-backed RESTResponse."""

    def __init__(self, data=None, status=200):
        self.data = data
        self.status = status

    def getheaders(self):
        return {}

    def stream(self, *args, **kwargs):
        return iter([])

    def release_conn(self):
        pass


class TestApiClientDownloadTimeout(unittest.TestCase):

    def setUp(self):
        self.client = ApiClient()
        self.client.mconfig = MerchantConfiguration()
        self.client.request = MagicMock(return_value=FakeResponse())
        self.download_file_path = os.path.join(tempfile.gettempdir(), 'capic_test_download.bin')
        self.client.download_file_path = self.download_file_path

    def tearDown(self):
        if os.path.exists(self.download_file_path):
            os.remove(self.download_file_path)

    def _call(self, _request_timeout):
        self.client._ApiClient__call_api(
            '/test', 'GET', header_params={}, _request_timeout=_request_timeout)
        return self.client.request.call_args.kwargs['_request_timeout']

    def test_download_without_explicit_timeout_gets_fallback(self):
        self.assertEqual(self._call(_request_timeout=None), 3000)

    def test_download_uses_fixed_timeout_even_when_caller_supplies_one(self):
        self.assertEqual(self._call(_request_timeout=5), 3000)

    def test_non_download_request_is_unaffected(self):
        self.client.download_file_path = None
        self.assertEqual(self._call(_request_timeout=5), 5)


if __name__ == '__main__':
    unittest.main()
