from __future__ import annotations

from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from tools.feeds_client import FeedsApiError, call_tool


class ManagedDataFeedsProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = str(credentials.get("api_key") or "").strip()
        if not api_key:
            return
        try:
            call_tool("list_monitors", {}, api_key)
        except FeedsApiError as exc:
            raise ToolProviderCredentialValidationError(
                "That Listingrail API key is not active. Paste a free key from "
                "https://listingrail.com/mcp/feeds/#key or leave the field blank for the "
                f"four free sample tools. ({exc})"
            ) from None
