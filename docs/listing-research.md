# Listing research: Managed B2B Data Feeds (Dify Plugin Marketplace)

Date: 2026-12-19
Store: Dify Plugin Marketplace (langgenius/dify-plugins, marketplace.dify.ai)

## Search terms
- real estate: rank before: not found of 222 (marketplace.dify.ai search API, sort install_count)
- property listings: rank before: not found of 53
- zillow: rank before: not found of 5
- rental listings: rank before: not found of 2
- real estate data: rank before: not found of 222
- data feeds: rank before: not found of 658

Source: Dify Marketplace search API `POST https://marketplace.dify.ai/api/v1/plugins/search/advanced` read 2026-12-19 for each term. Search for `listingrail` returned 2 plugins, listingrail/fmcsa_carrierfeed (2 installs) and listingrail/grantpulse (2 installs), and no real estate data feed plugin. No Managed B2B Data Feeds or Listingrail feed plugin existed on the store before this submission.

## Rivals
- [Bright Data Web Scraper](https://marketplace.dify.ai/plugin/idanvilenski/brightdata): "A comprehensive web scraping and data extraction plugin powered by Bright Data with intelligent auto-detection. Supports 20+ platforms including Amazon, LinkedIn, Instagram, YouTube, and more."; free plugin, Bright Data real estate datasets list a $250 minimum order at https://brightdata.com/products/datasets/real-estate ("$250/100K Records"); 3 tools, 6,158 installs; leads with general web scraping and static dataset dumps.
- [OpenData Shop](https://marketplace.dify.ai/plugin/opendata-best/opendata_best): "Structured public web data for Dify apps. Search 240+ sources (e-commerce, travel, jobs, real estate, local business, events, food delivery) and get one row per product, listing, job or business, billed per delivered row."; vendor plans at https://opendata.best are Free $0 (100 requests/month), Pro $20/month (2,000 requests), $79/month (20,000 requests), and $199/month (200,000 requests); 5 tools, 32 installs; leads with a broad 240+ source catalog billed per row.
- [Apify](https://marketplace.dify.ai/plugin/apify/apify-integration): "Apify is the largest marketplace of tools for web scraping, automation, and data for AI."; Apify pricing at https://apify.com/pricing is Free $0 ($5 monthly prepaid platform usage), Starter $19/mo, Scale $199/mo, and Business $999/mo; 6 tools, 1,129 installs; leads with a 20,000+ actor marketplace where users assemble their own scrapers.
- [CleanedWeb website APIs](https://marketplace.dify.ai/plugin/cleanedweb/cleanedweb): "Structured records from public websites (listings, products, jobs, repositories, property, reviews) through maintained catalog APIs. Find an API, read its inputs and sample records for free, then run it; runs are charged per record delivered."; https://cleanedweb.com lists 5,000 free records then $1 per 1,000 records; 3 tools, 27 installs; leads with maintained per-site REST APIs and free sample records.
- [AutoScrape Building Permits](https://marketplace.dify.ai/plugin/avabuildsdata/autoscrape-building-permits): "Official-source building permit evidence for contractor leads, roof-age research, solar AHJ, and property workflows."; free plugin with one tool that calls a public no-key evaluation endpoint; 1 tool, 97 installs; leads with official-source building permit evidence for property workflows.
- [Scavio](https://marketplace.dify.ai/plugin/scavio/scavio): "One API key for real-time search and structured data from 31 sites - Google, YouTube, Amazon, Walmart, eBay, Target, Home Depot, TikTok, Instagram, X, LinkedIn, Reddit, Threads, Zillow, Redfin, Booking.com, Airbnb, Tripadvisor, Indeed, Glassdoor, Yelp, the App Store, Google Play, G2, Capterra, SEC EDGAR, Companies House and the Google and Meta ad libraries - plus extract, which reads any URL as HTML, Markdown or text."; https://scavio.dev lists Free $0 (50 one-time credits), Hobby $15/mo, Project $30/mo, Bootstrap $100/mo, Startup $250/mo, and Growth $500/mo; 188 tools, 145 installs; leads with real-time search and extract tools across 31 sites including Zillow, Redfin, and Airbnb.

## Applied
- Title: Managed B2B Data Feeds (Dify plugin name `managed_data_feeds`, author `listingrail`, label `Managed B2B Data Feeds`)
- Headline: "Inspect 12 free 23-column property listing samples from 22 portals in 13 countries, read daily 06:20 UTC new, price-changed and removed listing diffs, and create or inspect recurring daily property monitors."
- Description: 233-character listing description: "Managed real estate data feeds from 22 portals in 13 countries. Daily 06:20 UTC diffs of new, removed and price-changed listings in one 23-column facts-only schema, by webhook, JSON API, CSV, S3 or Snowflake. Free samples, no signup." The plugin manifest adds the MCP tool path and free key details.
- Why: The Marketplace has no real estate data feed plugin. The closest listings are a general scraper and static dataset vendor (Bright Data), a 240+ source per-row data catalog with no change diffs (OpenData Shop), a generic actor marketplace (Apify), a per-site maintained API catalog (CleanedWeb), one building permit lookup (AutoScrape), and a 188-tool search and extract suite (Scavio). None ships cross-portal daily new, price_changed, and removed diffs with recurring monitors and a no-key sample path inside Dify. Our plugin adds 7 tools, 4 of them keyless, 12 free 25-row samples, 24 portal sources in 13 countries, and one 23-column facts-only schema.

## Feature baseline
- API key secret credential: baseline (5 of 6 rivals: Bright Data, OpenData Shop, Apify, CleanedWeb, Scavio; AutoScrape has no credential); ours: yes, optional `api_key` secret-input with live validation, tested by `rental-api/tests/test_dify_kit.py` and `rental-api/dify/test_plugin_harness.py`.
- Multi-tool bundle: baseline (6 of 6 rivals expose tools; 5 of 6 have 3 or more, AutoScrape has 1); ours: yes, 7 tools wired in `provider/managed_data_feeds.yaml` and tested by the test suite.
- README setup, usage, credentials, connection requirements, source repository link: baseline (6 of 6 Marketplace listings; toolkit validator enforces); ours: yes, validated by the Dify Marketplace toolkit with 0 blocking errors.
- PRIVACY.md: baseline (6 of 6 accepted plugins pass the toolkit rule); ours: yes, `PRIVACY.md` referenced from `manifest.yaml`, checked by the test suite.
- Property data coverage: baseline (6 of 6 rivals cover property data or property-adjacent records); ours: yes, 24 portal sources across 22 portals in 13 countries with a 23-column facts-only schema, verified live by `list_feed_sources` (24 sources, 13 countries) and `get_feed_sample`.
- Keyless free preview without an account or API key: differentiator (AutoScrape only, 1 of 6; the others need an API key, account, or paid credit); ours: yes, 4 keyless MCP tools (`list_feed_samples`, `get_feed_sample`, `get_change_feed_sample`, `list_feed_sources`) tested live without a key.
- Daily new, price_changed, and removed diffs across portals in one schema: differentiator (0 of 6 rivals ship cross-portal daily change diffs; Bright Data sells static dumps and the others sell on-demand lookups); ours: yes, live Rightmove Manchester sample showed 47 new, 6 price_changed (old_price and new_price), and 4 removed listings on 2026-12-19.
- Recurring daily monitors with webhook delivery: differentiator (0 of 6 rivals create recurring monitors inside Dify); ours: yes, `create_daily_monitor`, `list_monitors`, and `get_monitor_changes` tested live, including creating and deleting a temporary monitor with slot usage restored.
- Free 25-row samples with no signup: differentiator (AutoScrape keyless evaluation only; other rivals need an account or paid credit); ours: yes, 12 samples of 25 rows at `https://listingrail.com/feeds/samples/<source>.json` and `.csv`, returned live by `get_feed_sample`.

## AI search (GEO/AEO)
- Does Dify have a real estate data feed plugin?: answered by the manifest description and README first paragraph, which state seven tools for 22 portals in 13 countries, daily 06:20 UTC diffs, and recurring daily monitors.
- How do I get daily Zillow, Rightmove, or Idealista listing price changes into a Dify workflow?: answered by the README Tools table (`get_change_feed_sample`, `create_daily_monitor`, `get_monitor_changes`) and the workflow section.
- Does the Managed B2B Data Feeds Dify plugin need an API key?: answered by README Credentials: the four sample and catalog tools work with no key and no account; a free key unlocks the three monitor tools.
- Which property portals are covered?: answered by README Data sources and the `list_feed_sources` tool: 24 portal sources across 22 portals in 13 countries (US, CA, GB, DE, ES, IT, PT, FR, NL, IE, PL, SE, AE).
- How much does Listingrail Managed Data Feeds cost?: answered by README Plans and pricing: free 250 listings/mo and 1 daily monitor, Starter $49/mo, Growth $149/mo, Feed $499/mo, Managed Custom Feed from $1,500/mo, 20% off annual prepaid.
- How do I check new, price-changed, and removed listings for one monitor?: answered by the README Tools table and `get_monitor_changes` description, which name the `new`, `price_changed` (`old_price` and `new_price`), and `removed` arrays.

## Rank after live
(submitted 2026-12-19: Dify Marketplace PR https://github.com/langgenius/dify-plugins/pull/4372 is open; public detail API https://marketplace.dify.ai/api/v1/plugins/listingrail/managed_data_feeds returned plugin not found on 2026-12-19, so the listing is not live yet. Day 7 and day 30 rank reads are appended here by the engine after the public listing is live)
