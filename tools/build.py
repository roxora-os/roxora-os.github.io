#!/usr/bin/env python3
# Copyright (C) 2026 Jiaxing Hu <gahing@gahingwoo.com>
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
"""Render the site into _site/.

Some pages are fragments in content/<slug>.html holding cards; the rest are
generated from what tools/fetch_upstream.py put in cache/upstream/: the
release catalogs (Download, the Raspberry Pi Imager file), boards.conf
(Boards) and docs/*.md of roxora-os/build (Docs). Each is wrapped in the shell
every page shares (PatternFly's page, masthead, sidebar and the "on this
page" rail) and written as <dir>/index.html. The rail is built from the cards
themselves, so a card added to a fragment appears in it without anything else
being edited.

The code is split by what it renders: markup.py has the pieces of markup
and the constants, shell.py the shell and the search records, docs.py the
documents, page_home.py, page_download.py, page_boards.py and page_imager.py
a page each, and this file the build itself.

    python3 tools/fetch_upstream.py
    python3 tools/build.py

Writes _site/: the pages, 404.html, os_list.json, sitemap.xml, robots.txt and
a copy of assets/. Needs markdown-it-py (pip install -r tools/requirements.txt).

A build from sample release data (a catalog carrying "_sample", which
fetch_upstream.py --sample produces) goes to output/sample-site/ instead and
never to _site/, which is what the workflow deploys.

Adapted from mabc-ws's build script; the shell is the one gahingwoo.com and
mabc-ws run. The brand files in assets/brand/ are copies from roxora-os/design.
"""

import hashlib
import json
import pathlib
import re
import shutil
import sys
from datetime import datetime, timezone

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import boards as boards_conf  # noqa: E402
import os_list  # noqa: E402
import page_boards  # noqa: E402
import page_download  # noqa: E402
import page_home  # noqa: E402
import page_imager  # noqa: E402
import markup  # noqa: E402
from docs import DOC_SUMMARY, doc_title, link_list, render_doc, render_docs_index  # noqa: E402
from markup import (AUTHOR, AUTHOR_CODE, BUILD_REPO, CONTENT, EMAIL, IMAGER_REPO, LANGS,  # noqa: E402
                    NAME, OS_LIST_URL, ROOT, SITE, SOURCE, TAGLINE, UPSTREAM, T, and_list, esc,
                    link, nobreak, set_lang)
from shell import (FOOTER_DOCS, FOOTER_PAGES, SHELL, SITE_PAGES, cards, foot_links,  # noqa: E402
                   doc_section, page_head, render_nav, render_rail, search_records,
                   translate_shell)

# The Chinese site's own sources: content/zh/<slug>.html for the fragments,
# and content/zh/docs/<slug>.md for the documents of roxora-os/build that
# have been translated. A document without a translation is only in
# English; the Chinese Docs page links it and says so.
ZH_CONTENT = CONTENT / "zh"


GLOBE = ('<svg class="pf-v6-svg" viewBox="0 0 512 512" fill="currentColor" aria-hidden="true" '
         'role="img" width="1em" height="1em"><path d="M336.5 160C322 70.7 287.8 8 248 8s-74 62.7-88.5 '
         '152h177zM152 256c0 22.2 1.2 43.5 3.3 64h185.3c2.1-20.5 3.3-41.8 3.3-64s-1.2-43.5-3.3-64H155.3c-2.1 '
         '20.5-3.3 41.8-3.3 64zm324.7-96c-28.6-67.9-86.5-120.4-158-141.6 24.4 33.8 41.2 84.7 50 '
         '141.6h108zM177.2 18.4C105.8 39.6 47.8 92.1 19.3 160h108c8.7-56.9 25.5-107.8 49.9-141.6zM487.4 '
         '192H372.7c2.1 21 3.3 42.5 3.3 64s-1.2 43-3.3 64h114.6c5.5-20.5 8.6-41.8 8.6-64s-3.1-43.5-8.5-64zM120 '
         '256c0-21.5 1.2-43 3.3-64H8.6C3.2 212.5 0 233.8 0 256s3.2 43.5 8.6 64h114.6c-2-21-3.2-42.5-3.2-64zm39.5 '
         '96c14.5 89.3 48.7 152 88.5 152s74-62.7 88.5-152h-177zm159.3 141.6c71.4-21.2 129.4-73.7 158-141.6h-108c-8.8 '
         '56.9-25.6 107.8-50 141.6zM19.3 352c28.6 67.9 86.5 120.4 158 141.6-24.4-33.8-41.2-84.7-50-141.6h-108z"/></svg>')

