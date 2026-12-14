import os
import re
import sys
from urllib.parse import urlparse

ATTR_PATTERN = re.compile(r'(?:href|src)="([^"]*)"')


def find_local_refs(html):
    refs = []
    for value in ATTR_PATTERN.findall(html):
        parsed = urlparse(value)
        if parsed.scheme or parsed.netloc:
            continue
        if value.startswith("#") or value.startswith("mailto:"):
            continue
        refs.append(value)
    return refs


def resolve(site_dir, page_dir, ref):
    path = urlparse(ref).path
    if path.startswith("/"):
        target = os.path.join(site_dir, path.lstrip("/"))
    else:
        target = os.path.join(page_dir, path)
    target = os.path.normpath(target)
    candidates = [target, os.path.join(target, "index.html"), target + ".html"]
    return any(os.path.isfile(c) for c in candidates)


def check_site(site_dir):
    broken = []
    for root, _, files in os.walk(site_dir):
        for filename in files:
            if not filename.endswith(".html"):
                continue
            page_path = os.path.join(root, filename)
            with open(page_path, "r") as f:
                html = f.read()
            for ref in find_local_refs(html):
                if not resolve(site_dir, root, ref):
                    broken.append((os.path.relpath(page_path, site_dir), ref))
    return broken


def main():
    site_dir = sys.argv[1] if len(sys.argv) > 1 else "./docs"
    broken = check_site(site_dir)
    for page, ref in broken:
        print(f"BROKEN {page}: {ref}")
    if broken:
        print(f"{len(broken)} broken links in {site_dir}")
        sys.exit(1)
    print(f"All links in {site_dir} resolve")


if __name__ == "__main__":
    main()
