# Launch week: Managed B2B Data Feeds (Dify Plugin Marketplace)

Date: 2026-12-19

## Day 1
- Engine job: open the Dify Marketplace submission PR to langgenius/dify-plugins with the validated `managed_data_feeds-0.1.0.difypkg` under `listingrail/managed_data_feeds/` and record the PR as the Directory receipt.
- Engine job: verify the package passes the marketplace toolkit validator and the governance checks (packaging rules, manifest tags, near-duplicate detection) on the changed file.
- Draft for Ben: one short post on Listingrail's LinkedIn and X accounts showing the 7 Dify tools and the keyless free sample path, linking the public Dify listing once the PR is merged. No link drops in unrelated threads.

## Day 2-3
- Engine job: check the PR state once over REST for reviewer comments or failed checks, then fix or reply in the PR. Do not poll in a loop.
- Engine job: after the PR merges and the public plugin page is live, add the Dify Marketplace install link to the `/mcp/feeds/` page and the feeds page (follow-up change, not part of this PR).
- Draft for Ben: a short answer in a Dify community or discussion thread for "How do I pull daily property listing price changes into Dify?" with the exact tool names and one real Rightmove Manchester example (47 new, 6 price_changed, 4 removed on 2026-12-19).
- Draft for Ben: a short dev.to note on building a daily property price-change agent in Dify with `get_change_feed_sample`, `create_daily_monitor`, and `get_monitor_changes`.

## Day 4-7
- Engine job: verify the live Marketplace page shows the icon, 7 tools, source repository, privacy policy, and tags, and that search finds the plugin for `real estate`, `property listings`, `zillow`, `rental listings`, `real estate data`, and `data feeds`.
- Engine job: record the rank for each search term under `## Rank after live` in `docs/listing-research-dify.md`.
- Draft for Ben: one follow-up post with a real anonymized Dify workflow output showing one monitor's new, price_changed, and removed counts.

## Measure
- Dify Marketplace installs: at least 10 installs by day 7 (newer data plugins on the store show 27 to 145 installs).
- Marketplace search rank: found on page 1 for `real estate`, `property listings`, `zillow`, and `real estate data` by day 7.
- Source repository clicks from the listing: at least 25 by day 7.
- Keyless tool calls from the plugin: at least 50 by day 7, inferred from the live monitor and sample usage once telemetry is available.
- Free key signups from the Dify listing: at least 1 by day 30, tracked through Listingrail signup attribution.

## Directory receipt
- Dify Marketplace submission PR: https://github.com/langgenius/dify-plugins/pull/__PR_NUMBER__
- Public plugin page after merge: https://marketplace.dify.ai/plugin/listingrail/managed_data_feeds (returned HTTP 404 before submission; verify HTTP 200 and tool list before claiming live)
