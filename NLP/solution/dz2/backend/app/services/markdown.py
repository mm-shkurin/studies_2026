import markdown
import nh3

ALLOWED_TAGS = {
    "a",
    "abbr",
    "b",
    "blockquote",
    "br",
    "code",
    "em",
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "hr",
    "i",
    "li",
    "ol",
    "p",
    "pre",
    "strong",
    "table",
    "tbody",
    "td",
    "th",
    "thead",
    "tr",
    "ul",
}

ALLOWED_ATTRIBUTES = {
    # rel задаётся через link_rel; в attributes его указывать нельзя (PanicException)
    "a": {"href", "title"},
    "abbr": {"title"},
    "code": {"class"},
    "pre": {"class"},
}


def render_markdown(source: str) -> str:
    """Markdown → HTML с очисткой XSS (nh3)."""
    raw_html = markdown.markdown(
        source or "",
        extensions=["fenced_code", "tables", "nl2br"],
        output_format="html5",
    )
    return nh3.clean(
        raw_html,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRIBUTES,
        link_rel="noopener noreferrer",
    )
