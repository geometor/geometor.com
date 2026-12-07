"""Build the exact symbolic Vesica Golden Harmonic Chain hero SVG via geometor.explorer.

Constructs the Vesica Piscis from two given points A = (-1/2, 0) and B = (1/2, 0),
draws the orthogonal center axis [ E F ] down the center of the Vesica, sweeps the
outer radius-2 circles ( A D ) and ( B C ) to cut [ E F ] in the Golden Section at
I and J, and adds the pole circles ( E F ), ( F E ) and golden circles ( E I ), ( F J )
to form the palindromic 8-point Golden Harmonic Chain down the center of the Vesica:

    S — I — E — P — Q — F — J — T

with six linked golden sections (/ S I E /, / I E P /, / E P Q /, / P Q F /,
/ Q F J /, / F J T /), exact progression:

    phi^-2 : phi^-1 : phi^-2 : phi^-3 : phi^-2 : phi^-1 : phi^-2   (scaled by sqrt(3))

and wave flow ``<>><<>``, verified symbolically by SymPy and ``geometor.divine.golden``.

Emits canonical Explorer math-space SVGs via ``geometor.explorer.render.render_model_svg``
(5-layer paint order, unified ``--geom-*`` tokens, zero inline JS) for:
  1. ``docsrc/_static/svg/vesica_golden_chain.svg`` (mounted by unified ``GeometorStage``)
  2. ``../.github/profile/vesica-phi-dark.svg``     (standalone dark banner for GitHub)
  3. ``../.github/profile/vesica-phi-light.svg``    (standalone light banner for GitHub)
"""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from geometor.divine.golden import (
    find_chains_in_sections,
    find_golden_sections_in_model,
    unpack_chains,
)
from geometor.explorer.render import compute_model_viewbox, render_model_svg
from geometor.explorer.serialize import to_browser_dict
from geometor.model import Model

REPO_ROOT = Path(__file__).resolve().parents[1]
HERO_SVG_PATH = REPO_ROOT / "docsrc" / "_static" / "svg" / "vesica_golden_chain.svg"
GH_PROFILE_DIR = REPO_ROOT.parent / ".github" / "profile"


def build_vesica_harmonic_chain_model() -> tuple[Model, list[str]]:
    """Construct and algebraically certify the 8-point Vesica Golden Harmonic Chain."""
    phi = (1 + sp.sqrt(5)) / 2

    model = Model("vesica_golden_chain", auto_intersect=False)

    # 1. Given points A, B and baseline [ A B ]
    A = model.set_point(-sp.Rational(1, 2), 0, classes=["given"], ID="A")
    B = model.set_point(sp.Rational(1, 2), 0, classes=["given"], ID="B")
    l_ab = model.construct_line(A, B)

    # 2. Vesica Piscis: unit circles ( A B ) and ( B A ) -> C, D and poles E, F
    c_ab = model.construct_circle(A, B)
    c_ba = model.construct_circle(B, A)
    C = model.intersect(c_ab, l_ab, other_than=B, ID="C")
    D = model.intersect(c_ba, l_ab, other_than=A, ID="D")
    E = model.intersect(c_ab, c_ba, side_of=(A, B, -1), ID="E", classes=["target"])
    F = model.intersect(c_ab, c_ba, side_of=(A, B, +1), ID="F", classes=["target"])
    l_ef = model.construct_line(E, F, classes=["bisector"])

    # 3. Golden Section down the center of the Vesica: outer radius-2 circles ( A D ), ( B C )
    c_ad = model.construct_circle(A, D)
    c_bc = model.construct_circle(B, C)
    I = model.intersect(c_ad, l_ef, side_of=(A, B, -1), ID="I", classes=["target"])
    J = model.intersect(c_ad, l_ef, side_of=(A, B, +1), ID="J", classes=["target"])

    # Verify exact Vesica golden section: |EF| / |IE| = |EF| / |FJ| = phi
    assert sp.simplify(E.distance(F) - sp.sqrt(3)) == 0
    assert sp.simplify(E.distance(F) / I.distance(E) - phi) == 0
    assert sp.simplify(E.distance(F) / F.distance(J) - phi) == 0

    # 4. Harmonic Circles:
    #    - Pole circles ( E F ), ( F E ) of radius sqrt(3) (passing through C, D) -> S, T
    #    - Golden circles ( E I ), ( F J ) of radius sqrt(3)/phi -> interior nodes P, Q
    c_ef = model.construct_circle(E, F)
    c_fe = model.construct_circle(F, E)
    S = model.intersect(c_ef, l_ef, other_than=F, ID="S", classes=["target"])
    T = model.intersect(c_fe, l_ef, other_than=E, ID="T", classes=["target"])

    c_ei = model.construct_circle(E, I)
    c_fj = model.construct_circle(F, J)
    P = model.intersect(c_fj, l_ef, other_than=J, ID="P", classes=["target"])
    Q = model.intersect(c_ei, l_ef, other_than=I, ID="Q", classes=["target"])

    # 5. Automated symbolic scan via geometor.divine.golden
    sections, _ = find_golden_sections_in_model(model)
    chains = unpack_chains(find_chains_in_sections(sections))
    top_chain = max(chains, key=lambda ch: (len(ch.points), len(ch.sections)))
    chain_ids = [model[pt].ID for pt in top_chain.points]

    assert chain_ids == ["S", "I", "E", "P", "Q", "F", "J", "T"], f"Unexpected chain: {chain_ids}"
    assert top_chain.flow == "<>><<>", f"Unexpected flow: {top_chain.flow}"
    assert len(top_chain.sections) == 6

    # Verify every linked section ratio equals phi symbolically
    expected_exponents = [-2, -1, -2, -3, -2, -1, -2]
    for seg, exp in zip(top_chain.segments, expected_exponents):
        assert sp.simplify(seg.length - sp.sqrt(3) * phi**exp) == 0
    for sec in top_chain.sections:
        assert sp.simplify(sec.ratio - phi) == 0
        # Mark active Explorer golden highlight classes
        model.set_section(sec.points, classes=["golden", "hover"])

    # Verify exact points S, I, E, P, Q, F, J, T collinearity on x = 0
    for pt in (S, I, E, P, Q, F, J, T):
        assert sp.simplify(pt.x) == 0

    return model, chain_ids


