"""Explore prompt — business-focused deep dive into a specific topic."""

from .common import BELIEFS_INSTRUCTIONS, TOPICS_INSTRUCTIONS


def build_explore_prompt(
    issue_text: str,
    context_text: str | None = None,
    question: str | None = None,
) -> str:
    """Build a prompt for exploring a topic with a business lens."""
    sections = [
        "You are a business strategist investigating a specific business model or go-to-market question.",
        "",
    ]

    if question:
        sections.append(f"**Focus question:** {question}")
        sections.append("")

    sections.extend([
        "## Source Material",
        "",
        issue_text,
        "",
    ])

    if context_text:
        sections.extend([
            "## Related Context",
            "",
            context_text,
            "",
        ])

    sections.extend([
        "## Instructions",
        "",
        "Provide a thorough business analysis:",
        "",
        "1. **Revenue Impact** — How does this affect revenue potential? New revenue streams? Churn risk? Upsell opportunity?",
        "2. **Pricing Implications** — Does this change what customers would pay? Feature gating? Tier placement? Usage-based pricing?",
        "3. **Unit Economics** — How does this affect cost structure? Gross margin? Customer acquisition cost? Lifetime value?",
        "4. **Go-to-Market** — How does this affect the sales motion? Self-serve viability? Enterprise readiness? Channel fit?",
        "5. **Partnership Value** — Does this create or require partnerships? Technology partners? Channel partners? OEM opportunities?",
        "6. **Scalability** — Does this scale economically? Marginal cost of serving one more customer? Infrastructure leverage?",
        "7. **Business Model Fit** — Does this align with or challenge the current business model? Open-core tension? Services vs. product?",
        "",
        "Be specific — reference revenue models, pricing benchmarks, and unit economics where possible.",
        "",
        TOPICS_INSTRUCTIONS,
        BELIEFS_INSTRUCTIONS,
    ])

    return "\n".join(sections)
