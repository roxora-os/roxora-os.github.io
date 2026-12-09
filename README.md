# roxora-os.github.io

The Roxora website, served at https://roxora-os.github.io.

Download, Boards, Docs, FAQ, the release catalogs (`/catalog/`) and the
Raspberry Pi Imager repository file (`os_list.json`) are generated from
[roxora-os/build](https://github.com/roxora-os/build) when the site is built:
its releases, `boards.conf` and `docs/*.md`. The other pages are fragments in
`content/`. The workflow in `.github/workflows/site.yml` builds and deploys on
every push to `main`, every hour, and on a `repository_dispatch` of type
`build-updated` sent by the build repository.

## Pages

Download is a chooser, after Roxora Imager's steps: the board, then the Ubuntu
version, the desktop and the kernel, then the one file. A link can name the
choice:

    /download/?board=radxa-rock-4d&ubuntu=26.04&flavor=cli&kernel=edge&release=2026.11.3

Only `board` is needed; the rest default to the newest release, the newest
Ubuntu LTS, the command line image and the edge kernel. Without JavaScript the
page lists every file of the newest release instead. Boards and Roxora Imager
fold their details behind `<details>`, which needs no script. The Download
page's board step and the Boards page share one search and vendor filter
(`assets/board-filter.js`); without JavaScript the whole list shows.

`tools/build.py` writes the site. The pages it generates have a module each
(`tools/page_home.py`, `page_download.py`, `page_boards.py`, `page_imager.py`);
`markup.py` holds the shared pieces of markup, `shell.py` the page shell and
`docs.py` the rendering of the build repository's documents.

## Languages

The site is in English at `/` and in Simplified Chinese under `/zh/`. Every
page is rendered once per language from the same generators; a page's
links lead to the same language's copy, each page names its other language
with `hreflang`, and the masthead has a switch to it. The download data
(`/catalog/`, `os_list.json`) is shared.

- The generators' words are keyed by their English text and translated in
  `tools/zh_cn.py`, using the terms of Roxora Imager's own Chinese. A text
  with no Chinese stops the build and is listed.
- The fragments of `content/` have their Chinese in `content/zh/`.
- Documents of the build repository that have been translated are in
  `content/zh/docs/<slug>.md` (now `install.md` and `faq.md`); their
  headings keep the English ids with `{#id}`, and each names the commit of
  the English it was translated from. `tools/check_translations.py` warns
  in CI when the English has changed since. A document without a
  translation is in English only; the Chinese Docs page links it and says
  so.

## Building locally

    pip install -r tools/requirements.txt
    python3 tools/fetch_upstream.py
    python3 tools/build.py
    python3 tools/check_links.py
    python3 tools/os_list.py check _site/os_list.json
    cd _site && python3 -m http.server

`python3 tools/test_download.py` chooses a board on the built Download page in
headless Chrome or Chromium and checks what the page shows; with
`--shots output/shots` it also saves pictures of the pages it touches at 390
and 1366 pixels wide. CI runs it after the build.

To try the pages with release data before there is a release, use the sample
catalog from the build repository. That build is written to
`output/sample-site/`, never to `_site/`:

    python3 tools/fetch_upstream.py --sample path/to/sample-catalog.json
    python3 tools/build.py

The PatternFly CSS in `assets/patternfly/` is built by
`sh tools/patternfly/build.sh`, which needs node and npm. Add a component to
its list before using it in the markup.

The brand files in `assets/brand/` are copies from
[roxora-os/design](https://github.com/roxora-os/design). The wordmark font is
Space Grotesk Bold under the SIL Open Font License (`assets/fonts/`).

## License

GPL-2.0, see `LICENSE`.
