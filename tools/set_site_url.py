#!/usr/bin/env python3
"""Replace the placeholder site URL in sitemap.xml and robots.txt once hosting exists.
Usage: python3 tools/set_site_url.py https://USERNAME.github.io/fair-chance-local
(no trailing slash)"""
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv) != 2 or not sys.argv[1].startswith("http"): sys.exit(__doc__)
url = sys.argv[1].rstrip("/")
for f in ("sitemap.xml", "robots.txt"):
    p = os.path.join(ROOT, f); s = open(p).read()
    open(p, "w").write(s.replace("https://REPLACE-WITH-SITE-URL", url))
print("Updated sitemap.xml and robots.txt to", url)
