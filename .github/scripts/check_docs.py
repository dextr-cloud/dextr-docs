#!/usr/bin/env python3
"""Check the docs source for broken internal links, anchors, images and navigation.

Run from the repository root:  python3 .github/scripts/check_docs.py
Add --unused-images to list images that no page uses. It does not check external links.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
SITE = r"https?://docs\.connectpath\.cx"
IMAGE_TYPES = {".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"}

errors = []


def rel(path):
    return str(path.relative_to(ROOT))


def norm(url):
    return url.rstrip("/") or "/"


def front_matter(text):
    match = re.match(r"---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
    return (match.group(1), text[match.end():]) if match else ("", text)


def field(head, name):
    match = re.search(rf"^{name}:\s*[\"']?(.*?)[\"']?\s*$", head, re.M)
    return match.group(1) if match else ""


def redirects(head):
    match = re.search(r"^redirect_from:[ \t]*(\S.*)?\n?((?:[ \t]*-[ \t]+.*(?:\n|$))*)", head, re.M)
    if not match:
        return []
    items = [match.group(1)] if match.group(1) else []
    items += re.findall(r"-[ \t]+(.*)", match.group(2))
    return [item.strip().strip("\"'") for item in items]


def strip_code(body):
    body = re.sub(r"^[ \t]*(```|~~~).*?^[ \t]*\1", "", body, flags=re.S | re.M)
    return re.sub(r"<!--.*?-->", "", body, flags=re.S)


def anchors(body):
    """Heading ids as kramdown's GFM parser makes them, plus explicit ids."""
    found, seen = set(), {}
    for line in body.splitlines():
        heading = re.match(r"#{1,6}\s+(.*?)\s*#*\s*$", line)
        if heading:
            text = heading.group(1)
            explicit = re.search(r"\{:?\s*#([\w-]+)[^}]*\}\s*$", text)
            if explicit:
                found.add(explicit.group(1))
                continue
            text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
            text = re.sub(r"<[^>]+>", "", text)
            slug = re.sub(r"[^\w\- \t]", "", text.lower()).replace(" ", "-").replace("\t", "-")
            count = seen.get(slug, -1) + 1
            seen[slug] = count
            found.add(f"{slug}-{count}" if count else slug)
    found.update(re.findall(r"^\{:[^}]*#([\w-]+)[^}]*\}", body, re.M))
    found.update(re.findall(r"\b(?:id|name)=[\"']([^\"']+)[\"']", body))
    return found


def links(body):
    body = re.sub(r"`[^`\n]*`", "", body)
    for match in re.finditer(r"\]\(\s*(<[^>]*>|(?:[^()\n]|\([^()\n]*\))*)\)", body):
        target = match.group(1).strip()
        if target.startswith("<"):
            yield target[1:-1]
            continue
        target = re.sub(r"\s+[\"'].*[\"']$", "", target)
        if " " in target:
            yield None, target
            continue
        yield target
    yield from re.findall(r"\b(?:src|href)=[\"']([^\"']+)[\"']", body)
    yield from re.findall(r"^\[[^\]]+\]:\s*(\S+)", body, re.M)


pages, urls = {}, {}
sources = [DOCS / "index.md", *sorted((DOCS / "_pages").rglob("*.md")), *sorted((DOCS / "_release_notes").rglob("*.md"))]
sources = [path for path in sources if path.name != "README.md"]
for path in sources:
    head, body = front_matter(path.read_text(encoding="utf-8"))
    if not head:
        errors.append(f"{rel(path)}: no front matter")
    if not field(head, "title"):
        errors.append(f"{rel(path)}: no title")
    url = field(head, "permalink")
    if path == DOCS / "index.md":
        url = "/"
    elif not url and "_release_notes" in path.parts:
        url = f"/release_notes/{path.stem}/"
    elif not url:
        errors.append(f"{rel(path)}: no permalink")
        continue
    if ":" in url:
        url = f"/release_notes/{path.stem}/"
    body = strip_code(body)
    pages[path] = (url, body)
    for address in [url, *redirects(head)]:
        # A page may list its own address with and without the final slash.
        if urls.get(norm(address), path) != path:
            errors.append(f"{rel(path)}: address {address} is also used by {rel(urls[norm(address)])}")
        urls[norm(address)] = path


def check(target, where, page=None):
    target = re.sub(rf"^{SITE}", "", target) or "/"
    if re.match(r"(?:[a-z][a-z0-9+.-]*:|//)", target, re.I) or "{{" in target or "{%" in target:
        return
    address, _, anchor = target.partition("#")
    address = unquote(address.split("?")[0])
    if not address:
        owner = page
    elif not address.startswith("/"):
        # GitHub Pages runs jekyll-relative-links, which resolves these from the source file.
        source = page.parent if page else DOCS
        if not (source / address).is_file():
            errors.append(f"{where}: {target} does not exist")
        return
    else:
        owner = urls.get(norm(address))
        if owner is None:
            if not (DOCS / address.lstrip("/")).is_file():
                errors.append(f"{where}: {target} does not exist")
            return
    if anchor and owner and anchor not in anchors(pages[owner][1]):
        errors.append(f"{where}: {target} has no matching heading")


for path, (_, body) in pages.items():
    for target in links(body):
        if isinstance(target, tuple):
            errors.append(f"{rel(path)}: link has a space in it: {target[1]}")
        else:
            check(target, rel(path), path)
    for _ in re.finditer(r"!\[\s*\]\(", body):
        errors.append(f"{rel(path)}: image has no alt text")

navigation = DOCS / "_data" / "navigation.yml"
for target in re.findall(r"^\s*url:\s*[\"']?(\S+?)[\"']?\s*$", navigation.read_text(encoding="utf-8"), re.M):
    check(target, rel(navigation))

product = ROOT / ".github" / "product-links.txt"
for line in product.read_text(encoding="utf-8").splitlines():
    if line.strip() and not line.startswith("#"):
        check(line.strip(), rel(product))

if "--unused-images" in sys.argv:
    text = "".join(
        unquote(p.read_text(encoding="utf-8", errors="ignore"))
        for p in DOCS.rglob("*")
        if p.is_file() and p.suffix in {".md", ".html", ".yml", ".scss", ".css", ".js", ".json", ".xml", ".webmanifest"}
    )
    for image in sorted(DOCS.rglob("*")):
        if image.suffix.lower() in IMAGE_TYPES and image.name not in text:
            print(f"unused: {rel(image)}")

for error in sorted(set(errors)):
    print(error)
print(f"Checked {len(pages)} pages. Problems found: {len(set(errors))}")
sys.exit(1 if errors else 0)
