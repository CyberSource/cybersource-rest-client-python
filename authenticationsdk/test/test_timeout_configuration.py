import unittest
import logging
import urllib3

from authenticationsdk.core.MerchantConfiguration import MerchantConfiguration
from authenticationsdk.util.GlobalLabelParameters import GlobalLabelParameters
from authenticationsdk.test.MockData import MockData
from CyberSource.rest import RESTClientObject


class _FakeResponse(object):
    """Minimal stand-in for a urllib3 HTTPResponse used by RESTResponse."""

    def __init__(self):
        self.status = 200
        self.reason = "OK"
        self.data = b"{}"

    def getheaders(self):
        return {}

    def getheader(self, name, default=None):
        return default


class _FakePoolManager(object):
    """Captures the timeout passed to request() instead of hitting the network."""

    def __init__(self):
        self.captured_timeout = "UNSET"

    def request(self, method, url, **kwargs):
        self.captured_timeout = kwargs.get("timeout")
        return _FakeResponse()


class TestTimeoutConfiguration(unittest.TestCase):
    def _base_config(self):
        # MockData.HTTP_VALUES ships a now-deprecated run_environment value and a
        # schemeless proxy_address, so normalise both for current validation.
        config = dict(MockData.HTTP_VALUES)
        config["run_environment"] = "apitest.cybersource.com"
        config.pop("proxy_address", None)
        config.pop("proxy_port", None)
        # enable_log is consumed by the sample layer (to build a LogConfiguration),
        # not by MerchantConfiguration; drop the raw boolean so validation's debug
        # serialisation stays clean.
        config.pop("enable_log", None)
        return config

    def setUp(self):
        self.merchant_config = MerchantConfiguration()
        logging.disable(logging.CRITICAL)

    def tearDown(self):
        logging.disable(logging.NOTSET)

    # ---- MerchantConfiguration defaults / overrides / validation ----

    def test_default_timeouts(self):
        # A freshly constructed config exposes the finite defaults.
        self.assertEqual(self.merchant_config.get_ConnectTimeout(),
                         GlobalLabelParameters.DEFAULT_CONNECT_TIMEOUT_SECONDS)
        self.assertEqual(self.merchant_config.get_ReadTimeout(),
                         GlobalLabelParameters.DEFAULT_READ_TIMEOUT_SECONDS)

    def test_default_timeouts_are_finite(self):
        self.assertIsNotNone(self.merchant_config.get_ConnectTimeout())
        self.assertIsNotNone(self.merchant_config.get_ReadTimeout())
        self.assertGreater(self.merchant_config.get_ConnectTimeout(), 0)
        self.assertGreater(self.merchant_config.get_ReadTimeout(), 0)

    def test_override_timeouts_from_config(self):
        config = self._base_config()
        config["connectTimeout"] = 10
        config["readTimeout"] = 30
        self.merchant_config.set_merchantconfig(config)
        self.assertEqual(self.merchant_config.get_ConnectTimeout(), 10)
        self.assertEqual(self.merchant_config.get_ReadTimeout(), 30)

    def test_missing_timeouts_keep_defaults(self):
        # The base config has no timeout keys, so defaults must remain.
        self.merchant_config.set_merchantconfig(self._base_config())
        self.assertEqual(self.merchant_config.get_ConnectTimeout(),
                         GlobalLabelParameters.DEFAULT_CONNECT_TIMEOUT_SECONDS)
        self.assertEqual(self.merchant_config.get_ReadTimeout(),
                         GlobalLabelParameters.DEFAULT_READ_TIMEOUT_SECONDS)

    def test_invalid_timeouts_reset_to_defaults(self):
        config = self._base_config()
        config["connectTimeout"] = "abc"
        config["readTimeout"] = -5
        self.merchant_config.set_merchantconfig(config)
        self.merchant_config.validate_merchant_details(config, self.merchant_config)
        self.assertEqual(self.merchant_config.get_ConnectTimeout(),
                         GlobalLabelParameters.DEFAULT_CONNECT_TIMEOUT_SECONDS)
        self.assertEqual(self.merchant_config.get_ReadTimeout(),
                         GlobalLabelParameters.DEFAULT_READ_TIMEOUT_SECONDS)

    def test_valid_timeouts_survive_validation(self):
        config = self._base_config()
        config["connectTimeout"] = 15
        config["readTimeout"] = 45
        self.merchant_config.set_merchantconfig(config)
        self.merchant_config.validate_merchant_details(config, self.merchant_config)
        self.assertEqual(self.merchant_config.get_ConnectTimeout(), 15)
        self.assertEqual(self.merchant_config.get_ReadTimeout(), 45)

    # ---- RESTClientObject wiring and request() timeout construction ----

    def _build_rest_client(self, config):
        self.merchant_config.set_merchantconfig(config)
        rest_client = RESTClientObject(self.merchant_config)
        rest_client.pool_manager = _FakePoolManager()
        return rest_client

    def test_rest_client_picks_up_configured_timeouts(self):
        config = self._base_config()
        config["connectTimeout"] = 20
        config["readTimeout"] = 40
        rest_client = self._build_rest_client(config)
        self.assertEqual(rest_client.connect_timeout, 20)
        self.assertEqual(rest_client.read_timeout, 40)

    def test_request_applies_default_timeout_when_none_supplied(self):
        rest_client = self._build_rest_client(self._base_config())
        rest_client.request("GET", "https://example.com/pts/v2/payments/123")
        timeout = rest_client.pool_manager.captured_timeout
        self.assertIsInstance(timeout, urllib3.Timeout)
        self.assertEqual(timeout.connect_timeout,
                         GlobalLabelParameters.DEFAULT_CONNECT_TIMEOUT_SECONDS)
        self.assertEqual(timeout.read_timeout,
                         GlobalLabelParameters.DEFAULT_READ_TIMEOUT_SECONDS)

    def test_request_never_uses_none_timeout(self):
        rest_client = self._build_rest_client(self._base_config())
        rest_client.request("GET", "https://example.com/pts/v2/payments/123")
        self.assertIsNotNone(rest_client.pool_manager.captured_timeout)

    def test_request_honours_integer_request_timeout(self):
        rest_client = self._build_rest_client(self._base_config())
        rest_client.request("GET", "https://example.com/pts/v2/payments/123",
                            _request_timeout=5)
        timeout = rest_client.pool_manager.captured_timeout
        self.assertIsInstance(timeout, urllib3.Timeout)
        self.assertEqual(timeout.total, 5)

    def test_request_honours_tuple_request_timeout(self):
        rest_client = self._build_rest_client(self._base_config())
        rest_client.request("GET", "https://example.com/pts/v2/payments/123",
                            _request_timeout=(2, 3))
        timeout = rest_client.pool_manager.captured_timeout
        self.assertIsInstance(timeout, urllib3.Timeout)
        self.assertEqual(timeout.connect_timeout, 2)
        self.assertEqual(timeout.read_timeout, 3)


if __name__ == "__main__":
    unittest.main()
