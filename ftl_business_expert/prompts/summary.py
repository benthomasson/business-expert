"""Summary prompt — synthesize business assessment from beliefs."""


def build_summary_prompt(
    beliefs_text: str,
    project_name: str,
    belief_count: int,
) -> str:
    """Build a prompt for summarizing business viability from beliefs."""
    return f"""You are a business strategist synthesizing a comprehensive business assessment from verified beliefs.

## Product: {project_name}
## Beliefs analyzed: {belief_count}

## Beliefs

{beliefs_text}

## Instructions

Synthesize these beliefs into a single, authoritative business assessment. This should be the document a board or investor reads to understand the commercial viability in 5 minutes.

1. **Business Overview** — What is the business? What value does it deliver and to whom? What's the revenue model?
2. **Revenue Model** — How does this product make money? What are the pricing dimensions? What's the ARPU/ACV?
3. **Unit Economics** — What are the gross margins? CAC? LTV? Payback period? How do they compare to benchmarks?
4. **Go-to-Market** — What's the primary GTM motion? Is it working? What are the conversion rates at each stage?
5. **Customer Economics** — What's the customer ROI? What budget does this come from? What's the switching cost?
6. **Scalability** — What scales well? What doesn't? Where are the margin expansion opportunities?
7. **Key Risks** — Top 3-5 business risks ordered by financial impact
8. **Key Opportunities** — Top 3-5 revenue growth opportunities ordered by feasibility and impact
9. **Strategic Recommendations** — Top 3-5 business actions to strengthen commercial viability

Be concrete — reference specific beliefs, financial metrics, pricing models, and business benchmarks. Avoid generic business advice.
"""
