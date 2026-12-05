from pathlib import Path
import json
import sys
import urllib.request

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from photon_platform.publish.global_conf import *
import geometor.com as module

version = module.__version__

org = "geometor"
org_name = "GEOMETOR"

repo = "geometor.com"
repo_name = "geometor.com"

setup_globals(org, org_name, repo, repo_name)
register_sisters("catalog", "aristotle", "euclid", "hoenen")

GEOMETOR_SISTERS = (
    "altshiller-court",
    "apollonius",
    "aquinas",
    "archimedes",
    "aristotle",
    "bertrand-russell",
    "byrne",
    "casey",
    "catalog",
    "ceva",
    "codes",
    "constructions",
    "cusa",
    "divine",
    "durer",
    "elementarium",
    "elements",
    "etc",
    "euclid",
    "euler",
    "explorer",
    "feuerbach",
    "fibonacci",
    "fundamentals",
    "gibert",
    "hambidge",
    "heptadecagon",
    "heron",
    "hilbert",
    "hoenen",
    "huntley",
    "kepler",
    "klein",
    "knott",
    "lemoine",
    "levels",
    "livio",
    "mascheroni",
    "menelaus",
    "model",
    "nicomachus",
    "orders",
    "pacioli",
    "pappus",
    "pascal",
    "pasch",
    "petersen",
    "phyllotaxis",
    "piero",
    "plato",
    "poincare",
    "polyhedra",
    "posamentier",
    "press",
    "proclus",
    "ptolemy",
    "seer",
    "seer_navigator",
    "seer_sessions",
    "staudt",
    "steiner",
    "thompson",
    "trees",
    "walter-russell",
    "wildberger",
)
card_sites = {name: f"https://geometor.github.io/{name}" for name in GEOMETOR_SISTERS}
card_sites["walter-russell"] = "https://geometor.github.io/russell"
card_sites["constructions"] = "https://geometor.github.io/animations"


def _load_central_shelf_meta() -> dict[str, dict]:
    """Load central GEOMETOR taxonomy & descriptions from `press/resources/shelf.json`
    (local sibling first, live HTTPS fallback for CI)."""
    shelf_data = None
    local_candidates = (
        Path(__file__).resolve().parents[2] / "press" / "resources" / "shelf.json",
        Path(__file__).resolve().parents[2] / "press" / "docsrc" / "_static" / "shelf.json",
    )
    for cand in local_candidates:
        if cand.is_file():
            try:
                shelf_data = json.loads(cand.read_text(encoding="utf-8"))
                break
            except (OSError, json.JSONDecodeError):
                pass
    if shelf_data is None:
        try:
            req = urllib.request.Request(
                "https://geometor.github.io/press/_static/shelf.json",
                headers={"User-Agent": "geometor-portal/shelf"},
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                shelf_data = json.loads(resp.read().decode("utf-8"))
        except Exception:
            return {}

    topics_def = shelf_data.get("topics") or {}
    kind_labels = {
        "books": "Books",
        "catalogs": "Catalogs",
        "people": "People",
        "modules": "Modules",
    }
    meta: dict[str, dict] = {}
    for entry in shelf_data.get("catalog") or []:
        repo_slug = str(entry.get("repo") or "").strip()
        if not repo_slug or repo_slug == "geometor.com":
            continue
        raw_kinds = [str(k).strip().lower() for k in (entry.get("kinds") or []) if str(k).strip()]
        kinds_disp = [kind_labels.get(k, k.title()) for k in raw_kinds]
        book_kind = "Book" if "books" in raw_kinds else "Catalog"
        topics_disp = [
            str((topics_def.get(t) or {}).get("title") or str(t).title())
            for t in (entry.get("topics") or [])
            if str(t).strip()
        ]
        gh_repo = str(entry.get("github_repo") or repo_slug).strip()
        works_meta: dict[str, dict] = {}
        for w in entry.get("works") or []:
            wslug = str(w.get("slug") or "").strip()
            if not wslug:
                continue
            wentry: dict = {}
            if w.get("languages"):
                wentry["languages"] = list(w["languages"])
            if w.get("topics"):
                wentry["topics"] = [
                    str((topics_def.get(t) or {}).get("title") or str(t).title())
                    for t in w["topics"]
                ]
            if w.get("kind"):
                wentry["kind"] = str(w["kind"]).strip().title()
            if wentry:
                works_meta[wslug] = wentry

        meta[repo_slug] = {
            "kinds": kinds_disp,
            "book_kind": book_kind,
            "topics": topics_disp,
            "languages": list(entry.get("languages") or []),
            "project_description": str(entry.get("description") or "").strip(),
            "github_url": f"https://github.com/geometor/{gh_repo}",
            "works": works_meta,
        }
    return meta


card_site_meta = _load_central_shelf_meta()
card_site_meta.setdefault(
    "orders",
    {
        "kinds": ["Catalogs"],
        "book_kind": "Catalog",
        "topics": ["Proportion", "Construction", "Euclidean"],
        "languages": [],
        "project_description": (
            "Exact symbolic SymPy and geometor.model canons of geometric order — "
            "deductive, proportional, symmetry/polyhedral, and constructive hierarchies "
            "under the five-organization Orders Protocol v1.0."
        ),
        "github_url": "https://github.com/geometor/orders",
        "works": {},
    },
)

if "autoapi.extension" in extensions:
    extensions.remove("autoapi.extension")

exclude_patterns.append("intro.rst")

# Portal does not build Python/SymPy API autodocs; keep only sister GEOMETOR inventories
intersphinx_mapping.pop("python", None)
intersphinx_mapping.pop("sympy", None)

html_theme = "foundation"
site_title = "GEOMETOR"
project = site_title
html_title = site_title
blog_title = site_title

# Used for canonical URLs and the CNAME file created by sphinx.ext.githubpages
html_baseurl = "https://geometor.com/"
html_base_url = "https://geometor.com/"
blog_baseurl = "https://geometor.com/"

html_css_files = list(globals().get("html_css_files", [])) + ["css/directory.css"]
html_js_files = list(globals().get("html_js_files", [])) + ["js/directory.js"]
