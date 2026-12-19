from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.feeds_client import FeedsApiError, call_tool, display_error


def _plan_text(plan: dict[str, Any]) -> str:
    if plan.get("usd_month_from"):
        price = f"from ${plan['usd_month_from']}/mo"
    elif plan.get("usd_month"):
        price = f"${plan['usd_month']}/mo"
    else:
        price = "free"
    extras = []
    if plan.get("credits_month"):
        extras.append(f"{plan['credits_month']} listings/mo")
    if plan.get("monitors"):
        extras.append(f"{plan['monitors']} monitors")
    if extras:
        return f"{plan.get('name', '')}: {price} ({', '.join(extras)})"
    return f"{plan.get('name', '')}: {price}"


class ListFeedSourcesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            data = call_tool("list_feed_sources", {})
        except FeedsApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        sources = data.get("sources") or []
        lines = [
            "Managed B2B Data Feeds: {count} portal sources. Daily monitor schedule: {schedule}.".format(
                count=data.get("source_count", len(sources)),
                schedule=data.get("daily_schedule", "06:20 UTC"),
            )
        ]
        for source in sources:
            countries = ", ".join(source.get("countries") or [])
            kinds = ", ".join(source.get("kinds") or [])
            filters = ", ".join(source.get("filters") or [])
            suffix = f" | filters: {filters}" if filters else ""
            lines.append(
                "- {key} ({countries}) {kinds}: {location}{filters}".format(
                    key=source.get("source", ""),
                    countries=countries,
                    kinds=kinds,
                    location=source.get("location", ""),
                    filters=suffix,
                )
            )
        plans = data.get("plans") or []
        if plans:
            lines.append("Plans: " + "; ".join(_plan_text(plan) for plan in plans))
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
