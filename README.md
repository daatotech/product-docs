# Daato Product Knowledge Base

Canonical Markdown wiki for EQS Sustainability Cockpit / Daato.

## Structure

- [docs/INDEX.md](docs/INDEX.md): canonical module -> flow -> feature index
- [docs/92-translations](docs/92-translations/README.md): exported UI translations for documentation work
- [docs/95-codebase-navigation](docs/95-codebase-navigation/README.md): implementation navigation map for `~/Projects/core`
- [docs/99-source-freshdesk](docs/99-source-freshdesk): immutable Freshdesk source export
- [docs/SOURCE_MAP.md](docs/SOURCE_MAP.md): mapping from Freshdesk articles to canonical pages
- [STRUCTURE_PROPOSAL.md](STRUCTURE_PROPOSAL.md): rationale for the structure

## Refresh Workflow

1. Refresh public Freshdesk source material with `python3 tools/export_freshdesk.py`.
2. Rebuild the canonical tree with `python3 tools/build_canonical_docs.py`.
3. Resolve UI translation keys with `python3 tools/lookup_translation.py <key>`.
4. Enrich canonical pages from codebase analysis, using the Freshdesk material as source evidence.
