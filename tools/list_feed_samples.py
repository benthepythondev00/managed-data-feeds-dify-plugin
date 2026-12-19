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


class ListFeedSamplesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            data = call_tool("list_feed_samples", {})
        except FeedsApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        samples = data.get("samples") or []
        plans = data.get("plans") or []
        lines = [
            "Managed B2B Data Feeds: {count} free 25-row samples across 24 portals in 13 countries.".format(
                count=data.get("sample_count", len(samples))
            ),
            "Schema: {cols} columns; daily monitor checks run at 06:20 UTC.".format(
                cols=len(data.get("columns") or [])
            ),
        ]
        for sample in samples:
            lines.append(
                "- {source} ({portal}, {country}, {kind}, {place}): {rows} rows, captured {date} | CSV: {csv} | JSON: {json}".format(
                    source=sample.get("source", ""),
                    portal=sample.get("portal", ""),
                    country=sample.get("country", ""),
                    kind=sample.get("kind", ""),
                    place=sample.get("place", ""),
                    rows=sample.get("rows", 0),
                    date=sample.get("captured_at", ""),
                    csv=sample.get("csv_url", ""),
                    json=sample.get("json_url", ""),
                )
            )
        if plans:
            lines.append("Plans: " + "; ".join(_plan_text(plan) for plan in plans))
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
