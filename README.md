# business-expert

Build expert knowledge bases from business model and go-to-market data.

Part of the expert tool family: code-expert, project-expert, product-expert, market-expert, **business-expert**.

## What It Does

Analyzes issue trackers, business plans, pricing research, and financial documents through a business lens. Builds a belief network tracking justified claims about revenue models, unit economics, pricing strategy, GTM motions, and partnership opportunities.

## Install

```bash
uv tool install ftl-business-expert
# or editable
uv pip install -e .
```

## Commands

```bash
business-expert init github owner/repo          # Bootstrap knowledge base
business-expert scan --all-pages                 # Scan issues for business signals
business-expert scan --state closed --all-pages  # Include closed issues
business-expert ingest ./business-docs           # Ingest business documents
business-expert explore                          # Explore queued topics
business-expert explore --loop 10                # Explore 10 topics
business-expert propose-beliefs                  # Extract candidate beliefs
business-expert accept-beliefs                   # Import accepted beliefs
business-expert derive --auto                    # Derive deeper conclusions
business-expert summary                          # Generate business assessment
business-expert status                           # Dashboard
business-expert file-issues                      # File issues from gated beliefs
```

## Pipeline

1. `init` — point at a repo or project
2. `scan` / `ingest` — gather business signals from issues and documents
3. `explore` — deep-dive into queued topics
4. `propose-beliefs` + `accept-beliefs` — extract and validate business claims
5. `derive` — build reasoning chains (revenue viability, unit economics, GTM readiness)
6. `summary` — synthesize business assessment

## Dependencies

- `ftl-reasons` or `ftl-beliefs` — belief network
- `ftl-entry` — chronological entries
- `gh` / `glab` — issue tracker access