def _activate_explorer_gold_markers(svg_text: str) -> str:
    """Promote active chain section markers from dim gold to Explorer luminous gold."""
    return svg_text.replace("url(#marker-gold-dim)", "url(#marker-gold)")


def render_hero_svg(model_dict: dict) -> str:
    """Render canonical Explorer math-space SVG for unified GeometorStage viewing."""
    width, height = 860, 540
    vb = compute_model_viewbox(model_dict, padding=0.11, aspect=width / height)
    svg = render_model_svg(
        model_dict,
        view_box=vb,
        graphic_id="vesica_golden_chain",
        include_style=False,
        embed_model_json=True,
        clip_lines=False,
        three_vertex_segments=True,
        smart_labels=True,
        include_markers=True,
        width=str(width),
        height=str(height),
        ref_width_px=float(width),
    )
    return _activate_explorer_gold_markers(svg)


def render_github_banner_svg(model_dict: dict, *, theme: str) -> str:
    """Render standalone Explorer-styled dark/light banner SVG for GitHub profile."""
    width, height = 1080, 420
    vb = compute_model_viewbox(model_dict, padding=0.10, aspect=width / height)
    svg = render_model_svg(
        model_dict,
        view_box=vb,
        theme=theme,
        graphic_id=f"vesica_golden_chain_{theme}",
        include_style=True,
        embed_model_json=False,
        clip_lines=True,
        three_vertex_segments=True,
        smart_labels=True,
        include_markers=True,
        width=str(width),
        height=str(height),
        ref_width_px=float(width),
    )
    return _activate_explorer_gold_markers(svg)


def main() -> None:
    """Verify exact symbolic chain and emit canonical Explorer SVGs."""
    model, chain_ids = build_vesica_harmonic_chain_model()
    model_dict = to_browser_dict(model)

    HERO_SVG_PATH.parent.mkdir(parents=True, exist_ok=True)
    HERO_SVG_PATH.write_text(render_hero_svg(model_dict), encoding="utf-8")
    print(f"Wrote {HERO_SVG_PATH} (chain: {' - '.join(chain_ids)})")

    if GH_PROFILE_DIR.is_dir():
        for theme in ("dark", "light"):
            out_path = GH_PROFILE_DIR / f"vesica-phi-{theme}.svg"
            out_path.write_text(
                render_github_banner_svg(model_dict, theme=theme),
                encoding="utf-8",
            )
            print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
