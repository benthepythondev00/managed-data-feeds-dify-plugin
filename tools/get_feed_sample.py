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
    display_error,
    format_listing_line,
)


class GetFeedSampleTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        source = clean_text(tool_parameters.get("source"))
        if not source:
            yield self.create_text_message(
                "Error: source is required. Use list_feed_samples to see the 12 sample keys."
            )
            return
        limit = clean_int(tool_parameters.get("limit"), 5, 1, 25)
        try:
            data = call_tool("get_feed_sample", {"source": source, "limit": limit})
        except FeedsApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        rows = data.get("rows") or []
        lines = [
            "{portal} ({source}) {kind} sample, captured {date}: showing {returned} of {total} rows, {cols} columns.".format(
                portal=data.get("portal", source),
                source=data.get("source", source),
                kind=data.get("kind", ""),
                date=data.get("captured_at", ""),
                returned=data.get("returned", len(rows)),
                total=data.get("total_sample_rows", len(rows)),
                cols=len(data.get("columns") or []),
            ),
            "CSV: {csv} | JSON: {json}".format(
                csv=data.get("csv_url", ""), json=data.get("json_url", "")
            ),
        ]
        for row in rows:
            lines.append(format_listing_line(row))
        if not rows:
            lines.append("No rows returned for this sample.")
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
