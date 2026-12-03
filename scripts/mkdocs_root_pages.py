"""Expose the repo-root canonical documents as MkDocs pages.

The evidence gate reads README.md, CONFORMANCE.md and GLOSSARY.md at the repo
root. MkDocs requires docs_dir to be a child of the config file, so those files
cannot be pages by path. Registering them as virtual files keeps one canonical
copy: root files stay the source the gate checks, and the only transformation
is rewriting repo-root-relative links into docs-root-relative links.
"""

import re
from pathlib import Path

from mkdocs.structure.files import File

ROOT_PAGES = ("README.md", "CONFORMANCE.md", "GLOSSARY.md")


def _site_links(text: str) -> str:
    """In the site, `docs/` is the docs root, so drop the repo-root prefix."""
    return re.sub(r"\]\(docs/", "](", text)


def on_files(files, config, **kwargs):
    root = Path(config.docs_dir).parent
    for src_uri in ROOT_PAGES:
        content = _site_links((root / src_uri).read_text(encoding="utf-8"))
        files.append(File.generated(config, src_uri, content=content))
    return files
