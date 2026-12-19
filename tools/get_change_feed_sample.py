from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.feeds_client import (
    FeedsApiError,
    call_tool,
    clean_int,
    clean_text,
    count_changes,
    display_error,
    format_listing_line,
)


def _bucket_lines(lines: list[str], label: str, rows: list[Any], limit: int, show_change: bool = False) -> None:
    if not rows:
        return
    lines.append(f"  {label} ({len(rows)}):")
    for row in rows[:limit]:
        if isinstance(row, dict):
            lines.append("  " + format_listing_line(row, show_change=show_change))


class GetChangeFeedSampleTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        arguments: dict[str, Any] = {"limit": clean_int(tool_parameters.get("limit"), 10, 1, 25)}
        source = clean_text(tool_parameters.get("source"))
        if source:
            arguments["source"] = source
        try:
            data = call_tool("get_change_feed_sample", arguments)
        except FeedsApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        monitors = data.get("monitors") or []
        lines = [
            "Managed B2B Data Feeds: daily change diffs ({mode}), schedule {schedule}. {count} sample monitor(s).".format(
                mode=data.get("mode", ""),
                schedule=data.get("schedule", "06:20 UTC daily"),
                count=len(monitors),
            )
        ]
        for monitor in monitors:
            if not isinstance(monitor, dict):
                continue
            changes = monitor.get("changes") if isinstance(monitor.get("changes"), dict) else monitor
            new_count, changed_count, removed_count = count_changes(changes)
            lines.append(
                "- monitor {mid} | {source} | {location} | checked {checked} | new {new}, price_changed {changed}, removed {removed}".format(
                    mid=monitor.get("monitor_id", monitor.get("id", "")),
                    source=monitor.get("source", ""),
                    location=monitor.get("location", ""),
                    checked=monitor.get("checked_at", monitor.get("last_checked_at", "")),
                    new=new_count,
                    changed=changed_count,
                    removed=removed_count,
                )
            )
            _bucket_lines(lines, "new", changes.get("new") or [], 2)
            _bucket_lines(lines, "price_changed", changes.get("price_changed") or [], 2, show_change=True)
            _bucket_lines(lines, "removed", changes.get("removed") or [], 2)
        if data.get("change_datasets_url"):
            lines.append("Change datasets: " + str(data["change_datasets_url"]))
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
