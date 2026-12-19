"""Minimal JSON-RPC client for the Listingrail Managed B2B Data Feeds MCP endpoint (stdlib only)."""

from __future__ import annotations

import json
from typing import Any
from urllib import error, request

MCP_ENDPOINT = "https://listingrail.com/mcp/feeds"
REQUEST_TIMEOUT_SECONDS = 30
PLUGIN_VERSION = "0.1.0"


class FeedsApiError(RuntimeError):
    """Raised when Managed B2B Data Feeds returns an error or an unusable response."""


def _decode_body(raw: bytes, content_type: str) -> dict[str, Any]:
    text = raw.decode("utf-8", errors="replace").strip()
    if "text/event-stream" in content_type or text.startswith("data:"):
        chunks = [line[5:].strip() for line in text.splitlines() if line.startswith("data:")]
        text = chunks[-1] if chunks else ""
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        raise FeedsApiError("Managed B2B Data Feeds returned a non-JSON response.") from exc
    if not isinstance(payload, dict):
        raise FeedsApiError("Managed B2B Data Feeds returned an unexpected response shape.")
    return payload


def _extract_result(payload: dict[str, Any]) -> dict[str, Any]:
    rpc_error = payload.get("error")
    if rpc_error:
        message = rpc_error.get("message") if isinstance(rpc_error, dict) else str(rpc_error)
        raise FeedsApiError(f"Managed B2B Data Feeds error: {message}")

    result = payload.get("result")
    if not isinstance(result, dict):
        raise FeedsApiError("Managed B2B Data Feeds response is missing a result object.")

    structured = result.get("structuredContent")
    if isinstance(structured, dict):
        data = structured
    else:
        content = result.get("content") or []
        text = ""
        if isinstance(content, list) and content and isinstance(content[0], dict):
            text = str(content[0].get("text") or "")
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise FeedsApiError("Managed B2B Data Feeds tool result was not valid JSON.") from exc
        if not isinstance(data, dict):
            raise FeedsApiError("Managed B2B Data Feeds tool result was not an object.")

    if result.get("isError") or data.get("error"):
        message = data.get("error") or "The Managed B2B Data Feeds API reported an error."
        raise FeedsApiError(f"Managed B2B Data Feeds error: {message}")
    return data


def call_tool(
    tool_name: str,
    arguments: dict[str, Any] | None = None,
    api_key: str = "",
) -> dict[str, Any]:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": dict(arguments or {})},
    }
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": f"managed-data-feeds-dify-plugin/{PLUGIN_VERSION}",
    }
    key = str(api_key or "").strip()
    if key:
        headers["X-API-Key"] = key

    req = request.Request(
        MCP_ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with request.urlopen(req, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            raw = response.read()
            content_type = response.headers.get("Content-Type", "")
    except error.HTTPError as exc:
        raise FeedsApiError(
            f"Managed B2B Data Feeds HTTP {exc.code}. Check your API key or try again later."
        ) from exc
    except error.URLError as exc:
        raise FeedsApiError(
            f"Could not reach Managed B2B Data Feeds: {getattr(exc, 'reason', 'network error')}"
        ) from exc
    except TimeoutError as exc:
        raise FeedsApiError("Managed B2B Data Feeds timed out after 30 seconds.") from exc

    return _extract_result(_decode_body(raw, content_type))


def clean_int(value: Any, default: int, minimum: int, maximum: int) -> int:
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        parsed = default
    return max(minimum, min(maximum, parsed))


def clean_text(value: Any) -> str:
    return str(value or "").strip()


def format_price(price: Any, currency: Any, period: Any = None) -> str:
    if price is None or price == "":
        return "price not listed"
    try:
        amount = f"{int(float(price)):,}"
    except (TypeError, ValueError):
        amount = str(price)
    parts = [amount]
    if currency:
        parts.append(str(currency))
    if period:
        parts.append(f"per {period}")
    return " ".join(parts)


def format_listing_line(row: dict[str, Any], show_change: bool = False) -> str:
    price = format_price(row.get("price"), row.get("currency"), row.get("price_period"))
    if show_change and row.get("old_price") is not None and row.get("new_price") is not None:
        old = format_price(row.get("old_price"), row.get("currency")).split(" ")[0]
        new = format_price(row.get("new_price"), row.get("currency")).split(" ")[0]
        price = f"{old} -> {new} {row.get('currency') or ''}".strip()
    parts = [
        str(row.get("id") or ""),
        str(row.get("address") or row.get("title") or "no address"),
        price,
    ]
    if row.get("beds") is not None:
        parts.append(f"{row['beds']} beds")
    if row.get("property_type"):
        parts.append(str(row["property_type"]))
    if row.get("url"):
        parts.append(str(row["url"]))
    return "- " + " | ".join(part for part in parts if part)


def count_changes(changes: dict[str, Any]) -> tuple[int, int, int]:
    if not isinstance(changes, dict):
        return 0, 0, 0
    new_count = changes.get("new_count")
    changed_count = changes.get("price_changed_count")
    removed_count = changes.get("removed_count")
    return (
        int(new_count) if isinstance(new_count, int) else len(changes.get("new") or []),
        int(changed_count) if isinstance(changed_count, int) else len(changes.get("price_changed") or []),
        int(removed_count) if isinstance(removed_count, int) else len(changes.get("removed") or []),
    )


def display_error(exc: Exception) -> str:
    return str(exc) if isinstance(exc, FeedsApiError) else "Managed B2B Data Feeds request failed."
