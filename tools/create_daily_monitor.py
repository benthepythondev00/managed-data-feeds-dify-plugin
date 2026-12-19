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
)


class CreateDailyMonitorTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        source = clean_text(tool_parameters.get("source"))
        location = clean_text(tool_parameters.get("location"))
        if not source or not location:
            yield self.create_text_message(
                "Error: source and location are required. Use list_feed_sources for source keys and location formats."
            )
            return

        arguments: dict[str, Any] = {
            "source": source,
            "location": location,
            "limit": clean_int(tool_parameters.get("limit"), 50, 1, 500),
        }
        listing_type = clean_text(tool_parameters.get("type")).lower()
        if listing_type in ("rent", "sale"):
            arguments["type"] = listing_type
        min_price = clean_int(tool_parameters.get("min_price"), 0, 0, 1_000_000_000)
        max_price = clean_int(tool_parameters.get("max_price"), 0, 0, 1_000_000_000)
        min_beds = clean_int(tool_parameters.get("min_beds"), 0, 0, 100)
        if min_price > 0:
            arguments["minPrice"] = min_price
        if max_price > 0:
            arguments["maxPrice"] = max_price
        if min_beds > 0:
            arguments["minBeds"] = min_beds
        webhook_url = clean_text(tool_parameters.get("webhook_url"))
        if webhook_url:
            arguments["webhook_url"] = webhook_url
        email = clean_text(tool_parameters.get("email"))
        if email:
            arguments["email"] = email

        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = call_tool("create_daily_monitor", arguments, api_key)
        except FeedsApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        filters = data.get("filters") or {}
        lines = [
            "Created daily monitor #{id}: {source} in {location}.".format(
                id=data.get("id", ""), source=data.get("source", source), location=data.get("location", location)
            ),
            "Filters: {filters}; schedule: {schedule}.".format(
                filters=", ".join(f"{key}={value}" for key, value in filters.items()) or "none extra",
                schedule=data.get("schedule", "06:20 UTC daily"),
            ),
            "Dashboard: " + str(data.get("dashboard_url", "https://listingrail.com/monitors/")),
        ]
        if data.get("note"):
            lines.append(str(data["note"]))
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
