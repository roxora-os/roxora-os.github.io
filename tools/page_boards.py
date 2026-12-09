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
"""The Boards page, and the board cards of the home page.

One row per board of boards.conf: its name, SoC and maker, the Ubuntu
versions it has images for and how far they are tested. A row unfolds to the
images one by one, what the board needs before it boots, and a link to the
Download page with the board already chosen.
"""

import os_list
from markup import (BUILD_REPO, EDK2_RK3576, UBUNTU, WEB_IMAGER, T, board_filter, button, card, content,
                    esc, fold, kv, link, table, board_name, vendor_name, web_imager_needs)

# What a board needs before a Roxora image boots on it, and its maker's
# documentation. Keep this in step with docs/install.md of roxora-os/build.
BOARD_NOTES = {
    "radxa-rock-4d": (
        "The boot ROM never starts from an SD card: it looks at SPI flash, UFS and USB, in "
        "that order. U-Boot has to be in the SPI flash first; it then boots a Roxora SD card. "
        "Each release has a U-Boot image for the SPI flash beside the board's image, and "
        "Roxora Imager writes it over USB.",
        ("https://docs.radxa.com/en/rock4/rock4d", "Radxa ROCK 4D documentation")),
    "armsom-cm5-io": (
        "No bootloader step: U-Boot is inside the image. The board starts from eMMC first, "
        "then from the SD card, so an SD card is not used while the eMMC holds a system "
        "that boots.",
        ("https://docs.armsom.org/armsom-cm5-io", "ArmSoM CM5-IO documentation")),
    "generic-rk3576-uefi": (
        "One image for any RK3576 board whose SPI flash holds UEFI firmware, such as "
        "edk2-rk3576. The image has no U-Boot: the firmware starts GRUB from the image's EFI "
        "system partition and hands the kernel the board's device tree. Write the firmware "
        "first, following its own instructions, then the image to an SD card, USB drive, "
        "eMMC or NVMe. It has booted in QEMU, not yet on a board.",
        (EDK2_RK3576, "edk2-rk3576")),
}


# Writing a board over USB in Maskrom mode: what the write replaces, how
# the board gets into Maskrom mode, and whether Roxora Imager writes it.
# "imager" boards are the ones src/maskrom/boards.ts of roxora-os/imager
# lists; the image or bootloader goes where its imageStorage says (the
# whole image from sector 0 of the eMMC, or the release's -spi.img from the
# start of the SPI NOR flash). The steps are those edk2-webflash shows,
# which have been used on the boards. A board without an entry has no
# Maskrom section.
MASKROM = {
    "radxa-rock-4d": {
        "imager": True,
        "replaces": "Roxora Imager writes the release's U-Boot (the <code>-spi.img</code> file) to "
                    "the start of the SPI NOR flash, in place of the bootloader there, such as an "
                    "EDK2 firmware. The SD card, the eMMC and other drives are not touched. The "
                    "desktop app saves a copy of the flash first; the browser version does not.",
        "steps": [
            "Unplug the board from power.",
            "Connect a USB-A to USB-A cable from the board's upper USB 3.0 port to the computer. "
            "The USB-C port only supplies power.",
            "Hold the Maskrom button and plug the power supply into the USB-C port.",
            "Release the button.",
        ],
    },
    "armsom-cm5-io": {
        "imager": True,
        "replaces": "Roxora Imager writes the whole image to the eMMC, from its first sector. "
                    "Everything on the eMMC is replaced: the partition table, the bootloader and "
                    "any system installed there.",
        "steps": [
            "Unplug the board from power.",
            "Hold the Maskrom button and connect the board's USB-C port to the computer.",
            "Release the button.",
        ],
    },
    "lckfb-taishanpi-3m": {
        "imager": True,
        "replaces": "Roxora Imager writes the whole image to the eMMC, from its first sector. "
                    "Everything on the eMMC is replaced, the maker's system included. The board "
                    "does not start from an SD card, so the eMMC is where Roxora goes.",
        "steps": [
            "Unplug the board from power. It has no Maskrom button.",
            "Connect the USB-C port marked OTG+DP to the computer.",
            "Short the two pads marked MSK, under the RK3576 silkscreen, and power the board on.",
        ],
        "photo": ("/assets/boards/taishanpi-3m-msk-pads.webp", 1600, 542,
                  "The TaishanPi 3M from above, with the two MSK pads under the RK3576 "
                  "silkscreen circled, and a close-up of them"),
    },
    "generic-rk3576-uefi": {
        "imager": False,
        "replaces": "There is no one way. How a board goes into Maskrom mode, and where its UEFI "
                    "firmware goes, depend on the board: see its maker's documentation and the "
                    "firmware's own instructions. Roxora Imager writes this image to a drive in "
                    "the computer, such as an SD card or USB drive, not to the board over USB.",
    },
}


