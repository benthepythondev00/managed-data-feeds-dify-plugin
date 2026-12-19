from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.feeds_client import FeedsApiError, call_tool, count_changes, display_error


class ListMonitorsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = call_tool("list_monitors", {}, api_key)
        except FeedsApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        monitors = data.get("monitors") or []
        lines = [
            "Managed B2B Data Feeds: plan {plan}; monitors used {used}/{slots}.".format(
                plan=data.get("plan", ""),
                used=data.get("used_slots", len(monitors)),
                slots=data.get("slots", ""),
            )
        ]
        for monitor in monitors:
            changes = monitor.get("changes") if isinstance(monitor.get("changes"), dict) else {}
            new_count, changed_count, removed_count = count_changes(changes)
            lines.append(
                "- monitor {mid} | {source} | {location} | last checked {checked} | new {new}, price_changed {changed}, removed {removed}".format(
                    mid=monitor.get("id", ""),
                    source=monitor.get("source", ""),
                    location=monitor.get("location", ""),
                    checked=monitor.get("last_checked_at") or "not yet",
                    new=new_count,
                    changed=changed_count,
                    removed=removed_count,
                )
            )
        if not monitors:
            lines.append(
                "No monitors on this account yet. Use create_daily_monitor with a free key from https://listingrail.com/mcp/feeds/#key."
            )
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
