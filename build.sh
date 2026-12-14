# Build docs/ for joshestus.tech/static-site-gen/. Pass "/" to build for the site root.
python3 src/main.py "${1:-/static-site-gen/}"
