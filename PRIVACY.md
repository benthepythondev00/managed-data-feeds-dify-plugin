# Privacy Policy for Managed B2B Data Feeds Dify Plugin

Last updated: 2026-12-19

This plugin is operated by Listingrail. It connects Dify to the Managed B2B Data Feeds MCP endpoint at `https://listingrail.com/mcp/feeds`.

## Data the plugin sends

When a tool runs, the plugin sends the tool parameters you provide (portal source key, location text, rent or sale type, price or bedroom filters, row limit, webhook URL, email, or monitor ID) to `listingrail.com` over HTTPS. If you configure an optional API key, the plugin sends it in the `X-API-Key` header to authenticate your Listingrail account.

The plugin does not send your prompts, conversation history, Dify project data, or any other workspace content.

## Data the plugin receives

The API returns public property listing records and daily change diffs, including portal listing ID, source portal, listing URL, title, address, city, region, postal code, country, coordinates, price, currency, price period, bedrooms, rooms, bathrooms, floor area, property type, listing timestamp, photo URLs, and agent company name. Listingrail strips private-seller names, phone numbers, emails, WhatsApp keys, and free-text descriptions before output. For monitor tools, the API also returns monitor metadata such as source, location, filters, webhook URL, and last check time.

## Storage and logging

The plugin does not collect, store, persist, or log tool inputs, API keys, or API responses on its runtime host. Requests are processed in memory and returned to Dify. If you create a monitor with an API key, Listingrail stores the monitor configuration (source, location, filters, optional webhook URL, optional email, and optional account email) in its own database so the daily 06:20 UTC check can run. Dify may retain tool inputs and outputs in your own workflow run logs according to your Dify configuration.

## Third parties

Requests from the plugin go only to `listingrail.com`, operated by Listingrail. Listingrail reads public property listing pages from the source portals listed on `https://listingrail.com/feeds/`. The plugin does not share data with any other third party.

## Contact

Questions about this policy: support@listingrail.com
