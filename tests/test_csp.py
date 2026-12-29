#!/usr/bin/env python3
"""KAT-2026-047: hash-pinned CSP regression test (offline).

Recomputes the sha256 of every inline <script>/<style> block exactly
as a browser does (raw text between the tags) and asserts the CSP
meta pins exactly those hashes — no 'unsafe-inline', no
'unsafe-hashes', no inline style attributes, connect-src 'none'.
Any edit to a script/style block without re-pinning fails here.
"""
import base64
import hashlib
import os
import re
import sys

path = os.path.join(os.path.dirname(__file__), "..", "kat-paper-wallet.html")
html = open(path, encoding="utf-8").read()

m = re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]*)">',
              html)
assert m, "CSP meta missing"
csp = m.group(1)
assert "unsafe-inline" not in csp, csp
assert "unsafe-hashes" not in csp, csp
assert "connect-src 'none'" in csp, csp
assert "default-src 'none'" in csp, csp
assert "style-src-attr 'none'" in csp, csp


def pinned(tag):
    blocks = re.findall(r"<%s>(.*?)</%s>" % (tag, tag), html, re.S)
    return ["'sha256-%s'" % base64.b64encode(
        hashlib.sha256(b.encode()).digest()).decode() for b in blocks]


directives = dict(
    (d.strip().split(" ", 1) + [""])[:2] if " " in d.strip()
    else (d.strip(), "")
    for d in csp.split(";") if d.strip())
for tag, directive in (("script", "script-src"), ("style", "style-src")):
    expected = pinned(tag)
    assert expected, "no inline %s blocks found" % tag
    actual = directives[directive].split()
    assert actual == expected, (
        "%s pins %r but blocks hash to %r — re-pin the CSP"
        % (directive, actual, expected))

# No inline style attributes / event handlers outside script blocks.
static = re.sub(r"<script>.*?</script>", "", html, flags=re.S)
assert ' style="' not in static, "inline style attribute in static HTML"
assert not re.search(r"\son(click|change|input|submit|load)\s*=", static), \
    "inline event handler in static HTML"

print("PASS hash-pinned CSP: %d script + %d style hashes pinned, "
      "no unsafe-inline (KAT-2026-047)"
      % (len(pinned("script")), len(pinned("style"))))
