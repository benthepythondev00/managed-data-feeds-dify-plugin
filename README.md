# Managed B2B Data Feeds for Dify

Managed B2B Data Feeds gives Dify agents, Chatflows, and Workflows live access to Listingrail's real estate data feeds at `https://listingrail.com/mcp/feeds`. It exposes seven tools that inspect 12 free 25-row property listing samples, list 24 portal sources across 13 countries, read daily 06:20 UTC diffs of new, price-changed, and removed listings, and create or inspect recurring daily property monitors. It is for real estate analysts, proptech builders, agencies, and Dify workflow builders who want normalized listing change data without writing a scraper for every portal.

## Setup

1. Install **Managed B2B Data Feeds** from the Dify Marketplace.
2. Add any of the seven tools to an Agent, Chatflow, or Workflow.
3. Leave the API key field blank to use the four free sample tools, or paste a Listingrail API key from `https://listingrail.com/mcp/feeds/#key` to use the monitor tools. The free key includes 250 listings per month and 1 daily monitor with no card.

## Credentials

- **API key:** optional. The four sample and catalog tools (`list_feed_samples`, `get_feed_sample`, `get_change_feed_sample`, `list_feed_sources`) work with no key and no account.
- The three monitor tools (`create_daily_monitor`, `list_monitors`, `get_monitor_changes`) require an active Listingrail key. Get a free key at `https://listingrail.com/mcp/feeds/#key`.
- Paid plans: Starter $49/mo (25,000 listings and 3 monitors), Growth $149/mo (90,000 listings and 10 monitors), Feed $499/mo (250,000 listings and 25 unmetered daily monitors). Annual prepaid saves 20%. Managed Custom Feeds start at $1,500/mo.
- The key is sent only in the `X-API-Key` header to `listingrail.com`. The plugin does not log, store, or return the key.

## Connection requirements

Outbound HTTPS access to `listingrail.com` on port 443 is required. The plugin calls only the fixed MCP endpoint `https://listingrail.com/mcp/feeds` with a 30 second request timeout. No other host is contacted by the plugin.

## Tools

| Tool | API key | What it does |
| --- | --- | --- |
| `list_feed_samples` | no | List all 12 free 25-row samples, 23 schema columns, CSV and JSON URLs, delivery channels, and plan prices. |
| `get_feed_sample` | no | Return real normalized rows from one sample by portal key, with 23 columns and capture date. |
| `get_change_feed_sample` | no | Return real daily diff rows: new listings, price changes with `old_price` and `new_price`, and removals. |
| `list_feed_sources` | no | List all 24 portal sources across 13 countries with supported rent and sale types, filters, and location formats. |
| `create_daily_monitor` | yes | Create a recurring 06:20 UTC daily monitor for a portal and location, with optional price and bedroom filters, webhook URL, and email. |
| `list_monitors` | yes | List monitors on the account, plan slot usage, last check times, and latest change counts. |
| `get_monitor_changes` | yes | Return the latest daily diff report for one monitor by `monitor_id`. |

## Usage examples

- "Show me two real Rightmove sale listings from the free feed sample and their schema columns."
- "What daily price drops or new listings were detected in Manchester today?"
- "List the property portals supported for the UAE and Germany, and what filters each accepts."
- "Create a daily monitor for Zillow homes for sale in Austin, TX with 3 or more bedrooms and send the diff to my webhook."
- "What changed on monitor 1 in the latest daily check?"

### In a workflow

1. Add **List Supported Property Portals** or **List Free Feed Samples** to discover valid source keys.
2. Add **Get Feed Sample Rows** or **Get Daily Change Diff Sample** and pass the source key. Use the `json` output for structured fields or the `text` output for a compact summary.
3. Add **Create Daily Property Monitor** with a source key, location, and optional filters. Pass a `webhook_url` if you want Listingrail to POST each daily diff, or read it later with **Get Monitor Changes**.
4. Pass the monitor response to a Code or LLM node. Each listing row includes `id`, `source`, `url`, `address`, `price`, `currency`, `beds`, `baths`, `area`, `property_type`, and `listed_at`. Diff payloads include `new`, `price_changed` with `old_price` and `new_price`, and `removed`.

## Data sources and schema

Listingrail reads public property listings from 22 portals across 13 countries (US, CA, GB, DE, ES, IT, PT, FR, NL, IE, PL, SE, AE) and exposes 24 source keys for rent and sale. Every row uses one 23-column facts-only schema:

`id`, `source`, `url`, `title`, `address`, `city`, `region`, `postal_code`, `country`, `lat`, `lng`, `price`, `currency`, `price_period`, `beds`, `rooms`, `baths`, `area`, `area_unit`, `property_type`, `listed_at`, `photo`, `agent_company`

Private-seller names, phone numbers, emails, WhatsApp keys, and free-text descriptions are stripped by Listingrail before output. Samples are 25 rows per portal and the daily diff schedule is 06:20 UTC.

## Plans and pricing

| Plan | Price | Listings and monitors |
| --- | --- | --- |
| Free | $0 | 250 listings/mo and 1 daily monitor, no card |
| Starter | $49/mo | 25,000 listings/mo and 3 daily monitors |
| Growth | $149/mo | 90,000 listings/mo and 10 daily monitors |
| Feed | $499/mo | 250,000 API listings/mo and 25 unmetered daily monitors |
| Managed Custom Feed | from $1,500/mo | Custom portal setup, schema mapping, and S3, Snowflake, BigQuery, Postgres, or webhook delivery |

Annual prepaid billing saves 20%. Every self-serve paid plan has a 14 day money-back guarantee.

## Limitations

- The free key includes 1 daily monitor; plan monitor slots are enforced by the API.
- Monitor checks run once a day at 06:20 UTC. A newly created monitor has no diff until its first check completes.
- Removals require absence on two consecutive checks to avoid transient portal glitches.
- Data covers public listing facts, not valuations, sold prices, or owner records.
- Portal reads can fail if a source changes or blocks access; the API returns an error and other tools keep working.
- The plugin is not affiliated with or endorsed by Zillow, Rightmove, Idealista, Bayut, or any other source portal.

## Links

- Website: https://listingrail.com/feeds/
- Managed feeds documentation: https://listingrail.com/feeds.md
- MCP endpoint documentation: https://listingrail.com/mcp/feeds/
- Privacy policy: https://listingrail.com/privacy/
- Source repository: https://github.com/benthepythondev00/managed-data-feeds-dify-plugin
- Contact: support@listingrail.com
