"""Common prompt fragments for business expert."""

TOPICS_INSTRUCTIONS = """## Topics to Explore

If your analysis reveals areas worth investigating further, list them at the end under a "## Topics to Explore" heading using this exact format:

- [kind] `target` — One-line description of what to investigate

Where `kind` is one of: revenue, pricing, gtm, partnership, unit-economics, general
And `target` is a business area, pricing model, channel, or kebab-case slug.

Example:
- [revenue] `saas-recurring` — Whether a SaaS subscription model fits the deployment pattern
- [pricing] `usage-based-compute` — Whether usage-based pricing on compute hours aligns with customer value
- [gtm] `developer-led-growth` — Whether bottom-up developer adoption can drive enterprise sales
- [partnership] `cloud-marketplace` — Whether AWS/Azure/GCP marketplace listing accelerates procurement
- [unit-economics] `support-cost-per-seat` — Whether support costs scale linearly with seats or sub-linearly
"""

BELIEFS_INSTRUCTIONS = """## Beliefs

If your analysis surfaces specific, verifiable factual claims about the business, list them under a "## Beliefs" heading:

- `belief-id` — Factual claim text

Example:
- `saas-automation-arpu-15k` — Median ARPU for enterprise automation SaaS is $15K/year
- `devrel-to-enterprise-conversion-3pct` — Developer-led growth converts to enterprise contracts at ~3% rate
- `compliance-premium-2x-base` — Compliance-certified automation products command 2x base pricing
"""
