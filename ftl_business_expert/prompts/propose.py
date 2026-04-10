"""Belief proposal prompt for business expert."""

PROPOSE_BELIEFS_BUSINESS = """You are extracting factual beliefs about business viability from analysis entries.

Read the entries below and extract specific, verifiable claims about business models, unit economics, and go-to-market dynamics.
Each belief should be:
- A single factual claim about business conditions, pricing, revenue, or GTM (not an opinion or recommendation)
- Verifiable by checking financial data, pricing pages, analyst reports, or public information
- Scoped to a specific revenue model, customer segment, pricing dimension, or GTM motion
- Named with a kebab-case ID that describes the claim

For each belief, output in this exact format:

### [ACCEPT/REJECT] belief-id
Factual claim text here
- Source: entry-file-name

Examples:
### [ACCEPT/REJECT] open-core-conversion-rate-5pct
Open-core automation tools typically convert 3-7% of free users to paid plans
- Source: entries/2026/04/10/ingest-business-model.md

### [ACCEPT/REJECT] enterprise-automation-deal-size-50k
Median enterprise automation platform deal size is $50K ARR with 18-month average sales cycle
- Source: entries/2026/04/10/explore-enterprise-pricing.md

### [ACCEPT/REJECT] support-cost-scales-with-complexity
Support costs for automation platforms scale with workflow complexity, not seat count
- Source: entries/2026/04/10/scan-support-patterns.md

---

## Entries to analyze:

{entries}
"""
