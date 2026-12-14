import os
import tempfile
import unittest

from checklinks import DEFAULT_BASEPATH, check_site, find_local_refs


class TestCheckLinks(unittest.TestCase):
    def test_find_local_refs_skips_external(self):
        html = '<a href="https://www.boot.dev">x</a><img src="/images/a.png"><a href="/blog/tom">y</a>'
        self.assertEqual(find_local_refs(html), ["/images/a.png", "/blog/tom"])

    def test_check_site_finds_broken_and_good_links(self):
        with tempfile.TemporaryDirectory() as site:
            os.makedirs(os.path.join(site, "blog", "tom"))
            with open(os.path.join(site, "blog", "tom", "index.html"), "w") as f:
                f.write("<p>tom</p>")
            with open(os.path.join(site, "index.html"), "w") as f:
                f.write('<a href="/blog/tom">ok</a><link href="/static-site-gen/index.css">')
            self.assertEqual(
                check_site(site),
                [("index.html", "/static-site-gen/index.css")],
            )

    def test_check_site_with_basepath(self):
        with tempfile.TemporaryDirectory() as site:
            os.makedirs(os.path.join(site, "blog", "tom"))
            with open(os.path.join(site, "blog", "tom", "index.html"), "w") as f:
                f.write("<p>tom</p>")
            with open(os.path.join(site, "index.css"), "w") as f:
                f.write("")
            with open(os.path.join(site, "index.html"), "w") as f:
                f.write(
                    '<link href="/static-site-gen/index.css">'
                    '<a href="/static-site-gen/blog/tom">ok</a>'
                    '<a href="/static-site-gen">home</a>'
                    '<a href="/blog/tom">wrong base</a>'
                )
            self.assertEqual(
                check_site(site, "/static-site-gen/"),
                [("index.html", "/blog/tom")],
            )

    def test_built_site_has_no_broken_links(self):
        docs = os.path.join(os.path.dirname(__file__), "..", "docs")
        if not os.path.isdir(docs):
            self.skipTest("docs/ is not built")
        self.assertEqual(check_site(docs, DEFAULT_BASEPATH), [])


if __name__ == "__main__":
    unittest.main()