def maskrom_fold(board):
    """The board's Maskrom section, folded inside its row, or ""."""
    m = MASKROM.get(board)
    if not m:
        return ""
    body = "<p>%s</p>" % T(m["replaces"])
    if m.get("steps"):
        body += "<p>%s</p><ol>%s</ol>" % (T("To put the board in Maskrom mode:"), "".join(
            "<li>%s</li>" % esc(T(step)) for step in m["steps"]))
    if m.get("imager"):
        body += "<p>%s %s</p>" % (
            T("Then choose the board in Roxora Imager, the desktop app or %s in the browser.")
            % link(WEB_IMAGER, "roxora-os.github.io/imager"), web_imager_needs())
    out = content(body)
    if m.get("photo"):
        src, w, h, alt = m["photo"]
        out += ('<figure class="board-photo"><a href="%s"><img src="%s" width="%d" height="%d" '
                'loading="lazy" alt="%s"></a></figure>' % (src, src, w, h, esc(T(alt))))
    return '<div class="folds board-maskrom">%s</div>' % fold(
        esc(T("Writing the board over USB (Maskrom mode)")), out, fid=board + "-maskrom")


def ubuntu_short(codename):
    version, lts = UBUNTU.get(codename, (codename, False))
    return version + (" LTS" if lts else "")


def group(boards):
    """boards.conf rows by board, in the file's order, each board's rows
    with the default image first."""
    out = {}
    for b in boards:
        out.setdefault(b["board"], []).append(b)
    for rows in out.values():
        rows.sort(key=lambda b: (os_list.ubuntu_order(UBUNTU.get(b["release"], ("", False))[0])[:2],
                                 b["branch"] != "edge", b["branch"], os_list.flavor_order(b)))
    return out


def versions(rows):
    return ", ".join(dict.fromkeys(ubuntu_short(b["release"]) for b in rows))


def board_fold(board, rows, downloadable):
    b = rows[0]
    # One table row per Ubuntu release and kernel branch; its flavors share
    # the Images cell.
    images = {}
    for r in rows:
        images.setdefault((r["release"], r["branch"]), []).append(r)
    trs = []
    for (release, branch), same in images.items():
        cell = esc(", ".join(T(os_list.flavor_name(i)) for i in same))
        trs.append([esc("Ubuntu " + ubuntu_short(release)), esc(branch), cell])
    note, docs = BOARD_NOTES.get(board, ("", None))
    body = table("board-images", ["Ubuntu", T("Kernel"), T("Images")], trs, [30, 20, None], stack="sm")
    if note:
        body += '<p class="board-note">%s</p>' % esc(T(note))
    body += maskrom_fold(board)
    actions = []
    if board in downloadable:
        actions.append(button("/download/?board=%s" % board, T("Download for this board"), "secondary"))
    else:
        actions.append('<span class="meta">%s</span>' % esc(T("No image released yet.")))
    if docs:
        actions.append(link(docs[0], T(docs[1])))
    body += '<div class="board-actions">%s</div>' % "".join(actions)
    summary = ('<span class="board-row__name">%s</span>'
               '<span class="board-row__meta">%s, %s</span>'
               '<span class="board-row__images">Ubuntu %s</span>'
               % (esc(board_name(b["name"])), esc(b["soc"].upper()), esc(vendor_name(b["vendor"])),
                  esc(versions(rows))))
    words = " ".join(dict.fromkeys([b["name"], board_name(b["name"]), b["vendor"], b["soc"], board])).lower()
    return fold(summary, body, fid=board, search=board_name(b["name"]), cls="board-row",
                extra='data-vendor="%s" data-filter="%s"' % (esc(b["vendor"]), esc(words)))


