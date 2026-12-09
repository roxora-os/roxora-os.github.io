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
"""The site's text in Simplified Chinese, keyed by the English text the
generators pass to markup.T(). The words are those of Roxora Imager's own
Chinese (src/renderer/messages.ts in roxora-os/imager): image is 映像,
board 开发板, release 发布, beta 测试版, check 核对, read back 读回, USB
drive U 盘, vendor 厂商, bootloader 引导程序. Product names, commands, file
names and the labels an app shows in English stay as they are.

A key the generators use that is missing here stops the build, with the
list of what is missing. Placeholders (%s, %d) are filled in after the
lookup, in the same order as in the English."""

ZH = {
    # ---- the shell: masthead, sidebar, footer, About this site ----
    "Skip to content": "跳到正文",
    "Site navigation": "网站导航",
    "Roxora home": "Roxora 首页",
    "Search this site": "搜索本站",
    "Close search": "关闭搜索",
    "Search results": "搜索结果",
    "Roxora on GitHub": "GitHub 上的 Roxora",
    "Toggle light and dark theme": "切换浅色和深色主题",
    "Pages": "页面",
    "Documentation": "资料",
    "Project": "项目",
    "Home": "首页",
    "Source code": "源代码",
    "Imager in the browser": "网页版 Imager",
    "Elsewhere": "其他链接",
    "Build repository": "构建仓库",
    "Releases": "发布",
    "Issues": "问题反馈",
    "Logo files": "标志文件",
    "All documents": "全部文档",
    "Roxora is an independent project, not affiliated with Canonical, Armbian or Rockchip.":
        "Roxora 是独立项目，与 Canonical、Armbian 和 Rockchip 均无隶属关系。",
    "Report problems with an image on %(issues)s.": "映像的问题请在 %(issues)s 上报告。",
    "Copyright": "版权所有",
    "View page source": "查看网页源代码",
    "Privacy policy": "隐私政策",
    "Code signing policy": "代码签名政策",
    "About this site": "关于本站",
    "Contact": "联系方式",
    "Close About this site": "关闭“关于本站”",
    "Back to top": "回到顶部",
    "Engineered by": "设计与开发",
    "The code behind this site is free software under the GNU General Public License, version 2.":
        "本站的代码是自由软件，以 GNU 通用公共许可证第 2 版发布。",
    "On this page": "本页内容",
    "Design system": "设计系统",
    "Analytics": "访问统计",
    "None. Your visit is not counted.": "没有。不统计你的访问。",
    "Loaded from elsewhere": "从其他网站加载",
    "Nothing. Fonts, styles and scripts are served from this domain.":
        "没有。字体、样式和脚本都由本站提供。",
    "Kept on your device": "保存在你的设备上",
    "Your light or dark choice. Nothing else.": "你选择的浅色或深色主题，别无其他。",
    "Search": "搜索",
    "Runs in your browser. What you type is not sent anywhere.": "在你的浏览器里运行，输入的内容不会发送到任何地方。",
    "Licence": "许可证",
    "GPL-2.0, the code only.": "GPL-2.0，仅限代码。",
    "Built": "构建时间",
    "Made by": "作者",
    "Source": "源文件",
    "Synced from GitHub %s, %s UTC": "%s %s（UTC）从 GitHub 同步",

    # ---- shared pieces ----
    "Beta": "测试版",
    " beta": " 测试版",
    ", beta": "，测试版",
    "Copy": "复制",
    "Copy %s": "复制%s",
    "the command": "命令",
    "the commands": "命令",
    "the SHA-256": " SHA-256",
    ", ": "，",
    ".": "。",
    "Search boards, vendors or SoCs": "搜索开发板、厂商或 SoC",
    "All vendors": "全部厂商",
    "Vendor": "厂商",
    "Vendors": "厂商",
    "Generic": "通用",
    "No board matches": "没有匹配的开发板",
    "Roxora has images for the boards listed here. To ask for another board, open an issue on %s.":
        "Roxora 只为这里列出的开发板提供映像。如需支持其他开发板，请在 %s 上提交 issue。",
    "Command line": "命令行",
    "command line": "命令行",
    "GNOME minimal": "GNOME 精简版",
    "minimal GNOME desktop": "GNOME 桌面（精简）",
    "GNOME": "GNOME",
    "GNOME desktop": "GNOME 桌面",
    "Ubuntu": "Ubuntu",
    "Kernel": "内核",
    "Images": "映像",
    "Image": "映像",
    "Board": "开发板",
    "Boards": "开发板",
    "File": "文件",
    "Size": "大小",
    "Release": "发布",
    "Release notes": "发布说明",
    "Version": "版本",
    "Released": "发布日期",
    "Download": "下载",
    "All releases": "全部发布",
    "Installing Roxora": "安装 Roxora",
    "Raspberry Pi Imager": "Raspberry Pi Imager",
    "Roxora Imager": "Roxora Imager",
    "It needs Chrome or Edge on a computer (WebUSB), and on Windows the WinUSB driver (Zadig) or "
    "on Linux a udev rule; %s has both.":
        "它需要电脑上的 Chrome 或 Edge（WebUSB），Windows 上还要装 WinUSB 驱动（Zadig），Linux "
        "上要加一条 udev 规则；%s中两者都有说明（英文）。",

    # ---- page titles and descriptions ----
    "Plain Ubuntu for Rockchip boards": "Rockchip 开发板上的原版 Ubuntu",
    "Plain Ubuntu for Rockchip single-board computers, on Armbian's kernels and bootloaders.":
        "面向 Rockchip 单板计算机的原版 Ubuntu，使用 Armbian 的内核和引导程序。",
    "Download Roxora images, with their sizes, checksums and test status.":
        "下载 Roxora 映像，附大小、校验和与测试状态。",
    "Download Roxora Imager, the app that downloads, checks and writes Roxora images.":
        "下载 Roxora Imager：下载、核对并写入 Roxora 映像的应用。",
    "%d boards, %d images": "%d 块开发板，%d 个映像",
    "The boards Roxora builds images for, with kernel branch, Ubuntu release and test status.":
        "Roxora 提供映像的开发板，附内核分支、Ubuntu 版本和测试状态。",
    "Writing Roxora with Imager": "用 Imager 写入 Roxora",
    "How to point Raspberry Pi Imager at the Roxora repository file to write Roxora images.":
        "如何让 Raspberry Pi Imager 读取 Roxora 的仓库文件来写入 Roxora 映像。",
    "Docs": "文档",
    "From the build repository": "来自构建仓库",
    "Roxora documentation, rendered from the build repository.": "Roxora 文档，由构建仓库生成。",
    "%s: Roxora documentation.": "%s：Roxora 文档。",
    "FAQ": "常见问题",
    "Questions people ask about Roxora": "关于 Roxora 的常见问题",
    "Questions people ask about Roxora, answered.": "关于 Roxora 的常见问题及解答。",
    "About": "关于",
    "Who makes Roxora and how to reach them": "Roxora 的作者和联系方式",
    "Who makes Roxora, how to reach them, and the licence.": "Roxora 的作者、联系方式和许可证。",
    "The website and Roxora Imager": "网站和 Roxora Imager",
    "What the Roxora website and Roxora Imager fetch, from where, and what they keep.":
        "Roxora 网站和 Roxora Imager 获取哪些内容、从哪里获取、保留什么。",
    "Who may sign Roxora Imager, what is signed, and how.": "谁可以签名 Roxora Imager、签名哪些文件以及如何签名。",

    # ---- the Docs page ----
    "Guides": "使用指南",
    "For developers": "开发者文档",
    "Documents": "文档",
    "No documents yet.": "暂无文档。",
    "Download, check and write an image, and log in the first time": "下载、核对并写入映像，以及首次登录",
    "What each board is put through before its image is marked tested": "每块开发板的映像标记为已测试之前要经过哪些测试",
    "From a line in boards.conf to a tested image": "从 boards.conf 里的一行到测试通过的映像",
    "How an image is put together from Ubuntu and Armbian": "映像如何由 Ubuntu 和 Armbian 组合而成",
    "Each file of Armbian's board support package, kept or removed": "Armbian 板级支持包中的每个文件：保留还是移除",
    "What a release contains, and the catalog that tools read": "一次发布包含什么，以及供工具读取的目录文件",

    # ---- home ----
    "Roxora images boot a standard Ubuntu install on Rockchip single-board computers. "
    "The kernel, bootloader and firmware come from Armbian and update through apt like "
    "everything else.":
        "Roxora 映像在 Rockchip 单板计算机上启动一套标准的 Ubuntu。内核、引导程序和固件来自 "
        "Armbian，和其他软件一样通过 apt 更新。",
    "Get Roxora Imager": "获取 Roxora Imager",
    "What Roxora is": "Roxora 是什么",
    "Newest release": "最新发布",
    "No images have been released yet; the first ones are being built.": "还没有发布映像，第一批正在构建。",
    "%d, for %d board": "%d 个，适用于 %d 块开发板",
    "%d, for %d boards": "%d 个，适用于 %d 块开发板",
    "All boards": "全部开发板",
    "Install": "安装",
    "Choose": "选择",
    "Pick your board, the Ubuntu version, and a desktop or the command line.":
        "选择开发板、Ubuntu 版本，以及桌面版或命令行版。",
    "Write": "写入",
    "Write the image to an SD card. Roxora Imager downloads, checks and writes it in one go.":
        "把映像写入 SD 卡。Roxora Imager 一次完成下载、核对和写入。",
    "Boot": "启动",
    "Start the board and log in as <code>roxora</code>, password <code>roxora</code>. "
    "You choose a new password straight away.":
        "启动开发板，以 <code>roxora</code> 登录，密码 <code>roxora</code>。登录后会立即要求你设置新密码。",

    # ---- boards ----
    "Supported boards": "支持的开发板",
    "What the words mean": "术语说明",
    "Download for this board": "下载此开发板的映像",
    "No image released yet.": "还没有发布映像。",
    "Writing the board over USB (Maskrom mode)": "通过 USB 写入开发板（Maskrom 模式）",
    "To put the board in Maskrom mode:": "让开发板进入 Maskrom 模式：",
    "Then choose the board in Roxora Imager, the desktop app or %s in the browser.":
        "然后在 Roxora Imager 中选择这块开发板，用桌面应用或在浏览器中打开 %s 都可以。",
    "Unplug the board from power.": "断开开发板电源。",
    "Release the button.": "松开按键。",
    "Roxora Imager writes the release's U-Boot (the <code>-spi.img</code> file) to the start of "
    "the SPI NOR flash, in place of the bootloader there, such as an EDK2 firmware. The SD card, "
    "the eMMC and other drives are not touched. The desktop app saves a copy of the flash first; "
    "the browser version does not.":
        "Roxora Imager 把发布中的 U-Boot（<code>-spi.img</code> 文件）写到 SPI NOR 闪存的开头，"
        "替换那里原有的引导程序，例如 EDK2 固件。SD 卡、eMMC 和其他存储设备都不会改动。桌面应用"
        "会先保存一份闪存的副本，网页版不会。",
    "Connect a USB-A to USB-A cable from the board's upper USB 3.0 port to the computer. The "
    "USB-C port only supplies power.":
        "用 USB-A 转 USB-A 数据线把开发板上方的 USB 3.0 接口连接到电脑。USB-C 接口只用于供电。",
    "Hold the Maskrom button and plug the power supply into the USB-C port.":
        "按住 Maskrom 按键，在 USB-C 接口接上电源。",
    "Roxora Imager writes the whole image to the eMMC, from its first sector. Everything on the "
    "eMMC is replaced: the partition table, the bootloader and any system installed there.":
        "Roxora Imager 从 eMMC 的第一个扇区开始写入整个映像。eMMC 上的全部内容都会被替换："
        "分区表、引导程序以及装在上面的任何系统。",
    "Hold the Maskrom button and connect the board's USB-C port to the computer.":
        "按住 Maskrom 按键，把开发板的 USB-C 接口连接到电脑。",
    "Roxora Imager writes the whole image to the eMMC, from its first sector. Everything on the "
    "eMMC is replaced, the maker's system included. The board does not start from an SD card, "
    "so the eMMC is where Roxora goes.":
        "Roxora Imager 从 eMMC 的第一个扇区开始写入整个映像。eMMC 上的全部内容都会被替换，"
        "包括厂商的系统。这块开发板不从 SD 卡启动，所以 Roxora 要装在 eMMC 上。",
    "Unplug the board from power. It has no Maskrom button.": "断开开发板电源。这块开发板没有 Maskrom 按键。",
    "Connect the USB-C port marked OTG+DP to the computer.": "把标有 OTG+DP 的 USB-C 接口连接到电脑。",
    "Short the two pads marked MSK, under the RK3576 silkscreen, and power the board on.":
        "短接 RK3576 丝印下方标有 MSK 的两个焊盘，然后给开发板上电。",
    "The TaishanPi 3M from above, with the two MSK pads under the RK3576 silkscreen circled, "
    "and a close-up of them":
        "从上方拍摄的 TaishanPi 3M，RK3576 丝印下方的两个 MSK 焊盘已圈出，旁边是它们的特写",
    "There is no one way. How a board goes into Maskrom mode, and where its UEFI firmware goes, "
    "depend on the board: see its maker's documentation and the firmware's own instructions. "
    "Roxora Imager writes this image to a drive in the computer, such as an SD card or USB "
    "drive, not to the board over USB.":
        "没有统一的方法。开发板如何进入 Maskrom 模式、UEFI 固件写到哪里，都取决于开发板本身："
        "请参阅厂商的文档和固件自己的说明。Roxora Imager 把这个映像写到电脑上的存储设备，例如 "
        "SD 卡或 U 盘，而不是通过 USB 写入开发板。",
    "Command line images have no desktop. GNOME images start Ubuntu's GNOME desktop: the "
    "minimal one is Ubuntu's <code>ubuntu-desktop-minimal</code> (the desktop, Firefox and the "
    "basic tools), the other the full <code>ubuntu-desktop</code> with the office and media "
    "applications.":
        "命令行映像没有桌面。GNOME 映像启动 Ubuntu 的 GNOME 桌面：精简版是 Ubuntu 的 "
        "<code>ubuntu-desktop-minimal</code>（桌面、Firefox 和基本工具），完整版是包含办公和"
        "媒体应用的 <code>ubuntu-desktop</code>。",
    "Armbian's kernel branch. <code>edge</code> follows recent mainline kernels and is the "
    "default; <code>vendor</code> is Rockchip's own kernel (Linux 6.1), for what only that "
    "kernel drives. %s":
        "Armbian 的内核分支。<code>edge</code> 跟随较新的主线内核，是默认选项；"
        "<code>vendor</code> 是 Rockchip 自己的内核（Linux 6.1），用于只有它才能驱动的硬件。%s",
    "Which kernel to pick": "该选哪个内核",
    "This list is %s in the build repository.": "这份列表来自构建仓库中的 %s。",
    "Radxa ROCK 4D documentation": "Radxa ROCK 4D 文档",
    "ArmSoM CM5-IO documentation": "ArmSoM CM5-IO 文档",
    "edk2-rk3576": "edk2-rk3576",
    "The boot ROM never starts from an SD card: it looks at SPI flash, UFS and USB, in that "
    "order. U-Boot has to be in the SPI flash first; it then boots a Roxora SD card. Each "
    "release has a U-Boot image for the SPI flash beside the board's image, and Roxora Imager "
    "writes it over USB.":
        "这块板的启动 ROM 从不从 SD 卡启动：它依次查找 SPI 闪存、UFS 和 USB。必须先把 U-Boot "
        "写入 SPI 闪存，之后它才能启动 Roxora SD 卡。每次发布都在开发板映像旁边提供一个写入 SPI "
        "闪存用的 U-Boot 映像，Roxora Imager 可以通过 USB 写入它。",
    "No bootloader step: U-Boot is inside the image. The board starts from eMMC first, then "
    "from the SD card, so an SD card is not used while the eMMC holds a system that boots.":
        "无需单独写入引导程序：U-Boot 就在映像里。这块板先从 eMMC 启动，再从 SD 卡启动，"
        "所以只要 eMMC 上有可启动的系统，就不会用到 SD 卡。",
    "One image for any RK3576 board whose SPI flash holds UEFI firmware, such as edk2-rk3576. "
    "The image has no U-Boot: the firmware starts GRUB from the image's EFI system partition "
    "and hands the kernel the board's device tree. Write the firmware first, following its own "
    "instructions, then the image to an SD card, USB drive, eMMC or NVMe. It has booted in "
    "QEMU, not yet on a board.":
        "一个映像适用于任何 SPI 闪存中装有 UEFI 固件（如 edk2-rk3576）的 RK3576 开发板。映像里"
        "没有 U-Boot：由固件从映像的 EFI 系统分区启动 GRUB，并把开发板的设备树交给内核。先按固件"
        "自己的说明写入固件，再把映像写入 SD 卡、U 盘、eMMC 或 NVMe。它已在 QEMU 中启动成功，"
        "尚未在开发板上试过。",

    # ---- download ----
    "Choose the board you want to install Roxora on.": "选择要安装 Roxora 的开发板。",
    "Change": "更改",
    "Desktop": "桌面",
    "A beta is what comes next. The newest release is the safer choice.":
        "测试版是即将推出的版本。最新的正式发布更稳妥。",
    "Command line is the default: the smallest image, and the one every board has. The GNOME "
    "images add Ubuntu's desktop.":
        "默认是命令行版：映像最小，每块开发板都有。GNOME 映像额外带有 Ubuntu 桌面。",
    "edge follows recent mainline kernels. vendor is Rockchip's own kernel.":
        "edge 跟随较新的主线内核；vendor 是 Rockchip 自己的内核。",
    "This board needs U-Boot in its SPI flash first": "这块开发板需要先在 SPI 闪存中写入 U-Boot",
    "It does not start from an SD card until its SPI flash holds U-Boot. Unless it already "
    "does, write %s (%s) to the SPI flash before the first boot.":
        "SPI 闪存里没有 U-Boot 时，它不会从 SD 卡启动。如果还没有写过，请在首次启动前把 %s（%s）"
        "写入 SPI 闪存。",
    "How to write it": "如何写入",
    "Roxora Imager also runs in the browser, at %s, with nothing to install.":
        "Roxora Imager 也能在浏览器中运行，网址是 %s，无需安装。",
    "Roxora Imager writes it over USB, with the board in Maskrom mode. It replaces the "
    "bootloader in the SPI flash; the SD card and other drives are not touched.":
        "Roxora Imager 在开发板处于 Maskrom 模式时通过 USB 写入它。它会替换 SPI 闪存中的引导程序，"
        "SD 卡和其他存储设备都不会改动。",
    "This image needs UEFI firmware on the board": "这个映像需要开发板上装有 UEFI 固件",
    "It has no bootloader of its own. The board's SPI flash must hold UEFI firmware, such as "
    "%s, before it boots.":
        "它自身不带引导程序。开发板的 SPI 闪存里必须先装有 UEFI 固件（如 %s）才能启动。",
    "About this image": "关于这个映像",
    "This is a beta": "这是测试版",
    "It is what comes next and may change. The newest release is the safer choice.":
        "它是即将推出的版本，还可能变化。最新的正式发布更稳妥。",
    "This image is larger than GitHub takes as one file, so the release has it in %s parts. "
    "%s 0.1.5 and later downloads them, joins them and checks the result. To do it by hand, "
    "download every part into one directory:":
        "这个映像超过了 GitHub 单个文件的大小上限，所以发布中把它分成了 %s 卷。%s 0.1.5 及以后"
        "的版本会下载各卷、合并并核对结果。如要手动操作，请把每一卷下载到同一个目录：",
    "Then join them in order. The SHA-256 below is that of the joined file.":
        "然后按顺序合并。下面的 SHA-256 是合并后文件的校验值。",
    "On Windows, in the Command Prompt: <code>copy /b</code> with the parts joined by "
    "<code>+</code>, then the file name.":
        "在 Windows 的命令提示符中：<code>copy /b</code>，各卷之间用 <code>+</code> 连接，最后写上"
        "文件名。",
    "Installing Roxora has the steps.": "“安装 Roxora”中有具体步骤。",
    "image checks": "映像检查",
    "Each file has a <code>.sha256</code> file beside it on the release page. With both in "
    "the same directory, check the download:":
        "发布页面上每个文件旁边都有一个 <code>.sha256</code> 文件。把两者放在同一目录，核对下载："
        "",
    "Then write it. <code>/dev/sdX</code> is the card (find it with <code>lsblk</code>); "
    "everything on it is erased.":
        "然后写入。<code>/dev/sdX</code> 是这张卡（用 <code>lsblk</code> 查找），卡上的全部内容都会被擦除。",
    "%s downloads the image, checks it, writes it and reads it back. With it you do not need "
    "to download anything here.":
        "%s 会下载映像、核对、写入并读回。用它就不需要在这里下载任何东西。",
    "Over USB, with the board in Maskrom mode, it also writes the board itself: the whole image "
    "to an eMMC, which replaces everything on it, or U-Boot to an SPI flash, in place of the "
    "bootloader there. %s has each board's steps.":
        "开发板处于 Maskrom 模式时，它还能通过 USB 直接写入开发板：把整个映像写入 eMMC（会替换上面"
        "的全部内容），或把 U-Boot 写入 SPI 闪存（替换那里原有的引导程序）。各开发板的步骤见%s页面。",
    "%s can list the Roxora images that are one file to download, or write the file you "
    "downloaded or joined.":
        "%s 可以列出单个文件即可下载的 Roxora 映像，也可以写入你已下载或合并好的文件。",
    "Any other tool that writes <code>.img.xz</code> files works, to an SD card, USB drive, "
    "eMMC or NVMe.":
        "其他任何能写入 <code>.img.xz</code> 文件的工具也可以，写到 SD 卡、U 盘、eMMC 或 NVMe 均可。",
    "The first login is user <code>roxora</code> with the password <code>roxora</code>; you "
    "are asked to choose a new password straight away. %s has every step.":
        "首次登录的用户名是 <code>roxora</code>，密码 <code>roxora</code>；登录后会立即要求你设置"
        "新密码。完整步骤见%s。",
    "Check and write it from the command line": "在命令行中核对并写入",
    "Write it to a card": "写入存储卡",
    "Ubuntu %s, %s, %s kernel %s": "Ubuntu %s，%s，%s 内核 %s",
    "SPI bootloader, needed first: %s (%s)": "SPI 引导程序，需要先写入：%s（%s）",
    "Needs UEFI firmware on the board first.": "需要开发板上先装有 UEFI 固件。",
    "In %d parts, to join in order (%s):": "分 %d 卷，按顺序合并（%s）：",
    "how": "方法",
    "Part %d:": "第 %d 卷：",
    "SHA-256 of the joined file %s": "合并后文件的 SHA-256 %s",
    "%s, %d images": "%s，%d 个映像",
    "A beta: it is what comes next and may change. ": "测试版：即将推出的版本，还可能变化。",
    "catalog": "目录文件",
    "Earlier releases": "较早的发布",
    "Files and release notes": "文件和发布说明",
    "All files": "全部文件",
    "No releases yet": "还没有发布",
    "Roxora has not published any images. The first ones are being built for the boards on "
    "the %s page. When a release is published it is listed here and on %s.":
        "Roxora 还没有发布任何映像。第一批正在为%s页面上的开发板构建。发布后会列在这里和%s上。",
    "the releases page": "发布页面",
    "Every file of the newest release is listed below. With JavaScript on, this page asks for "
    "your board and shows the one file for it.":
        "下面列出最新发布的全部文件。启用 JavaScript 后，本页会先询问你的开发板，然后只显示适合它的那个文件。",

    # ---- Roxora Imager ----
    "Downloads a Roxora image, checks it and writes it to an SD card, a USB drive or the board "
    "itself over USB, then reads it back.":
        "下载 Roxora 映像并核对，写入 SD 卡、U 盘，或通过 USB 直接写入开发板，然后读回校验。",
    "All downloads": "全部下载",
    "Version %s%s, %s. %s.%s": "版本 %s%s，%s。%s。%s",
    "Version %s%s": "版本 %s%s",
    "A newer beta, %s, is on %s.": "更新的测试版 %s 在%s上。",
    "its release page": "它的发布页面",
    "Download for %s": "下载 %s 版",
    "%s for %s, %s": "%s，%s，%s",
    "Installer": "安装程序",
    "Zip": "Zip 压缩包",
    "Disk image": "磁盘映像",
    "AppImage": "AppImage",
    ".deb": ".deb",
    ".rpm": ".rpm",
    "x64": "x64",
    "arm64": "arm64",
    "x86_64": "x86_64",
    "Apple silicon": "Apple 芯片",
    "Intel": "Intel",
    "What it does": "功能",
    "Downloads": "下载",
    "Other ways to install": "其他安装方式",
    "First start": "首次启动",
    "Good to know": "注意事项",
    "Roxora Imager at its Destination step: write to an SD card or USB drive, or to the "
    "board's storage over USB, with the drives it found listed below.":
        "Roxora Imager 的“目标”步骤：写入 SD 卡或 U 盘，或通过 USB 写入开发板存储，下方列出找到的驱动器。",
    "From %s": "%s 起",
    "%s: what comes with Roxora Imager %s, which is not out yet; %s is the newest release. "
    "Until then the %s has it, untested, as does the nightly Homebrew cask.":
        "%s：随 Roxora Imager %s 推出的功能，该版本尚未发布，目前最新的正式发布是 %s。在此之前，"
        "%s和 nightly Homebrew cask 已经包含这些功能，但未经测试。",
    "CI build": "CI 构建",
    "Download and check": "下载并核对",
    "Lists the Roxora images for your board, newest release first, downloads the one you "
    "choose and checks it against the SHA-256 the release publishes. An image the release "
    "carries in parts is joined for you.":
        "列出适合你的开发板的 Roxora 映像，最新发布排在最前；下载你选中的映像，并与发布公布的 "
        "SHA-256 核对。分卷发布的映像会自动合并。",
    "An image file you already have works too: .img, or compressed with xz, gzip or bzip2. A "
    "file from a Roxora release is recognised and checked against it.":
        "也可以使用你已有的映像文件：.img，或用 xz、gzip、bzip2 压缩的 .img。来自 Roxora 发布的"
        "文件会被识别出来，并与该发布核对。",
    "Write and read back": "写入并读回",
    "Writes an SD card or USB drive in this computer, then reads it back and compares it, so a "
    "bad card shows before the board does.":
        "写入这台电脑上的 SD 卡或 U 盘，然后读回比较。卡有问题，在开发板上出错之前就能发现。",
    "On Linux it can also write a built-in disk, such as a board's eMMC, NVMe drive or SD card "
    "slot, once <strong>Show internal disks</strong> is on. A disk the running system uses is "
    "never offered.":
        "在 Linux 上，打开<strong>显示内置硬盘</strong>（Show internal disks）后，还可以写入内置硬盘，"
        "例如开发板的 eMMC、NVMe 硬盘或 SD 卡槽。正在运行的系统所用的硬盘永远不会列出。",
    "Write the board over USB": "通过 USB 写入开发板",
    "With the board in Maskrom mode and connected over USB, writes its eMMC, SPI flash or SD "
    "card directly, and the U-Boot a board needs in its SPI flash. <a href=\"/boards/\">Boards</a> "
    "says how each board goes into Maskrom mode.":
        "开发板以 Maskrom 模式通过 USB 连接后，可以直接写入它的 eMMC、SPI 闪存或 SD 卡，"
        "也能把开发板需要的 U-Boot 写入 SPI 闪存。各开发板如何进入 Maskrom 模式，见"
        "<a href=\"/boards/\">开发板</a>页面。",
    "It also writes a vendor's Rockchip <code>update.img</code>, a factory firmware package, to "
    "the eMMC as RKDevTool's Upgrade Firmware does. Not yet tried on a board.":
        "它还能像 RKDevTool 的“升级固件”（Upgrade Firmware）一样，把厂商的 Rockchip "
        "<code>update.img</code>（出厂固件包）写入 eMMC。尚未在开发板上试过。",
    "Save as an image file": "保存为映像文件",
    "Saves the uncompressed .img in a folder you choose, for Ventoy or a virtual machine, "
    "checked as a write is.":
        "把解压后的 .img 保存到你选择的文件夹，供 Ventoy 或虚拟机使用，核对方式与写入相同。",
    "A board image boots only on its board. The generic RK3576 UEFI image needs an arm64 UEFI "
    "machine, such as QEMU with UEFI firmware or UTM on a Mac with Apple silicon. None of them "
    "boots on an x86 PC.":
        "开发板映像只能在对应的开发板上启动。通用 RK3576 UEFI 映像需要 arm64 UEFI 机器，例如带 "
        "UEFI 固件的 QEMU，或 Apple 芯片 Mac 上的 UTM。这些映像都不能在 x86 电脑上启动。",
    "English and Chinese": "英文和中文",
    "The app is in English and Simplified Chinese. It follows the system language until you "
    "pick one with the globe in its masthead or in Settings.":
        "应用提供英文和简体中文界面。默认跟随系统语言，也可以用顶栏的地球图标或在“设置”中选择。",
    "Updates": "更新",
    "Looks for a new version once a day and installs it when you say so, in the way it was "
    "installed: Homebrew, the installer or the Linux package.":
        "每天检查一次新版本，经你确认后按原来的安装方式安装：Homebrew、安装程序或 Linux 软件包。",
    "On Roxora's desktop images it is already there, and new versions come with the system's "
    "updates from Roxora's apt repository.":
        "Roxora 桌面映像已经预装了它，新版本会随系统更新从 Roxora 的 apt 仓库送达。",
    "Settings chooses what is offered: <strong>Stable</strong>, <strong>Prerelease</strong> for "
    "the betas too, or <strong>CI</strong>, the untested build of main.":
        "在“设置”中选择获取哪类版本：<strong>稳定版</strong>、包含测试版的<strong>预发布</strong>，"
        "或 <strong>CI</strong>，即未经测试的 main 分支构建。",
    "%s has the SHA-256 of every file. To check a package, in the directory that holds it and "
    "SHA256SUMS:":
        "%s 中有每个文件的 SHA-256。要核对软件包，在存放它和 SHA256SUMS 的目录中运行：",
    "Install script, macOS and Linux": "安装脚本（macOS 和 Linux）",
    "Install script": "安装脚本",
    "The script picks the package for the system, checks it against the SHA-256 GitHub "
    "publishes for it and installs the newest release.":
        "脚本会为当前系统选择软件包，与 GitHub 公布的 SHA-256 核对，然后安装最新的正式发布。",
    "For the newest beta instead, run it with <code>BETA=1</code>:": "如要安装最新测试版，加上 <code>BETA=1</code> 运行：",
    "Homebrew, macOS": "Homebrew（macOS）",
    "When a new version is out the app offers it and runs Homebrew for you once you confirm. "
    "<code>brew upgrade --cask roxora-imager</code> does the same by hand.":
        "有新版本时，应用会提示，经你确认后替你运行 Homebrew。也可以手动运行 "
        "<code>brew upgrade --cask roxora-imager</code>。",
    "<code>gahingwoo/tap/roxora-imager@nightly</code> is the newest build of main instead, "
    "untested. The two casks conflict: uninstall one before you install the other.":
        "<code>gahingwoo/tap/roxora-imager@nightly</code> 则是 main 分支的最新构建，未经测试。两个 "
        "cask 互相冲突：安装其中一个之前，请先卸载另一个。",
    "Roxora's desktop images": "Roxora 桌面映像",
    "Roxora Imager is installed on Roxora's desktop images, from Roxora's apt repository, and "
    "updates with the rest of the system:":
        "Roxora 桌面映像从 Roxora 的 apt 仓库预装了 Roxora Imager，它随系统其他部分一起更新：",
    "In the browser, nothing to install": "在浏览器中使用，无需安装",
    "In the browser": "在浏览器中使用",
    "The same app runs in the browser at %s. A browser cannot open a disk, so it writes a "
    "board's eMMC or SPI flash over USB only, not an SD card in the computer.":
        "同一个应用也可以在浏览器中打开 %s 使用。浏览器无法打开磁盘，所以只能通过 USB "
        "写入开发板的 eMMC 或 SPI 闪存，不能写入电脑上的 SD 卡。",
    "SmartScreen says <q>Windows protected your PC</q>, because the installer is not signed. "
    "Choose <strong>More info</strong>, then <strong>Run anyway</strong>.":
        "由于安装程序没有签名，SmartScreen 会提示<q>Windows 已保护你的电脑</q>（Windows protected "
        "your PC）。点击<strong>更多信息</strong>（More info），再点击<strong>仍要运行</strong>"
        "（Run anyway）。",
    "The app is not notarized, so macOS says it cannot be opened. On macOS 15 and later, open it "
    "once and choose <strong>Done</strong>, then in System Settings, Privacy &amp; Security, "
    "choose <strong>Open Anyway</strong>. On macOS 14 and earlier, right-click the app in "
    "Applications and choose <strong>Open</strong>.":
        "应用尚未经过公证，macOS 会提示无法打开。macOS 15 及以后：先打开一次并点<strong>完成</strong>"
        "（Done），然后在“系统设置”的“隐私与安全性”中点<strong>仍要打开</strong>（Open Anyway）。"
        "macOS 14 及更早：在“应用程序”中右键点击应用，选择<strong>打开</strong>（Open）。",
    "Install the .deb or .rpm with the package manager, or make the AppImage executable and run "
    "it. Writing an SD card asks for your password.":
        "用包管理器安装 .deb 或 .rpm，或者给 AppImage 加上可执行权限后运行。写入 SD 卡时会要求输入密码。",
    "Code signing": "代码签名",
    "The Windows and macOS packages are not signed with a publisher's certificate yet. The %s "
    "says who may sign and what.":
        "Windows 和 macOS 软件包还没有用发布者证书签名。%s说明了谁可以签名、签名哪些文件。",
    "code signing policy": "代码签名政策",
    "Writing over USB": "通过 USB 写入",
    "Maskrom mode needs a driver on Windows and a udev rule for the AppImage on Linux; %s has "
    "both.":
        "Maskrom 模式在 Windows 上需要驱动，在 Linux 上使用 AppImage 时需要一条 udev 规则；"
        "%s中两者都有说明（英文）。",
    "Installing Roxora Imager": "安装 Roxora Imager",
    "Tested so far": "目前的测试情况",
    "Writing an SD card on macOS with 0.1.3: the card was written and read back correctly. "
    "Windows, Linux and writing a board over USB have not been tried on hardware yet.":
        "在 macOS 上用 0.1.3 写入 SD 卡：写入和读回都正确。Windows、Linux 以及通过 USB 写入开发板"
        "还没有在硬件上试过。",
    "No release yet": "还没有发布",
    "Roxora Imager has not published any packages. When it does they are listed here and on %s.":
        "Roxora Imager 还没有发布任何软件包。发布后会列在这里和%s上。",
}

# Board names from boards.conf that are descriptions rather than a maker's
# product name. Any other name is shown as it is.
NAMES = {
    "RK3576 boards with UEFI firmware": "带 UEFI 固件的 RK3576 开发板",
}

# Titles of the build repository's documents that are only in English, for
# the Chinese Docs page and for links to them. They are marked as English
# where they are listed.
DOCS = {
    "Adding a board": "添加开发板",
    "Architecture": "架构",
    "What Roxora keeps from Armbian": "Roxora 保留了 Armbian 的哪些部分",
    "Hardware test": "硬件测试",
    "Release contract": "发布约定",
}
