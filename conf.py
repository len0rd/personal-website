# Sphinx docs configuration for building project documentation
from datetime import datetime
from pathlib import Path
import shutil

from pygments import token
from pygments.lexer import RegexLexer, bygroups
from sphinx.highlighting import lexers

project = "lenordsNet"
author = "lenord"
copyright = f"{datetime.now().year}, lenord.net"

extensions = [
    "sphinxcontrib.youtube",
    "ablog",
    "sphinx.ext.intersphinx",
    "sphinx_design",
    "sphinxcontrib.bitfield",
]

templates_path = ["_templates"]

# keep sphinx from scanning build output, the venv, and other non-content dirs
exclude_patterns = [
    "_website",
    ".doctrees",
    ".venv",
    "extern",
    "README.md",
]

blog_baseurl = "https://lenord.me/"
# A path relative to the configuration directory for posts archive pages.
blog_path = "posts"
# The "title" for the posts, used in active pages.  Default is ``'Blog'``.
blog_title = "lenordsNet"

fontawesome_included = True

html_baseurl = blog_baseurl
html_title = blog_title

html_show_sourcelink = False
html_theme = "pydata_sphinx_theme"
html_theme_options = {
    "search_bar_text": "search ...",
    "show_prev_next": False,
    "navbar_center": [],
    "show_source_link": False,
    "secondary_sidebar_items": [],
    "pygments_light_style": "lightbulb",
    "pygments_dark_style": "lightbulb",
}
html_favicon = "assets/img/favicon.ico"

html_extra_path = [
    "assets/img/me.png",
]

html_static_path = [
    "_static",
]

html_css_files = [
    "customizations.css",
]

html_js_files = [
    "update_title.js",
]

html_sidebars = {
    "*": [
        "aboutme.html",
    ],
    "posts/**": [
        "ablog/postcard.html",
        "page-toc",
    ],
}

html_context = {
    "html_title": html_title,
    "default_mode": "dark",
}


class CanbusDbcLexer(RegexLexer):
    name = "DBC"

    tokens = {
        "root": [
            (r"[:\|\[\],\(\);f]", token.Punctuation),
            (r"[\@\-\+]", token.Operator),
            (r'"[\S\s]*?"', token.String),
            ("CM_", token.Keyword, "comment"),
            ("SG_", token.Keyword, "signal"),
            ("BO_", token.Keyword, "msg"),
            ("BA_DEF_DEF_", token.Keyword, "attrdefault"),
            ("BA_DEF_", token.Keyword, "attrdef"),
            ("BA_", token.Keyword, "sigdefault"),
        ],
        "msg": [
            (
                r"(\s+)(\d+)(\s+)([\w_]+)(\s*?)(:)(\s+)(\d+)(\s+)(\w+)",
                bygroups(
                    token.Whitespace,
                    token.Number,
                    token.Whitespace,
                    token.Name,
                    token.Whitespace,
                    token.Punctuation,
                    token.Whitespace,
                    token.Number,
                    token.Whitespace,
                    token.Name,
                ),
            ),
        ],
        "signal": [
            (
                r'(\s+)([\w_]+)(\s+)(:)(\s+)(\d+)(\|)(\d+)(@)(\d+)([+-])(\s+)(\()([-\d\.]+)(,)([-\d\.]+)(\))(\s+)(\[)([\d-]+)(\|)([\d-]+)(\])(\s+)(".*?")(.*?\n)',
                bygroups(
                    token.Whitespace,
                    token.Name,
                    token.Whitespace,
                    token.Punctuation,
                    token.Whitespace,
                    token.Number,
                    token.Punctuation,
                    token.Number,
                    token.Punctuation,
                    token.Number,
                    token.Punctuation,
                    token.Whitespace,
                    token.Punctuation,
                    token.Number,
                    token.Punctuation,
                    token.Number,
                    token.Punctuation,
                    token.Whitespace,
                    token.Punctuation,
                    token.Number,
                    token.Punctuation,
                    token.Number,
                    token.Punctuation,
                    token.Whitespace,
                    token.String,
                    token.Name,
                ),
            ),
        ],
        "comment": [
            (
                r"(\s+)(BO_)(\s+)(\d+)(\s+)",
                bygroups(
                    token.Whitespace,
                    token.Keyword,
                    token.Whitespace,
                    token.Number,
                    token.Whitespace,
                ),
            ),
            (
                r"(\s+)(SG_)(\s+)(\d+)(\s+)(\w+)(\s+)",
                bygroups(
                    token.Whitespace,
                    token.Keyword,
                    token.Whitespace,
                    token.Number,
                    token.Whitespace,
                    token.Name,
                    token.Whitespace,
                ),
            ),
        ],
        "attrdef": [
            (
                r'(\s+)([\w_]+)(\s+)(".*?")(\s+)(\w+)(\s+)(.*?)(;)',
                bygroups(
                    token.Whitespace,
                    token.Keyword,
                    token.Whitespace,
                    token.String,
                    token.Whitespace,
                    token.Keyword,
                    token.Whitespace,
                    token.Name,
                    token.Punctuation,
                ),
            )
        ],
        "attrdefault": [
            (
                r'(\s+)(".*?")(\s+)(.*?)(;)',
                bygroups(
                    token.Whitespace,
                    token.String,
                    token.Whitespace,
                    token.Name,
                    token.Punctuation,
                ),
            )
        ],
        "sigdefault": [
            (
                r'(\s+)(".*?")(\s+)(SG_)(\s+)(\d+)(\s+)(\S+)(\s+)([0-9\-\.]+)(;)',
                bygroups(
                    token.Whitespace,
                    token.String,
                    token.Whitespace,
                    token.Keyword,
                    token.Whitespace,
                    token.Number,
                    token.Whitespace,
                    token.Name,
                    token.Whitespace,
                    token.Number,
                    token.Punctuation,
                ),
            )
        ],
    }


lexers["dbc"] = CanbusDbcLexer(startinline=True)


def copy_rail_diagram(app, exception):
    if exception is not None:
        return

    project_root = Path(__file__).parent
    rail_diagram_dir = project_root / "extern" / "rail_diagram"
    output_rail_dir = Path(app.outdir) / "rail"
    output_rail_dir.mkdir(parents=True, exist_ok=True)

    shutil.copy2(
        rail_diagram_dir / "railroad_diagram.html",
        output_rail_dir / "index.html",
    )
    shutil.copy2(
        rail_diagram_dir / "railroad_app.js",
        output_rail_dir / "railroad_app.js",
    )
    shutil.copy2(
        rail_diagram_dir / "railroad_data.js",
        output_rail_dir / "railroad_data.js",
    )


def setup(app):
    app.connect("build-finished", copy_rail_diagram)
