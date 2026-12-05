#!/usr/bin/env python3
"""Add one new guide page.

Usage:
  python3 tools/add_page.py "Page title" "short-slug" "One-sentence description (about 150 characters)" "One-sentence intro"

It will:
  1. copy _template/guide-template.html to guides/<slug>.html with your title/description filled in
  2. add a card for it to guides/index.html and index.html (between the NEW-GUIDE-LINKS markers)
  3. add it to sitemap.xml
Then open the new file, write the content (sources required), and run:
  python3 tools/check_site.py
"""
import sys, re, os, datetime, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def main():
    if len(sys.argv) < 5:
        print(__doc__); sys.exit(1)
    title, slug, desc, intro = sys.argv[1:5]
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        sys.exit("slug must be lowercase letters, numbers, and hyphens")
    dest = os.path.join(ROOT, "guides", slug + ".html")
    if os.path.exists(dest): sys.exit("guides/%s.html already exists" % slug)
    today = datetime.date.today()
    long_ = today.strftime("%B %-d, %Y"); short = today.strftime("%b %Y")
    t = open(os.path.join(ROOT, "_template", "guide-template.html")).read()
    for k, v in {"{{TITLE}}": html.escape(title), "{{DESCRIPTION}}": html.escape(desc, quote=True),
                 "{{INTRO}}": html.escape(intro), "{{DATE_LONG}}": long_, "{{DATE_SHORT}}": short}.items():
        t = t.replace(k, v)
    open(dest, "w").write(t)
    def card(prefix):
        return '<li><a href="%s%s.html"><strong>%s</strong><span>%s</span></a></li>\n' % (prefix, slug, html.escape(title), html.escape(desc))
    for rel, marker, prefix in (("guides/index.html", "NEW-GUIDE-LINKS-GUIDES", ""), ("index.html", "NEW-GUIDE-LINKS-HOME", "guides/")):
        p = os.path.join(ROOT, rel); s = open(p).read()
        m = re.search(r'(<!-- %s:[^>]*-->\n<ul class="cards" id="new-guides">\n)' % marker, s)
        if not m: print("warning: marker not found in", rel); continue
        s = s[:m.end()] + card(prefix) + s[m.end():]
        open(p, "w").write(s)
    sp = os.path.join(ROOT, "sitemap.xml"); s = open(sp).read()
    entry = "  <url><loc>%s/guides/%s.html</loc><lastmod>%s</lastmod></url>\n" % (_base(s), slug, today.isoformat())
    s = s.replace("</urlset>", entry + "</urlset>"); open(sp, "w").write(s)
    import subprocess; subprocess.run([sys.executable, os.path.join(ROOT, "tools", "update_sw.py")])
    print("Created guides/%s.html. Next: write the content (every claim needs a linked source), then run tools/check_site.py" % slug)
def _base(sitemap_text):
    m = re.search(r"<loc>(.+?)</loc>", sitemap_text)
    return m.group(1).rstrip("/") if m else "https://REPLACE-WITH-SITE-URL"
if __name__ == "__main__": main()
