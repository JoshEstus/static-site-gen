import os
import re
import sys
from urllib.parse import urlparse

ATTR_PATTERN = re.compile(r'(?:href|src)="([^"]*)"')

# The site is served at joshestus.tech/static-site-gen/. Keep this the same
# as the default base path in build.sh.
DEFAULT_BASEPATH = "/static-site-gen/"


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


def normalize_basepath(basepath):
    return "/" + basepath.strip("/") + "/" if basepath.strip("/") else "/"


def resolve(site_dir, page_dir, ref, basepath="/"):
    path = urlparse(ref).path
    if path.startswith("/"):
        basepath = normalize_basepath(basepath)
        if path == basepath.rstrip("/"):
            path = basepath
        if not path.startswith(basepath):
            # The link leaves this site, so no file in site_dir can serve it.
            return False
        target = os.path.join(site_dir, path[len(basepath):])
    else:
        target = os.path.join(page_dir, path)
    target = os.path.normpath(target)
    candidates = [target, os.path.join(target, "index.html"), target + ".html"]
    return any(os.path.isfile(c) for c in candidates)


def check_site(site_dir, basepath="/"):
    broken = []
    for root, _, files in os.walk(site_dir):
        for filename in files:
            if not filename.endswith(".html"):
                continue
            page_path = os.path.join(root, filename)
            with open(page_path, "r") as f:
                html = f.read()
            for ref in find_local_refs(html):
                if not resolve(site_dir, root, ref, basepath):
                    broken.append((os.path.relpath(page_path, site_dir), ref))
    return broken


def main():
    site_dir = sys.argv[1] if len(sys.argv) > 1 else "./docs"
    basepath = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_BASEPATH
    broken = check_site(site_dir, basepath)
    for page, ref in broken:
        print(f"BROKEN {page}: {ref}")
    if broken:
        print(f"{len(broken)} broken links in {site_dir}")
        sys.exit(1)
    print(f"All links in {site_dir} resolve for base path {basepath}")


if __name__ == "__main__":
    main()