# Pages laid out as landing pages (tools/markup.py, landing_sheet).
LANDING = {"", "roxora-imager"}
# Scripts only one page needs, after site.js.
PAGE_SCRIPTS = {"roxora-imager": ["/assets/imager.js"],
                "download": ["/assets/board-filter.js", "/assets/download.js"],
                "boards": ["/assets/board-filter.js"]}


def read_boards():
    path = UPSTREAM / "boards.conf"
    return boards_conf.parse(path.read_text(encoding="utf-8"), "boards.conf")


def read_imager():
    f = UPSTREAM / "imager.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else None


def read_releases():
    return json.loads((UPSTREAM / "releases.json").read_text(encoding="utf-8"))


def read_synced():
    """When fetch_upstream.py read GitHub, for the subtitles of Download and
    Boards, so that a stale page says so."""
    f = UPSTREAM / "synced.json"
    if not f.is_file():
        return None
    when = datetime.strptime(json.loads(f.read_text(encoding="utf-8"))["synced"], "%Y-%m-%d %H:%M")
    return T("Synced from GitHub %s, %s UTC") % (markup.date(when.strftime("%Y-%m-%d")),
                                                  when.strftime("%H:%M"))


def localize(page, have):
    """Links to the site's own pages lead to the same language's copy when
    there is one: /download/ is /zh/download/ in the Chinese site. Assets,
    the catalog and pages that are only in English are left alone."""
    pre = markup.prefix()
    if not pre:
        return page

    def sub(m):
        path = m.group(2).split("#")[0].split("?")[0]
        if path.startswith("/") and pre + path in have:
            return m.group(1) + pre + m.group(2)
        return m.group(0)

    def tag(m):
        # A link that names its language (hreflang) leads to that language
        # on purpose: the switch, or "the English version governs".
        if "hreflang=" in m.group(0):
            return m.group(0)
        return re.sub(r'(\bhref=")(/[^"]*)', sub, m.group(0))
    return re.sub(r"<[a-z][^>]*>", tag, page)


