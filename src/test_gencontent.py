import os
import tempfile
import unittest

from gencontent import extract_description, extract_title, generate_page


class TestExtractTitle(unittest.TestCase):
    def test_eq(self):
        actual = extract_title("# This is a title")
        self.assertEqual(actual, "This is a title")

    def test_eq_double(self):
        actual = extract_title(
            """
# This is a title

# This is a second title that should be ignored
"""
        )
        self.assertEqual(actual, "This is a title")

    def test_eq_long(self):
        actual = extract_title(
            """
# title

this is a bunch

of text

- and
- a
- list
"""
        )
        self.assertEqual(actual, "title")

    def test_none(self):
        try:
            extract_title(
                """
no title
"""
            )
            self.fail("Should have raised an exception")
        except Exception:
            pass

    def test_extract_description_skips_non_paragraphs(self):
        md = """# Title

[< Back Home](/)

![Photo](/images/a.webp)

> Quote line

Here is **bold** and [a link](https://example.com).
"""
        self.assertEqual(
            extract_description(md, "Title"),
            "Here is bold and a link.",
        )

    def test_extract_description_fallback(self):
        self.assertEqual(extract_description("# Only Title", "Only Title"), "Only Title")

    def test_generate_page_omits_aria_current_on_404(self):
        with tempfile.TemporaryDirectory() as tmp:
            md_path = os.path.join(tmp, "404.md")
            tpl_path = os.path.join(tmp, "template.html")
            out_404 = os.path.join(tmp, "404.html")
            out_index = os.path.join(tmp, "index.html")
            with open(md_path, "w") as f:
                f.write("# Page not found\n\nMissing page.\n")
            with open(tpl_path, "w") as f:
                f.write(
                    '<title>{{ Title }}</title>'
                    '<meta name="description" content="{{ Description }}">'
                    '<a href="https://joshestus.tech/#projects"{{ ProjectsCurrent }}>Projects</a>'
                    '{{ Content }}'
                )
            generate_page(md_path, tpl_path, out_404, "/static-site-gen/")
            generate_page(md_path, tpl_path, out_index, "/static-site-gen/")
            with open(out_404) as f:
                html_404 = f.read()
            with open(out_index) as f:
                html_index = f.read()
            self.assertNotIn('aria-current="page"', html_404)
            self.assertIn('aria-current="page"', html_index)
            self.assertIn('content="Missing page."', html_404)


if __name__ == "__main__":
    unittest.main()
