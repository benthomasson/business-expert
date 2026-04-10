"""Ingest prompt — business-focused analysis of documents."""

from .common import BELIEFS_INSTRUCTIONS, TOPICS_INSTRUCTIONS


def build_ingest_prompt(
    doc_text: str,
    doc_name: str,
) -> str:
    """Build a prompt for analyzing a document through a business lens."""
    return f"""You are a business strategist extracting commercial intelligence from a document.

## Document: {doc_name}

## Content

{doc_text}

## Instructions

Analyze this document from a **business model and commercial viability perspective** and provide:

1. **Revenue Model** — What revenue models are described or implied? Subscription? Usage-based? Licensing? Services? What's the pricing architecture?
2. **Unit Economics** — What cost structure is revealed? Gross margins? CAC? LTV? Infrastructure costs? Support costs?
3. **Go-to-Market Strategy** — What GTM motion is described? Sales-led? Product-led? Partner-led? What channels are used?
4. **Customer Economics** — What's the customer's ROI? Cost of the problem being solved? Willingness to pay? Budget source?
5. **Pricing Strategy** — What pricing dimensions, tiers, or models are described? How do they align with customer value?
6. **Partnership & Channel** — What partnerships, integrations, or channel strategies are described?
7. **Financial Risks** — What business model risks are revealed? Concentration risk? Margin pressure? Competitive pricing?

Be specific — reference sections, financial data, pricing models, and business metrics mentioned in the document.

{TOPICS_INSTRUCTIONS}

{BELIEFS_INSTRUCTIONS}
"""
