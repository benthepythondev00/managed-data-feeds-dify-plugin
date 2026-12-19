from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.feeds_client import (
    FeedsApiError,
    call_tool,
    clean_int,
    count_changes,
    display_error,
    format_listing_line,
)


class GetMonitorChangesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        raw_id = tool_parameters.get("monitor_id")
        monitor_id = clean_int(raw_id, 0, 0, 2_147_483_647)
        if monitor_id < 1:
            yield self.create_text_message(
                "Error: monitor_id is required and must be a positive integer from list_monitors or create_daily_monitor."
            )
            return

        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = call_tool("get_monitor_changes", {"monitor_id": monitor_id}, api_key)
        except FeedsApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        changes = data.get("changes") if isinstance(data.get("changes"), dict) else {}
        lines = [
            "Monitor #{mid}: {source} in {location}, last checked {checked}.".format(
                mid=data.get("id", monitor_id),
                source=data.get("source", ""),
                location=data.get("location", ""),
                checked=data.get("last_checked_at") or "not checked yet",
            )
        ]
        if changes.get("note"):
            lines.append(str(changes["note"]))
        else:
            new_count, changed_count, removed_count = count_changes(changes)
            lines.append(
                "Changes: new {new}, price_changed {changed}, removed {removed}.".format(
                    new=new_count, changed=changed_count, removed=removed_count
                )
            )
            for label, bucket, show_change in (
                ("New", changes.get("new") or [], False),
                ("Price changed", changes.get("price_changed") or [], True),
                ("Removed", changes.get("removed") or [], False),
            ):
                rows = [row for row in bucket if isinstance(row, dict)]
                if not rows:
                    continue
                lines.append(f"{label} ({len(rows)}):")
                for row in rows[:3]:
                    lines.append(format_listing_line(row, show_change=show_change))
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
