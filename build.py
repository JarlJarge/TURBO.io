#!/usr/bin/env python3
"""Build index.html from README.md.

README.md is the only source of the guide's text. Run:

    pip install markdown
    python build.py

Output is one static page. It loads nothing from other sites.
"""
import html
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
REPO_URL = "https://github.com/JarlJarge/TURBO.io"
TITLE = "Jarl Jarge's TurboLinux for All"
TAGLINE = "An Essential No Nonsense Guide to Linux, Privacy, Security, and a single dash of AI"


def to_html(md_text):
    """Convert one chunk of Markdown and tidy the result."""
    out = markdown.markdown(md_text, extensions=["tables", "fenced_code"])
    out = out.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    # Links that leave the page open safely and send no referrer.
    out = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" rel="noopener noreferrer"', out)
    out = out.replace("<img ", '<img loading="lazy" ')
    # Markdown tables need "\\|" for a literal pipe. Show it as a plain pipe.
    out = out.replace("\\|", "|")
    out = re.sub(r'(?s)(<pre><code class="language-bash">)(.*?)</code></pre>', dim_comments, out)
    return out


def add_heading_ids(body_html, pid):
    """Give each sub-heading an id so the "In this section" list can link to it."""
    def with_id(match):
        slug = re.sub(r"[^a-z0-9]+", "-", html.unescape(match.group(1)).lower()).strip("-")
        return f'<h3 id="{pid}-{slug}">{match.group(1)}</h3>'
    return re.sub(r"<h3>(.*?)</h3>", with_id, body_html)


def dim_comments(match):
    """Wrap the "# note" part of each line in a command block so it can be coloured."""
    code = re.sub(r"(?m)(^|\s{2,})(# .*)$", r'\1<span class="cm">\2</span>', match.group(2))
    return match.group(1) + code + "</code></pre>"


def split_readme(text):
    """Return (intro markdown, [(number, title, body markdown), ...])."""
    parts = re.split(r"(?m)^(?=## \d+\. )", text)
    head, sections = parts[0], []
    for chunk in parts[1:]:
        first, _, body = chunk.partition("\n")
        number, title = re.match(r"## (\d+)\. (.*)", first).groups()
        body = re.sub(r"\n---\s*$", "\n", body.rstrip() + "\n")
        sections.append((number, title, body))
    # Drop the banner, the H1 and the Contents list: the page has its own.
    head = re.sub(r"(?m)^!\[.*\]\(assets/banner\.svg\)\s*$", "", head)
    head = re.sub(r"(?m)^# .*$", "", head, count=1)
    head = re.sub(r"(?m)^\*\*Read it as a web page:\*\*.*$", "", head)
    head = head.split("## Contents")[0]
    return head.strip(), sections


def panel(panel_id, label, title, body_html, is_open=False):
    return (
        f'<details class="panel" id="{panel_id}"{" open" if is_open else ""}>\n'
        f'<summary><span class="num">{html.escape(label)}</span>'
        f'<span class="ttl">{html.escape(title)}</span></summary>\n'
        f'<div class="body">\n{body_html}\n</div>\n</details>\n'
    )


def main():
    intro_md, sections = split_readme((ROOT / "README.md").read_text(encoding="utf-8"))

    nav = ['<li><a href="#start" data-target="start"><span class="num">&bull;</span>Start here</a></li>']
    panels = [panel("start", "Start", "Start here", to_html(intro_md), is_open=True)]
    for number, title, body in sections:
        pid = f"s{number}"
        nav.append(
            f'<li><a href="#{pid}" data-target="{pid}">'
            f'<span class="num">{number}</span>{html.escape(title)}</a></li>'
        )
        panels.append(panel(pid, number, title, add_heading_ids(to_html(body), pid)))

    page = (ROOT / "template.html").read_text(encoding="utf-8")
    page = (
        page.replace("{{TITLE}}", html.escape(TITLE))
        .replace("{{TAGLINE}}", html.escape(TAGLINE))
        .replace("{{REPO_URL}}", REPO_URL)
        .replace("{{NAV}}", "\n".join(nav))
        .replace("{{PANELS}}", "\n".join(panels))
    )
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    print(f"index.html written: {len(sections)} sections, {len(page) // 1024} KB")


if __name__ == "__main__":
    main()
