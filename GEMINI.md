# GEOMETOR • `geometor.com` (`geometor/geometor.com`)

Central landing portal and cross-corpus gateway for the **GEOMETOR** semantic digital archive (`https://geometor.com`).

## Key Paths

- **`docsrc/`**: Master portal narrative, interactive Vesica-to-$\phi$ threshold, `books/` directory (74 Book Codices & 11 Mathematical Catalogs), `projects/` architecture map, `foundations/`, `lineage/`, and `broadcasts/`.
- **`docsrc/conf.py`**: Cross-repository `intersphinx` wiring across the GEOMETOR fleet.
- **`scripts/`**: Hero diagram generators, census sync scripts, and portal asset builders.
- **`docs/`**: Built GitHub Pages static site (`CNAME` → `geometor.com`).

## Guardrails & Verification

- Keep cross-corpus links federated through `intersphinx` / `:card_ref:` (`geometor/catalog`) rather than duplicating content from sibling repos.
- Verify changes with `publish build` inside the offline sandbox.
