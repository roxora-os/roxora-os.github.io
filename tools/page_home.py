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
"""The home page, a landing page in PatternFly's terms: a Hero with what
Roxora is and the two things to do next, the newest release as a card of
terms and values, the boards as clickable cards, and the install in three
steps. It writes its own page sections; there is no page head."""

import page_boards
import page_download
from markup import T, beta_label, button, date, esc, landing_head, landing_part, landing_sheet, vendor_name

def hero():
    return (
        '<div class="pf-v6-c-hero landing-hero">\n'
        '<div class="pf-v6-c-hero__body">\n'
        '<h1 class="pf-v6-c-title pf-m-3xl landing-hero__title" id="what-title">'
        '%s</h1>\n'
        '<p class="landing-hero__text">%s</p>\n'
        '<div class="landing-hero__actions">%s%s</div>\n'
        '</div>\n</div>'
        % (esc(T("Plain Ubuntu for Rockchip boards")),
           esc(T("Roxora images boot a standard Ubuntu install on Rockchip single-board computers. "
                 "The kernel, bootloader and firmware come from Armbian and update through apt "
                 "like everything else.")),
           button("/download/", T("Download"), "primary", large=True),
           button("/roxora-imager/", T("Get Roxora Imager"), "secondary", large=True)))


def dl_group(term, value):
    return ('<div class="pf-v6-c-description-list__group">'
            '<dt class="pf-v6-c-description-list__term"><span class="pf-v6-c-description-list__text">'
            '%s</span></dt><dd class="pf-v6-c-description-list__description">'
            '<div class="pf-v6-c-description-list__text">%s</div></dd></div>' % (esc(T(term)), value))


def release_card(catalogs):
    """The newest release as terms and values. It says only what the
    catalog says."""
    offer = page_download.offered(catalogs)
    if not offer:
        body = ('<div class="pf-v6-c-card__body">%s</div>'
                % esc(T("No images have been released yet; the first ones are being built.")))
        title, footer = T("Newest release"), ""
    else:
        cat = offer[0]
        rel, images = cat["release"], cat["images"]
        boards = len(dict.fromkeys(i["board"] for i in images))
        ubuntu = sorted({page_download.ubuntu_short(i) for i in images}, reverse=True)
        rows = [
            ("Version", esc("Roxora " + rel["version"]) + (" " + beta_label() if rel["prerelease"] else "")),
            ("Released", esc(date(rel["date"]))),
            ("Images", esc((T("%d, for %d board") if boards == 1 else T("%d, for %d boards"))
                           % (len(images), boards))),
            ("Ubuntu", esc(", ".join(ubuntu))),
        ]
        if len(offer) > 1:
            beta = offer[1]["release"]
            rows.append(("Beta", "%s %s, %s" % (esc("Roxora " + beta["version"]), beta_label(),
                                                 esc(date(beta["date"])))))
        body = ('<div class="pf-v6-c-card__body"><dl class="pf-v6-c-description-list '
                'pf-m-auto-fit home-release">%s</dl></div>'
                % "".join(dl_group(t, v) for t, v in rows))
        title = T("Newest release")
        footer = ('<div class="pf-v6-c-card__footer"><a class="pf-v6-c-button pf-m-link pf-m-inline" '
                  'href="%s"><span class="pf-v6-c-button__text">%s</span></a></div>'
                  % (esc(rel["url"]), esc(T("Release notes"))))
    return ('<div class="pf-v6-c-card home-release-card">'
            '<div class="pf-v6-c-card__title"><h2 class="pf-v6-c-card__title-text" id="status-title">'
            '%s</h2></div>%s%s</div>' % (title, body, footer))


STEPS = [
    ("Choose", "Pick your board, the Ubuntu version, and a desktop or the command line."),
    ("Write", "Write the image to an SD card. Roxora Imager downloads, checks and writes it "
              "in one go."),
    ("Boot", "Start the board and log in as <code>roxora</code>, password <code>roxora</code>. "
             "You choose a new password straight away."),
]


def steps():
    cards = "".join(
        '<div class="pf-v6-l-grid__item pf-m-4-col-on-lg"><div class="pf-v6-c-card pf-m-full-height home-step">'
        '<div class="pf-v6-c-card__title"><h3 class="pf-v6-c-card__title-text">%s</h3></div>'
        '<div class="pf-v6-c-card__body">%s</div></div></div>' % (esc(T(t)), T(body))
        for t, body in STEPS)
    return '<div class="pf-v6-l-grid pf-m-gutter home-steps">%s</div>' % cards


def render(boards, catalogs, downloadable):
    return landing_sheet("Roxora", [
        landing_part("what", T("What Roxora is"), hero(), "landing-part--hero"),
        landing_part("status", T("Newest release"), release_card(catalogs)),
        landing_part("boards", T("Boards"), landing_head("boards", T("Boards"),
                                                         (T("All boards"), "/boards/"))
                     + page_boards.home_cards(boards, downloadable)),
        landing_part("install", T("Install"), landing_head("install", T("Install"),
                                                           (T("Installing Roxora"), "/docs/install/"))
                     + steps()),
    ])
