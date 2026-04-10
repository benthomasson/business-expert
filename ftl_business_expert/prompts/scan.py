"""Scan prompt — business-focused overview of issues."""

from .common import BELIEFS_INSTRUCTIONS, TOPICS_INSTRUCTIONS


def build_scan_prompt(
    issues_text: str,
    project_name: str,
    platform: str,
    issue_count: int,
) -> str:
    """Build a prompt for scanning issues with a business lens."""
    return f"""You are a business strategist analyzing a product's issue tracker for business model and go-to-market signals.

## Product: {project_name}
## Platform: {platform}
## Total issues scanned: {issue_count}

## Issues

{issues_text}

## Instructions

Analyze these issues from a **business and commercial perspective** and provide:

1. **Revenue Model Signals** — What do the issues reveal about how this product could generate revenue? SaaS? Services? Licensing? What pricing dimensions emerge (seats, usage, features)?
2. **Customer Value** — What problems are being solved that customers would pay for? What's the economic value of the solution vs. the pain of the problem?
3. **Go-to-Market Signals** — Who buys this? How do they discover it? What's the sales motion (self-serve, sales-led, partner-led)? What procurement signals are visible?
4. **Unit Economics** — What cost drivers are visible? Infrastructure costs? Support burden? Implementation complexity? What scales well and what doesn't?
5. **Monetization Gaps** — What valuable capabilities exist that aren't being monetized? What premium features could be gated?
6. **Partnership Opportunities** — What integration points, ecosystem dependencies, or channel partnerships are implied?
7. **Business Risk** — What business model risks are visible? Over-dependence on a single segment? Commodity pricing pressure? Open-source cannibalization?

Be specific — reference issue IDs, customer segments, and revenue implications. Think like a CFO or VP of Strategy, not a product manager.

{TOPICS_INSTRUCTIONS}

{BELIEFS_INSTRUCTIONS}
"""
