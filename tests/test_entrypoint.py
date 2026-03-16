import unittest
from unittest.mock import patch

import estat_mcp_server


class PackageEntrypointTests(unittest.TestCase):
    def test_main_delegates_to_server_main(self) -> None:
        with patch("estat_mcp_server.server.main") as server_main:
            estat_mcp_server.main()

        server_main.assert_called_once_with()
