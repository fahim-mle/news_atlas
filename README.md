# News Atlas

Personal news collector + knowledge base.

Goal: automatically collect latest news across:
- Politics & economics
- Science & technology
- Business/product ideas

Then store them systematically (Obsidian-first, DB optional) so a local LLM can later summarize, extract key findings, and build daily/weekly digests.

## MVP (Obsidian-first)
- Ingest sources via RSS (preferred) + optional site scrapers later.
- Normalize items (title/url/source/published_at/tags/category)
- Fetch readable article text (when allowed) and store:
  - raw metadata in SQLite (dedupe, history)
  - markdown notes into Obsidian vault (readable + searchable)

### Why RSS first?
- more stable than scraping
- fewer breakages
- faster iteration

## Storage options
### Option A: Obsidian (primary)
Vault detected at: `/home/ghost/Documents/Obsidian Vault`

Proposed folder layout:
- `News Atlas/` (top-level folder)
  - `Inbox/` (one note per item)
  - `Daily Digests/` (later)
  - `Sources/` (source registry)

### Option B: SQLite (local)
- `data/news_atlas.sqlite3`
- Stores canonical items + fetch state + hashes for dedupe.

### Option C: PostgreSQL (later)
Use if you want multi-device sync / more complex queries.

## Planned pipeline
1. `collect` (RSS): pull latest items
2. `enrich` (readability): fetch + extract article body
3. `store`:
   - upsert into DB
   - write markdown note into Obsidian
4. `summarize` (later): local LLM produces digest + key claims + action items

## Next steps (I will do next)
- Create a source list (RSS URLs) for each category
- Implement RSS collector + dedupe
- Implement Obsidian writer (markdown notes)

## Commands (planned)
- `python -m news_atlas collect`
- `python -m news_atlas export-obsidian`