def build():
    sample_flag = "--sample" in sys.argv[1:]
    if not (UPSTREAM / "releases.json").is_file():
        sys.exit("no cache/upstream/: run tools/fetch_upstream.py first")
    boards = read_boards()
    catalogs = read_releases()
    # Catalogs written before images[].vendor existed: the maker is the first
    # word of the board's name, as boards.conf's own fallback has it.
    for c in catalogs:
        for img in c["images"]:
            img.setdefault("vendor", img["board_name"].split()[0])
    synced = read_synced()
    sample = sample_flag or any("_sample" in c for c in catalogs)
    out_dir = ROOT / ("output/sample-site" if sample else "_site")
    if sample:
        print("SAMPLE release data: writing %s, not _site/" % out_dir.relative_to(ROOT))

    version_file = ROOT / "assets/patternfly/VERSION"
    pf_version = "PatternFly 6"
    if version_file.is_file():
        first = version_file.read_text(encoding="utf-8").splitlines()[0]
        pf_version = "PatternFly " + first.rsplit(" ", 1)[-1]
    built = datetime.now(timezone.utc)

    docs = []
    names = sorted(p.name for p in (UPSTREAM / "docs").glob("*.md"))
    for n in names:
        text = (UPSTREAM / "docs" / n).read_text(encoding="utf-8")
        docs.append((n[:-3], doc_title(text, n[:-3]), text))

    generated = {
        "{{os-list-url}}": esc(OS_LIST_URL),
    }

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)
    shutil.copytree(ROOT / "assets", out_dir / "assets")

    # A file edited in place is the one thing a browser will go on serving from
    # its cache for a week. Every /assets/ URL in a built page gets a hash of
    # that file's own contents appended, so a changed file is a different URL
    # and an unchanged one keeps being served from the cache.
    seen = {}

    def stamp(match):
        path = match.group(0).lstrip("/")
        if path not in seen:
            f = out_dir / path
            if not f.is_file():
                sys.exit("%s is referenced but does not exist" % match.group(0))
            seen[path] = hashlib.sha256(f.read_bytes()).hexdigest()[:8]
        return "%s?v=%s" % (match.group(0), seen[path])

    ASSET = re.compile(r"/assets/[A-Za-z0-9._/-]+\.[A-Za-z0-9]+")

    def site_pages(lang):
        """(output dir, nav item, heading, subtitle, description, page head
        action, body) of every page in this language."""
        set_lang(lang)
        zh = lang != "en"

        def at(slug):
            """The page's directory in this language."""
            return ("zh/" + slug if slug else "zh") if zh else slug
        # The documents in this language: the English ones from the build
        # repository, or the translations kept here.
        if zh:
            mine = []
            for slug, _title, _text in docs:
                f = ZH_CONTENT / "docs" / (slug + ".md")
                if f.is_file():
                    text = f.read_text(encoding="utf-8")
                    mine.append((slug, doc_title(text, slug), text))
        else:
            mine = docs
        titles = {slug: title for slug, title, _ in mine}
        # A link from a document to one that is only in English opens the
        # English page, under its English title.
        # The Chinese site names it in Chinese and marks it as English.
        link_titles = {slug: markup.doc_name(title) for slug, title, _ in docs}
        link_titles.update(titles)
        synced = read_synced()

        def fragment(slug):
            src = (ZH_CONTENT if zh else CONTENT) / (slug + ".html")
            text = src.read_text(encoding="utf-8").rstrip()
            values = dict(generated)
            values["{{board-names}}"] = esc(and_list(dict.fromkeys(markup.board_name(b["name"])
                                                                   for b in boards)))
            for key, value in values.items():
                text = text.replace(key, value)
            left = re.findall(r"\{\{[a-z-]+\}\}", text)
            if left:
                sys.exit("%s: unknown %s" % (src.relative_to(ROOT), ", ".join(left)))
            return text

        def with_synced(subtitle):
            return (subtitle, synced) if synced else subtitle

        pages = []
        pages.append((at(""), "/", NAME, T("Plain Ubuntu for Rockchip boards"), T(TAGLINE),
                      None, page_home.render(boards, catalogs, downloadable)))
        download_body, _ = page_download.render(catalogs)
        pages.append((at("download"), "/download/", T("Download"),
                      with_synced(page_download.subtitle(catalogs)),
                      T("Download Roxora images, with their sizes, checksums and test status."),
                      (T("All releases"), BUILD_REPO + "/releases"), download_body))
        pages.append((at("roxora-imager"), "/roxora-imager/", "Roxora Imager",
                      with_synced(page_imager.subtitle(imager)),
                      T("Download Roxora Imager, the app that downloads, checks and writes "
                        "Roxora images."), (T("All releases"), IMAGER_REPO + "/releases"),
                      page_imager.render(imager)))
        pages.append((at("boards"), "/boards/", T("Boards"),
                      with_synced(T("%d boards, %d images") % (
                          len(dict.fromkeys(b["board"] for b in boards)), len(boards))),
                      T("The boards Roxora builds images for, with kernel branch, Ubuntu "
                        "release and test status."), None, page_boards.render(boards, downloadable)))
        pages.append((at("rpi-imager"), "/rpi-imager/", "Raspberry Pi Imager",
                      T("Writing Roxora with Imager"),
                      T("How to point Raspberry Pi Imager at the Roxora repository file to write "
                        "Roxora images."), None, fragment("rpi-imager")))
        pages.append((at("docs"), "/docs/", T("Docs"), T("From the build repository"),
                      T("Roxora documentation, rendered from the build repository."), None,
                      render_docs_index(docs, titles, link_titles)))
        for slug, title, text in mine:
            if slug == "faq":
                continue
            pages.append((at("docs/" + slug), "/docs/", title,
                          T(DOC_SUMMARY[slug]) if slug in DOC_SUMMARY else None,
                          T("%s: Roxora documentation.") % title,
                          (T("Source"), "%s/blob/main/docs/%s.md" % (BUILD_REPO, slug)),
                          render_doc(text, link_titles)))
        # One FAQ: docs/faq.md of the build repository. Until it exists there
        # is no FAQ page, rather than a second copy kept here.
        faq = next((d for d in mine if d[0] == "faq"), None)
        if faq:
            pages.append((at("faq"), "/faq/", T("FAQ"), T("Questions people ask about Roxora"),
                          T("Questions people ask about Roxora, answered."),
                          (T("Source"), "%s/blob/main/docs/faq.md" % BUILD_REPO),
                          render_doc(faq[2], link_titles)))
        pages.append((at("about"), "/about/", T("About"), T("Who makes Roxora and how to reach them"),
                      T("Who makes Roxora, how to reach them, and the licence."), None,
                      fragment("about")))
        pages.append((at("privacy"), "/privacy/", T("Privacy policy"),
                      T("The website and Roxora Imager"),
                      T("What the Roxora website and Roxora Imager fetch, from where, and what "
                        "they keep."), None, fragment("privacy")))
        pages.append((at("code-signing"), "/code-signing/", T("Code signing policy"),
                      "Roxora Imager", T("Who may sign Roxora Imager, what is signed, and how."), None,
                      fragment("code-signing")))
        return pages

    # The boards the Download page has images for: the other pages link a
    # board to its download only when there is one.
    downloadable = {i["board"] for c in page_download.offered(catalogs) for i in c["images"]}
    imager = read_imager()

    by_lang = {lang: site_pages(lang) for lang in LANGS}
    have = {"/" + (d + "/" if d else "") for pages in by_lang.values() for d, *_ in pages}

    def counterpart(href, lang):
        """The address of this page in the other language, or None."""
        en = href[len(LANGS[lang][1]):] if lang != "en" else href
        return {code: LANGS[code][1] + en for code in LANGS if LANGS[code][1] + en in have}

    def render(directory, current, heading, subtitle, description, action, body, lang, about):
        set_lang(lang)
        base = re.sub(r"^zh(/|$)", "", directory) if lang != "en" else directory
        landing = base in LANDING
        rail = cards(body)
        href = "/" + (directory + "/" if directory else "")
        pairs = counterpart(href, lang)
        alternates = ""
        if len(pairs) > 1:
            alternates = "".join('<link rel="alternate" hreflang="%s" href="%s%s">\n'
                                 % (LANGS[code][0], SITE, h) for code, h in pairs.items())
            alternates += '<link rel="alternate" hreflang="x-default" href="%s%s">\n' % (SITE, pairs["en"])
        other = "zh" if lang == "en" else "en"
        switch_to = pairs.get(other) or (LANGS[other][1] + "/docs/" if "/docs/" in href
                                         else LANGS[other][1] + "/")
        lang_switch = (
            '      <a class="pf-v6-c-button pf-m-plain lang-switch" href="{{lang-switch}}" hreflang="%s" lang="%s" '
            'aria-label="%s" title="%s"><span class="pf-v6-c-button__icon pf-m-start">%s</span>'
            '<span class="pf-v6-c-button__text"><span class="lang-long">%s</span>'
            '<span class="lang-short" aria-hidden="true">%s</span></span></a>\n'
            % (LANGS[other][0], LANGS[other][0],
               esc(LANGS[other][2] if other == "zh" else "English"),
               esc("切换到中文" if other == "zh" else "Read this page in English"),
               GLOBE, esc(LANGS[other][2]), "\u4e2d" if other == "zh" else "EN"))
        base = re.sub(r"^zh(/|$)", "", directory) if lang != "en" else directory
        page_scripts = PAGE_SCRIPTS.get(base, [])
        out = translate_shell(SHELL) % dict(
            title=esc(NAME if base == "" else "%s | %s" % (heading, NAME)),
            description=esc(description),
            canonical=SITE + href, site=SITE, name=NAME, email=EMAIL, source=SOURCE,
            build_repo=BUILD_REPO, author=esc(AUTHOR), year=built.year,
            tagline=esc(T(TAGLINE)), lang=LANGS[lang][0],
            og_locale="zh_CN" if lang == "zh" else "en_US", alternates=alternates,
            lang_switch=lang_switch,
            search_index="/assets/search-index%s.json" % ("" if lang == "en" else "." + lang),
            issues='<a href="%s/issues" class="nowrap">roxora-os/build</a>' % BUILD_REPO,
            pf_css="/assets/patternfly/patternfly-site.css", site_css="/assets/site.css",
            site_js="/assets/site.js", aboutrows=about,
            page_js="".join('<script src="%s"></script>\n' % src for src in page_scripts),
            noindex='<meta name="robots" content="noindex">\n' if (sample or base == "404") else "",
            nav=render_nav(current, have),
            # A landing page's sections are its own and it has no page head.
            # Its Hero carries the page's one primary action, so the
            # masthead's Download, which is for the Roxora images, does not
            # stand beside it.
            sections=nobreak(body) if landing else doc_section(
                esc(heading), render_rail(rail), page_head(heading, subtitle, action),
                nobreak(body)),
            maincls="landing" if landing else "doc-page" + (" with-rail" if rail else ""),
            download_btn="" if landing or base == "download" else (
                '      <a class="pf-v6-c-button pf-m-primary masthead-give" href="/download/">'
                '<span class="pf-v6-c-button__text">%s</span></a>\n' % esc(T("Download"))),
            foot_pages=foot_links([(label, h) for label, h in FOOTER_PAGES if h in have]),
            foot_docs=foot_links([(label, h) for label, h in FOOTER_DOCS if h in have]))
        # The switch leads to the other language, so it is not localized.
        out = localize(out, have).replace("{{lang-switch}}", switch_to)
        # The og:image is an absolute URL on this site; stamp it too.
        out = ASSET.sub(stamp, out)
        return href, out

    def about_rows():
        # What the site is made of and what it does with a reader, for the
        # About this site dialog, as gahingwoo.com lists it.
        return "\n".join(
            '        <div class="pf-v6-c-description-list__group">'
            '<dt class="pf-v6-c-description-list__term">'
            '<span class="pf-v6-c-description-list__text">%s</span></dt>'
            '<dd class="pf-v6-c-description-list__description">'
            '<div class="pf-v6-c-description-list__text">%s</div></dd></div>'
            % (esc(T(term)), value) for term, value in [
                ("Design system", esc(pf_version)),
                ("Analytics", esc(T("None. Your visit is not counted."))),
                ("Loaded from elsewhere", esc(T("Nothing. Fonts, styles and scripts are served from this domain."))),
                ("Kept on your device", esc(T("Your light or dark choice. Nothing else."))),
                ("Search", esc(T("Runs in your browser. What you type is not sent anywhere."))),
                ("Licence", esc(T("GPL-2.0, the code only."))),
                ("Built", esc(built.strftime("%Y-%m-%d %H:%M UTC"))),
                ("Made by", link(AUTHOR_CODE, AUTHOR)),
                ("Source", link(SOURCE, SOURCE.replace("https://", ""))),
            ])

    written = []
    for lang, pages in by_lang.items():
        set_lang(lang)
        about = about_rows()
        # The search index is written before the pages, so the hash appended
        # to its URL in the masthead is the hash of the file the reader will
        # fetch. One per language: a search finds the pages of its own.
        records = []
        for directory, _current, heading, _sub, _desc, _action, body in pages:
            records += search_records(directory, "/" + (directory + "/" if directory else ""),
                                      heading, localize(body, have))
        (out_dir / ("assets/search-index%s.json" % ("" if lang == "en" else "." + lang))).write_text(
            json.dumps(records, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
        for page in pages:
            href, out = render(*page, lang=lang, about=about)
            directory = page[0]
            target = out_dir / directory / "index.html" if directory else out_dir / "index.html"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(out, encoding="utf-8")
            written.append(href)

    if markup.MISSING:
        sys.exit("tools/zh_cn.py has no Chinese for:\n" + "\n".join(
            "  %r" % t for t in sorted(markup.MISSING)))

    # GitHub Pages serves one 404.html for every address, so it is in
    # English with a line in Chinese pointing at the Chinese site.
    set_lang("en")
    _, out = render("404", None, "Page not found", "No page at this address",
                    "This page does not exist.", None,
                    '<div class="pf-v6-c-card">\n'
                    '  <div class="pf-v6-c-card__body"><div class="pf-v6-c-content">'
                    "<p>The link may be old, or the address mistyped. These are the pages "
                    "of this site; the %s holds everything else.</p>"
                    '<p lang="zh-CN">找不到这个页面。'
                    '<a href="/zh/" hreflang="zh-CN">中文首页</a></p></div>\n'
                    '<div class="pf-v6-u-mt-lg">%s</div></div>\n</div>'
                    % (link(BUILD_REPO, "build repository"),
                       link_list([row for row in SITE_PAGES if row[1] in have])),
                    lang="en", about=about_rows())
    (out_dir / "404.html").write_text(out, encoding="utf-8")

    # The catalogs, at stable addresses on this site. A release asset on
    # GitHub is served without CORS headers, so a browser page (the web
    # flasher) cannot read roxora-catalog.json from the release itself;
    # GitHub Pages serves these with Access-Control-Allow-Origin: *.
    cat_dir = out_dir / "catalog"
    cat_dir.mkdir()
    for c in catalogs:
        (cat_dir / (c["release"]["tag"] + ".json")).write_text(
            json.dumps(c, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if catalogs:
        (cat_dir / "latest.json").write_text(
            json.dumps(catalogs[0], indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (cat_dir / "index.json").write_text(json.dumps({
        "schema": 1,
        "latest": catalogs[0]["release"]["tag"] if catalogs else None,
        "releases": [{
            "tag": c["release"]["tag"], "version": c["release"]["version"],
            "date": c["release"]["date"], "prerelease": c["release"]["prerelease"],
            "catalog": "%s/catalog/%s.json" % (SITE, c["release"]["tag"]),
        } for c in catalogs],
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    doc = os_list.make(catalogs, boards, SITE)
    (out_dir / "os_list.json").write_text(
        json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    today = built.date().isoformat()
    (out_dir / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join("  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>"
                    % (SITE, href, today) for href in written)
        + "\n</urlset>\n", encoding="utf-8")
    (out_dir / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE, encoding="utf-8")
    # GitHub Pages would otherwise run the output through Jekyll.
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    for href in written:
        print(href)
    print("404.html, os_list.json (%d images), catalog/ (%d releases%s), sitemap.xml, "
          "robots.txt -> %s" % (len(doc["os_list"]), len(catalogs),
                                ", latest.json" if catalogs else ", no latest.json",
                                out_dir.relative_to(ROOT)))


if __name__ == "__main__":
    build()