def render(boards, downloadable):
    """downloadable: the boards the Download page offers images for."""
    grouped = group(boards)
    vendors = {}
    for rows in grouped.values():
        vendors[rows[0]["vendor"]] = vendors.get(rows[0]["vendor"], 0) + 1
    folds = '<div class="folds" data-filter-list>%s</div>' % "\n".join(
        board_fold(board, rows, downloadable) for board, rows in grouped.items())
    out = [card("boards", T("Supported boards"), board_filter(vendors, folds), rail=False)]
    out.append(card("about-status", T("What the words mean"), kv([
        (T("Images"), T("Command line images have no desktop. GNOME images start Ubuntu's GNOME "
         "desktop: the minimal one is Ubuntu's <code>ubuntu-desktop-minimal</code> (the "
         "desktop, Firefox and the basic tools), the other the full "
         "<code>ubuntu-desktop</code> with the office and media applications.")),
        (T("Kernel"), T("Armbian's kernel branch. <code>edge</code> follows recent mainline "
         "kernels and is the default; <code>vendor</code> is Rockchip's own kernel (Linux "
         "6.1), for what only that kernel drives. %s") % link(
             "/faq/#which-kernel-do-the-images-use", T("Which kernel to pick"))),
        (T("Source"), T("This list is %s in the build repository.") % link(
            BUILD_REPO + "/blob/main/boards.conf", "boards.conf")),
    ]), rail=False))
    return "\n".join(out)


def home_cards(boards, downloadable):
    """The boards as PatternFly clickable cards for the home page: the whole
    card is one link, to the board's download (or to its row on the Boards
    page before it has one)."""
    cards = []
    for board, rows in group(boards).items():
        b = rows[0]
        href = "/download/?board=%s" % board if board in downloadable else "/boards/#%s" % board
        tid = "board-card-%s" % board
        cards.append(
            '<div class="pf-v6-l-grid__item"><div class="pf-v6-c-card pf-m-clickable pf-m-full-height board-card">'
            '<div class="pf-v6-c-card__header"><div class="pf-v6-c-card__actions pf-m-no-offset">'
            '<div class="pf-v6-c-card__selectable-actions">'
            '<a class="pf-v6-c-card__clickable-action" href="%s" aria-labelledby="%s"></a>'
            '</div></div><div class="pf-v6-c-card__header-main"><div class="pf-v6-c-card__title">'
            '<h3 class="pf-v6-c-card__title-text" id="%s">%s</h3></div></div></div>'
            '<div class="pf-v6-c-card__body">%s, %s</div>'
            '<div class="pf-v6-c-card__footer">Ubuntu %s</div></div></div>'
            % (href, tid, tid, esc(board_name(b["name"])), esc(b["soc"].upper()), esc(vendor_name(b["vendor"])),
               esc(versions(rows))))
    # Three to a row from lg, two from md: the rows stay even and a short
    # list does not leave an empty column on a wide screen, as a gallery would.
    return ('<div class="pf-v6-l-grid pf-m-gutter pf-m-all-6-col-on-md pf-m-all-4-col-on-lg board-cards">'
            '%s</div>' % "\n".join(cards))
