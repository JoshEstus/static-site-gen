# Build docs/ and preview it at http://localhost:8888/static-site-gen/
./build.sh
preview_dir="$(mktemp -d)"
ln -s "$(pwd)/docs" "$preview_dir/static-site-gen"
echo "Preview: http://localhost:8888/static-site-gen/"
cd "$preview_dir" && python3 -m http.server 8888
