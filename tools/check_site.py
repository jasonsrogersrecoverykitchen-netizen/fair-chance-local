#!/usr/bin/env python3
"""Basic checks before publishing. Usage: python3 tools/check_site.py [--external]
- every internal link/asset exists
- every page has a <title>, a meta description, and (guides) a Sources list
- lists every remaining affiliate placeholder (href="#AFFILIATE-...") -- these MUST be replaced with real links, or removed, before publishing
- optional --external: HTTP-check external links (needs network)"""
import os, re, sys, glob, urllib.request, urllib.error
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pages = [p for p in glob.glob(os.path.join(ROOT, "**/*.html"), recursive=True) if "_template" not in p]
problems = 0; ext = set(); placeholders = []
for p in sorted(pages):
    rel = os.path.relpath(p, ROOT); s = open(p).read()
    if "<title>" not in s: print("NO TITLE:", rel); problems += 1
    if 'name="description"' not in s: print("NO META DESCRIPTION:", rel); problems += 1
    if rel.startswith("guides/") and rel != "guides/index.html" and 'id="sources"' not in s:
        print("NO SOURCES SECTION:", rel); problems += 1
    for m in re.finditer(r'(?:href|src)="([^"]+)"', s):
        u = m.group(1)
        if u.startswith("#AFFILIATE"): placeholders.append((rel, u)); continue
        if u.startswith(("http://", "https://")): ext.add(u); continue
        if u.startswith(("mailto:", "tel:", "#")): continue
        path = os.path.normpath(os.path.join(os.path.dirname(p), u.split("#")[0].split("?")[0]))
        if not os.path.exists(path): print("BROKEN INTERNAL LINK:", rel, "->", u); problems += 1
print("\nAffiliate placeholders still in the site (%d):" % len(placeholders))
for r, u in placeholders: print("  ", r, u)
if "--external" in sys.argv:
    bad = 0
    for u in sorted(ext):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            code = urllib.request.urlopen(req, timeout=20).status
        except urllib.error.HTTPError as e: code = e.code
        except Exception as e: code = str(e)[:40]
        if code != 200: print("EXTERNAL", code, u); bad += 1
    print("External links checked: %d, not-200: %d (403/429 can just mean the site blocks scripts)" % (len(ext), bad))
print("\n%d problem(s) found." % problems)
sys.exit(1 if problems else 0)
