import html as html_lib
import os
import re
from pathlib import Path
from blockparse import markdown_to_html_node


def generate_page(from_path, template_path, dest_path, basepath):
    print(f" * {from_path} {template_path} -> {dest_path}")
    with open(from_path, "r") as from_file:
        markdown_content = from_file.read()

    with open(template_path, "r") as template_file:
        template = template_file.read()

    node = markdown_to_html_node(markdown_content)
    html = node.to_html()

    title = extract_title(markdown_content)
    description = extract_description(markdown_content, title)
    is_not_found = os.path.basename(str(dest_path)) == "404.html"
    projects_current = "" if is_not_found else ' aria-current="page"'

    template = template.replace("{{ Title }}", html_lib.escape(title))
    template = template.replace("{{ Description }}", html_lib.escape(description, quote=True))
    template = template.replace("{{ ProjectsCurrent }}", projects_current)
    template = template.replace("{{ Content }}", html)
    template = template.replace('href="/', f'href="{basepath}')
    template = template.replace('src="/', f'src="{basepath}')

    dest_dir_path = os.path.dirname(dest_path)
    if dest_dir_path != "":
        os.makedirs(dest_dir_path, exist_ok=True)
    with open(dest_path, "w") as to_file:
        to_file.write(template)


def extract_title(md):
    lines = md.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:]
    raise ValueError("no title found")


def extract_description(md, fallback="", max_length=160):
    blocks = [b.strip() for b in md.split("\n\n") if b.strip()]
    for block in blocks:
        if block.startswith(("#", ">", "```", "- ", "* ")):
            continue
        if re.match(r"^\d+\.\s", block):
            continue
        if re.fullmatch(r"!\[[^\]]*\]\([^)]*\)", block):
            continue
        if re.fullmatch(r"\[[^\]]*\]\([^)]*\)", block):
            continue

        text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", block)
        text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
        text = re.sub(r"[`*_]", "", text)
        text = re.sub(r"\s+", " ", text).strip()
        if not text:
            continue
        if len(text) > max_length:
            cut = text[: max_length - 3].rsplit(" ", 1)[0]
            text = (cut if cut else text[: max_length - 3]) + "..."
        return text
    return fallback


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for filename in os.listdir(dir_path_content):
        content_path = os.path.join(dir_path_content, filename)
        dest_path = os.path.join(dest_dir_path, filename)
        if os.path.isfile(content_path):
            dest_path = Path(dest_path).with_suffix(".html")
            print(f" * {content_path} -> {dest_path}")
            generate_page(content_path, template_path, dest_path, basepath)
        else:
            generate_pages_recursive(content_path, template_path, dest_path, basepath)