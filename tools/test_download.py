#!/usr/bin/env python3
# Copyright (C) 2026 Ga Hing Woo <gahing@gahingwoo.com>
#
# This program is free software; you can redistribute it and/or modify it under
# the terms of the GNU General Public License version 2 as published by the
# Free Software Foundation.
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License along with
# this program; if not, see <https://www.gnu.org/licenses/>.
"""The Download page's chooser in headless Chrome, on the built site.

    python3 tools/test_download.py [--root _site] [--shots DIR]

Serves the built site on localhost, chooses a board the way a visitor does
(a click on its row) and checks what assets/download.js shows: the result,
the address, the line a screen reader hears, and for a board that needs
U-Boot in its SPI flash the warning and its link to the board's Maskrom
steps, which the Boards page opens. The Chinese page is checked once too.

With --shots it also saves pictures of the Download page with that board
chosen and of the Boards page at its Maskrom steps, 390 and 1366 pixels
wide, in the light and the dark theme, for a person to look at.

Needs Chrome or Chromium (tools/browser.py finds it; CHROME names it).
Exits 1 when a check fails.
"""

import argparse
import functools
import http.server
import json
import os
import pathlib
import sys
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from browser import Page  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
FAILED = []


def check(what, ok, got=None):
    print("%s  %s%s" % ("ok  " if ok else "FAIL", what, "" if ok or got is None else ": %r" % (got,)))
    if not ok:
        FAILED.append(what)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def serve(root):
    handler = functools.partial(Quiet, directory=str(root))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, "http://127.0.0.1:%d" % server.server_address[1]


def probe(page, js):
    """What js gives on the page, or None when it throws: an element that is
    missing is a failed check, not a crash."""
    try:
        return page.evaluate(js)
    except RuntimeError:
        return None


def wait_for(page, js, timeout=10):
    deadline = time.time() + timeout
    while time.time() < deadline:
        if probe(page, js):
            return True
        time.sleep(0.1)
    return False


def boards_of(root):
    """The board that needs U-Boot in its SPI flash and one that does not,
    from the data the page carries."""
    html = (root / "download/index.html").read_text(encoding="utf-8")
    start = html.index('id="download-data">') + len('id="download-data">')
    data = json.loads(html[start:html.index("</script>", start)].replace("<\\/", "</"))
    spi = next(i["board"] for i in data["images"] if i.get("spi"))
    plain = next(i["board"] for i in data["images"] if not any(
        j.get("spi") for j in data["images"] if j["board"] == i["board"]))
    name = {b["id"]: b["name"] for b in data["boards"]}
    return spi, plain, name


def choose(page, board):
    page.evaluate("document.querySelector('#board-table tr[data-board=\"%s\"]').click()" % board)
    return wait_for(page, "!document.getElementById('result').hidden && "
                          "document.getElementById('dl-status').textContent.length > 0")


def test(base, root):
    spi, plain, name = boards_of(root)
    page = Page(1366, 900)
    try:
        page.open(base + "/download/")
        check("no result before a board is chosen", probe(page, "document.getElementById('result').hidden"))
        check("the status line is a polite live region",
              probe(page, "var s = document.getElementById('dl-status'); "
                          "s.getAttribute('aria-live') === 'polite' && s.getAttribute('role') === 'status' "
                          "&& !s.closest('[hidden]')"))

        check("choosing %s shows its file" % spi, choose(page, spi))
        got = probe(page, "document.getElementById('dl-name').textContent")
        check("the result names %s" % name[spi], name[spi] in (got or ""), got)
        got = probe(page, "location.search")
        check("the address names the board", "board=" + spi in (got or ""), got)
        got = probe(page, "document.getElementById('dl-status').textContent")
        check("the status line says the result", name[spi] in (got or "") and "SPI" in (got or ""), got)
        check("the SPI warning is shown", not probe(page, "document.getElementById('dl-spi').hidden"))
        got = probe(page, "document.getElementById('dl-spi-more').getAttribute('href')")
        check("How to write it leads to the Maskrom steps", got == "/boards/#%s-maskrom" % spi, got)
        got = probe(page, "Array.prototype.map.call(document.querySelectorAll('#dl-spi a'), "
                          "function (a) { return a.href; })")
        check("the SPI warning links the browser version",
              "https://roxora-os.github.io/imager/" in (got or ""), got)

        before = probe(page, "document.getElementById('dl-status').textContent")
        check("choosing %s shows its file" % plain, choose(page, plain))
        check("the SPI warning is gone", probe(page, "document.getElementById('dl-spi').hidden"))
        got = probe(page, "document.getElementById('dl-status').textContent")
        check("the status line changed with the board", got != before and name[plain] in (got or ""), got)

        page.open(base + "/boards/#%s-maskrom" % spi)
        check("the Boards page opens the board and its Maskrom steps", wait_for(
            page, "var d = document.getElementById('%s-maskrom'); "
                  "d && d.open && d.parentElement.closest('details').open" % spi))

        page.open(base + "/zh/download/?board=%s" % spi)
        check("the Chinese page shows the file", wait_for(
            page, "document.getElementById('dl-name').textContent.indexOf('适用于') === 0"))
        got = probe(page, "document.getElementById('dl-spi-more').getAttribute('href')")
        check("the Chinese link stays in Chinese", got == "/zh/boards/#%s-maskrom" % spi, got)
    finally:
        page.close()
    return spi


def shots(base, board, out):
    out.mkdir(parents=True, exist_ok=True)
    pages = [("download", "/download/?board=%s" % board, "result"),
             ("boards", "/boards/#%s-maskrom" % board, board)]
    for width in (390, 1366):
        for theme in ("light", "dark"):
            page = Page(width, 900 if width > 600 else 844)
            try:
                for name, path, at in pages:
                    page.open(base + path)
                    page.evaluate("document.documentElement.classList.toggle('pf-v6-theme-dark', %s)"
                                  % ("true" if theme == "dark" else "false"))
                    wait_for(page, "!!document.getElementById('%s')" % at)
                    page.evaluate("document.getElementById('%s').scrollIntoView()" % at)
                    time.sleep(0.5)
                    f = out / ("%s-%d-%s.png" % (name, width, theme))
                    page.shot(str(f))
                    print("shot  %s" % f)
            finally:
                page.close()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=str(ROOT / "_site"))
    ap.add_argument("--shots", help="directory for the pictures")
    args = ap.parse_args()
    root = pathlib.Path(args.root)
    server, base = serve(root)
    try:
        board = test(base, root)
        if args.shots:
            shots(base, board, pathlib.Path(args.shots))
    finally:
        server.shutdown()
    if FAILED:
        print("%d failed" % len(FAILED))
        return 1
    print("all passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
