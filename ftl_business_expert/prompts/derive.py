"""Prompt template for deriving deeper reasoning chains from existing beliefs."""

DERIVE_BELIEFS_PROMPT = """\
You are a reasoning architect analyzing a belief network about a product's business viability. Your task is to \
identify opportunities for deeper derived conclusions by combining existing beliefs.

## Background

A Reason Maintenance System (RMS) tracks beliefs with justifications and automatic retraction \
cascades. There are three kinds of nodes:

1. **Base premises** (depth-0): Observable business facts with no justifications
2. **Derived conclusions** (depth-1+): Justified by antecedents via SL (support-list) rules
3. **Outlist-gated conclusions**: Justified by antecedents UNLESS certain nodes are IN \
   (the conclusion is OUT while the outlist node is IN, and flips IN when it goes OUT)

When a base premise is retracted, all derived conclusions that depend on it cascade OUT \
automatically. This is the key value — maintaining consistency without manual intervention.

## Your Task

Given the existing beliefs and derived conclusions below, propose NEW derived conclusions that:

1. **Combine existing conclusions** into higher-level business claims (depth N+1 from depth N)
2. **Group related base beliefs** into thematic business conclusions (new depth-1)
3. **Connect positive and negative chains** via outlist semantics — where a positive claim \
   should only hold when a negative claim (gap/risk/blocker) is OUT

## Business-Specific Derivation Patterns

- **Revenue viability**: "Revenue model X is viable" GATE'd by pricing gaps or missing metrics
- **Unit economics healthy**: "Unit economics support scale" GATE'd by margin risks or CAC concerns
- **GTM readiness**: "GTM motion X is executable" GATE'd by channel gaps or sales infrastructure
- **Pricing defensible**: "Pricing captures value" GATE'd by commodity pressure or free alternatives
- **Partnership viable**: "Partnership with X creates value" DERIVE'd from integration fit and channel access
- **Business model coherent**: "Business model is internally consistent" GATE'd by open-core tension or services dependency
- **Investment ready**: "Business is fundable/scalable" GATE'd by unit economics gaps or TAM concerns
- **Customer acquisition scalable**: "CAC is sustainable at scale" GATE'd by channel saturation or sales complexity
- **Expansion revenue**: "Net dollar retention supports growth" DERIVE'd from upsell paths and usage patterns

## Rules

- Each proposed conclusion must have at least 2 antecedents
- Antecedents must be existing belief IDs from the list below
- Prefer combining existing derived beliefs (deeper chains) over just grouping base beliefs
- For outlist-gated beliefs: the antecedent should be a positive claim, the unless should be \
  a negative claim (gap, risk, missing capability, blocker)
- Don't propose conclusions that merely restate a single antecedent
- Don't propose conclusions whose antecedents are unrelated (no forced connections)
- Each conclusion should represent a genuine emergent business insight

## Output Format

For each proposed conclusion, output EXACTLY this format:

### DERIVE <belief-id-in-kebab-case>
<one-line claim text>
- Antecedents: <comma-separated list of existing belief IDs>
- Label: <brief justification rationale>

For outlist-gated conclusions:

### GATE <belief-id-in-kebab-case>
<one-line claim text>
- Antecedents: <comma-separated list of existing belief IDs>
- Unless: <comma-separated list of belief IDs that must be OUT>
- Label: <brief justification rationale>

---

## Existing Beliefs

{beliefs_section}

## Existing Derived Conclusions

{derived_section}

## Statistics

- Total IN beliefs: {total_in}
- Existing derived: {total_derived}
- Max depth: {max_depth}
"""
