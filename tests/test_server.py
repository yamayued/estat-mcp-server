import asyncio
import unittest
from unittest.mock import AsyncMock, patch

from estat_mcp_server import server


class RefDatasetTests(unittest.TestCase):
    def test_ref_dataset_includes_dataset_id_when_provided(self) -> None:
        request_mock = AsyncMock(return_value="ok")

        with patch.object(server, "E_STAT_APP_ID", "test-app-id"), patch.object(
            server, "make_e_stat_request", request_mock
        ):
            result = asyncio.run(server.get_e_stat_ref_dataset("dataset-123"))

        self.assertEqual(result, "ok")
        request_mock.assert_awaited_once_with(
            "https://api.e-stat.go.jp/rest/3.0/app/refDataset?appId=test-app-id&dataSetId=dataset-123"
        )

    def test_ref_dataset_returns_list_when_dataset_id_is_omitted(self) -> None:
        request_mock = AsyncMock(return_value="ok")

        with patch.object(server, "E_STAT_APP_ID", "test-app-id"), patch.object(
            server, "make_e_stat_request", request_mock
        ):
            result = asyncio.run(server.get_e_stat_ref_dataset())

        self.assertEqual(result, "ok")
        request_mock.assert_awaited_once_with(
            "https://api.e-stat.go.jp/rest/3.0/app/refDataset?appId=test-app-id"
        )
