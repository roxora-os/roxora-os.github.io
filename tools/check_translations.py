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
"""Say which Chinese documents are behind their English source.

content/zh/docs/<slug>.md is a translation of docs/<slug>.md in
roxora-os/build and names the commit it was translated from ("translated
from commit <sha>"). This asks GitHub for the newest commit that changed the
English document and prints a warning (a GitHub Actions annotation in CI)
for each translation that is older. It never fails the build: an older
translation is still a translation, and the site goes out with it.

    python3 tools/check_translations.py
"""

import json
import os
import pathlib
import re
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://api.github.com/repos/roxora-os/build/commits?path=docs/%s.md&per_page=1"


def newest(slug):
    req = urllib.request.Request(API % slug, headers={"User-Agent": "roxora-site-build",
                                                      "Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=60) as r:
        commits = json.loads(r.read())
    return commits[0]["sha"] if commits else None


def main():
    for f in sorted((ROOT / "content/zh/docs").glob("*.md")):
        slug = f.stem
        m = re.search(r"translated from commit ([0-9a-f]{7,40})", f.read_text(encoding="utf-8"))
        if not m:
            print("::warning file=%s::names no commit it was translated from" % f.relative_to(ROOT))
            continue
        try:
            sha = newest(slug)
        except OSError as e:
            print("%s: could not ask GitHub: %s" % (slug, e))
            continue
        if sha and not sha.startswith(m.group(1)):
            print("::warning file=%s::docs/%s.md changed after %s (now %s); the Chinese page is "
                  "behind the English one" % (f.relative_to(ROOT), slug, m.group(1), sha[:12]))
        else:
            print("%s: up to date with %s" % (slug, m.group(1)))


if __name__ == "__main__":
    main()
