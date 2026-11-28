# 安装 Roxora

<!--
Simplified Chinese translation of docs/install.md in roxora-os/build,
translated from commit 5510f2f3d573. Headings keep the English document's
ids ({#...}) so links to /docs/install/#... work in both languages.
tools/check_translations.py compares that commit with the newest one.
-->

每个 Roxora 映像在发布前都在 CI 中构建并检查过；发布说明会写明目前哪些映像已经在开发板上启动过。尝试新的开发板或新的发布时，请留好退路（另一张 SD 卡，或开发板厂商的映像）。

## 选择映像 {#which-image}

每块开发板在每个 Ubuntu 版本下最多有三个映像。它们底层是同一个系统：同样的内核、同样的更新、同样的 `roxora` 账户。

- 命令行版（`roxora-<board>-<release>-edge-<version>.img.xz`）：没有桌面，接近 Ubuntu 的服务器映像。适合通过 SSH 或串口控制台使用的开发板，下载量也最小。4 GB 的卡就能装下。
- GNOME 精简版（`...-edge-gnome-minimal-<version>.img.xz`）：Ubuntu 桌面，带 Firefox、App Center、文件、设置、终端和文本编辑器（`ubuntu-desktop-minimal`）。想要桌面就选它，其他应用以后可以再装。
- GNOME 完整版（`...-edge-gnome-<version>.img.xz`）：完整的 Ubuntu 桌面（`ubuntu-desktop`），另外还有 LibreOffice、Thunderbird 以及 Ubuntu 默认安装中的其他应用。

桌面映像的下载量为 2.2 到 2.9 GB，写入后占 7 到 9 GB；命令行映像则是 0.4 到 0.5 GB，写入后 2 到 2.7 GB。桌面映像需要 16 GB 或更大的卡或驱动器，还需要接 HDMI 显示器、键盘和鼠标。每个开发板映像都有两种内核可选，文件名中是 `edge` 或 `vendor`（这里的例子都写作 `edge`）；该选哪个见[常见问题](faq.md#which-kernel-do-the-images-use)，默认是 `edge`。也可以先装命令行映像，以后再用 `sudo apt install ubuntu-desktop-minimal` 加上桌面；这样做有什么不同，见[常见问题](faq.md#are-there-desktop-images)。

Ubuntu 版本有 24.04（`noble`）和 26.04（`resolute`），两者都是长期支持版；还有 26.10（`stonking`），Ubuntu 只支持它九个月，到 2027 年 7 月为止。除非你想要 26.10 中更新的软件包，并且会及时升级到下一个 Ubuntu 版本，否则请选 26.04。26.10 映像的内核、U-Boot 和固件与 26.04 映像相同。

## 1. 下载 {#1-download}

在网站的[下载页面](https://roxora-os.github.io/zh/download/)或[发布页面](https://github.com/roxora-os/build/releases)上找到适合你开发板的映像。下载 `.img.xz` 文件及其 `.sha256` 文件。Radxa ROCK 4D 还要下载 `-spi.img` 文件及其 `.sha256` 文件；同一块开发板、同一个 Ubuntu 版本、同一次 Roxora 发布的三个映像带有同一个引导程序，分别以各映像的名称提供。

Roxora Imager 会自己下载并核对文件；使用它的话，可以直接跳到第 3 步。

### 桌面映像分卷发布 {#desktop-images-come-in-parts}

GitHub 不接受 2 GiB 及以上的发布文件，而桌面映像比这更大，所以分卷发布：`<file>.img.xz.part1`、`<file>.img.xz.part2`（每卷最多 1900 MiB），另有一个针对合并后文件的 `<file>.img.xz.sha256`。Roxora Imager 0.1.5 及以后的版本会自己下载各卷、合并并核对。手动操作时，把每一卷和 `.sha256` 文件下载到同一个目录，再按顺序合并：

    cat roxora-<board>-<release>-edge-gnome-<version>.img.xz.part* > roxora-<board>-<release>-edge-gnome-<version>.img.xz

在 Windows 的命令提示符中：

    copy /b <file>.img.xz.part1 + <file>.img.xz.part2 <file>.img.xz

然后按下面的方法核对合并后的文件；显示 `OK` 之后就可以删除各卷。第 3 步写入的就是合并后的 `.img.xz`。下载页面和发布中的 `SHA256SUMS` 也给出了每一卷的 SHA-256，可以在合并前单独核对某一卷。

核对文件（Ubuntu 24.04 的 `<release>` 是 `noble`，Ubuntu 26.04 是 `resolute`，Ubuntu 26.10 是 `stonking`；桌面映像在 `edge` 之后还有 `-gnome-minimal` 或 `-gnome`）：

    sha256sum -c roxora-<board>-<release>-edge-<version>.img.xz.sha256
    sha256sum -c roxora-<board>-<release>-edge-<version>-spi.img.sha256   # ROCK 4D

每一行都必须以 `OK` 结尾。

从 2026.11.3 版起，每个映像还附有构建来源证明（build provenance attestation）：一份签名记录，写明构建它的 GitHub Actions 运行、提交和仓库。使用 GitHub CLI 验证：

    gh attestation verify roxora-<board>-<release>-edge-<version>.img.xz --repo roxora-os/build

由分卷合并而成的映像也可以这样验证：映像在拆分之前就整体做了证明，每一卷也有自己的证明。

## 2. Radxa ROCK 4D：把引导程序写入 SPI NOR 闪存 {#2-radxa-rock-4d-bootloader-into-spi-nor-flash}

ROCK 4D 从 SPI NOR 闪存、UFS 或 USB 启动，从不直接从 SD 卡启动。只有 SPI NOR 闪存中有 U-Boot 时，SD 卡才能启动。如果闪存是空的，或者装的是 EDK2（UEFI）固件，请先用 Roxora Imager 通过 USB（Maskrom 模式）把 Roxora 的 `-spi.img` 写进去。如果闪存中已经有主线 U-Boot，可以跳过这一步。想保留闪存中的 EDK2 固件，请改用 UEFI 映像（见[带 UEFI 固件的 RK3576 开发板](#rk3576-boards-with-uefi-firmware)）。

ArmSoM CM5-IO 不需要这一步：它的 U-Boot 和映像一起在 SD 卡或 eMMC 上。它优先从 eMMC 启动，所以如果 eMMC 上有可启动的系统，就不会用到 SD 卡。

## 3. 写入映像 {#3-write-the-image}

以下任何一种方法都可以：

- Roxora Imager：选择开发板、映像和 SD 卡。它会核对下载、写入存储卡并读回校验。
- Raspberry Pi Imager："Use custom"，然后选择 `.img.xz` 文件（桌面映像要选分卷合并后的文件）。
- 在 Linux 上，`/dev/sdX` 是 SD 卡（用 `lsblk` 确认；卡上的全部内容都会被擦除）：

      xz -dc roxora-<board>-<release>-edge-<version>.img.xz | sudo dd of=/dev/sdX bs=4M conv=fsync status=progress

如果要装到 CM5-IO 的 eMMC 上，请用 Roxora Imager 通过 USB（Maskrom 模式）把映像写进 eMMC。

## 带 UEFI 固件的 RK3576 开发板 {#rk3576-boards-with-uefi-firmware}

`generic-rk3576-uefi` 映像适用于任何运行 UEFI 固件的 RK3576 开发板，例如装有 [edk2-rk3576](https://github.com/gahingwoo/edk2-rk3576) 的 Radxa ROCK 4D 或 ArmSoM CM5-IO。它自身不带引导程序，也没有 `-spi.img` 文件：由开发板上的固件从映像启动 GRUB，并把开发板的设备树交给内核。

1. 先按固件项目的说明安装固件：edk2-rk3576 见它的[发布页面](https://github.com/gahingwoo/edk2-rk3576/releases)和[刷写指南](https://github.com/gahingwoo/edk2-rk3576/blob/main/docs/FLASHING.md)。在 ROCK 4D 上，固件装在 SPI NOR 闪存中；在 CM5-IO 上，装在 eMMC 或 SD 卡上。继续之前，请确认开发板在 HDMI 或串口控制台（1500000 波特）上显示了固件的首页。
2. 按上面第 1 步下载并核对 `roxora-generic-rk3576-uefi-<release>-<branch>-<version>.img.xz`。`<branch>` 是内核：
   - `edge`：Armbian 的内核，接近主线 Linux。它可以使用固件自带的设备树，也可以使用 Armbian 的设备树（见下文）。
   - `vendor`：Rockchip 的 BSP 内核（Linux 6.1），带有 Rockchip 自家 SDK 的驱动。它需要 Armbian 为这个内核准备的设备树，所以请先打开固件的 DTB 覆盖功能，方法见[使用 Armbian 的设备树](#using-armbians-device-tree-instead-of-the-firmwares)；固件自带的设备树是为主线 Linux 写的。它的串口控制台是 `ttyFIQ0`。
3. 把映像写入 U 盘、NVMe 硬盘或 SD 卡，方法与上面第 3 步相同（Roxora Imager、Raspberry Pi Imager，或 `xz -dc ... | sudo dd ...`）。NVMe 硬盘可以通过 USB 转接器在另一台电脑上写入。不要写到存放固件的介质上：CM5-IO 的固件在 SD 卡上时，把映像放到 NVMe 或 U 盘；固件在 eMMC 上时，SD 卡可以用。
4. 接上驱动器，给开发板通电。固件按启动顺序从各驱动器启动 `\EFI\BOOT\BOOTAA64.EFI`；如果启动了别的系统，请在它的启动管理器中选择这个驱动器。GRUB 显示菜单三秒，然后启动最新的内核。之后的首次启动和下面第 4 步相同；主机名是 `generic-rk3576-uefi`。

### 使用 Armbian 的设备树，而不是固件的 {#using-armbians-device-tree-instead-of-the-firmwares}

默认情况下，内核使用固件提供的设备树。`vendor` 映像必须改用 Armbian 的设备树；`edge` 映像可选。映像的 EFI 系统分区（`/boot/efi/dtb/rockchip/`）中也有来自已安装内核的 Armbian RK3576 设备树，每次内核更新都会刷新。要改用这些设备树启动，在 edk2-rk3576 上：

1. 开机时进入固件设置（edk2 上按 Escape）。
2. 依次进入 Device Manager、RK3576 Platform Configuration、ACPI / Device Tree。
3. 把 "Support DTB override & overlays" 设为 Enabled。"Firmware Fix-ups" 保持启用，两个路径都留空。
4. 保存，然后重启开发板。

之后固件会从它启动的驱动器加载 `\dtb\rockchip\<board>.dtb`（例如 `rk3576-rock-4d.dtb` 或 `rk3576-armsom-cm5-io.dtb`）。调试版固件这样做时会在串口控制台上打印 `FdtPlatform: Loaded FDT override`。要恢复原样，把这个选项重新设为 Disabled。如果开发板在覆盖后无法启动，开机时仍然可以进入固件设置。

通过 `apt` 更新内核时会为新内核重写 GRUB 菜单。Armbian 的内核软件包会替换它所更新的内核（每个内核分支一个软件包，而不是每个版本一个），所以菜单中每个已安装的分支只列出一个内核。GRUB 本身从 Ubuntu 软件仓库更新。

## 4. 首次启动 {#4-first-boot}

插入存储卡，接上以太网，给开发板通电。首次启动比以后多花一分钟：根文件系统会扩展到占满整张卡，cloud-init 会生成 SSH 主机密钥。

在控制台或通过 SSH 登录：

- 用户名 `roxora`，密码 `roxora`；
- 首次登录时必须修改密码；
- 主机名就是开发板名称，例如 `radxa-rock-4d`；有线网口通过 DHCP 获取地址。

root 账户已锁定，请使用 `sudo`。把开发板接入你不信任的网络之前，请先修改密码。

### 命令行映像上的 Wi-Fi {#wi-fi-on-a-command-line-image}

2026.11.4 之后的映像带有 NetworkManager 的文本界面，用来设置 Wi-Fi。在控制台或通过 SSH 运行：

    sudo nmtui

选择 "Activate a connection"，选中网络，输入密码。也可以用一行命令：

    sudo nmcli device wifi connect "<network name>" password "<password>"

连接会被保存，每次启动都会自动连上。`nmcli device` 可以查看状态。在这些映像上，NetworkManager 只管理 Wi-Fi（和移动宽带）：有线以太网仍由 systemd-networkd 管理，和以前一样，`nmcli device` 把它列为 `unmanaged`。如果列表中没有你的网络，请设置 Wi-Fi 国家代码，它决定开发板可以使用哪些信道：`sudo hwtool wifi country <code>`。

映像中带有 `hwtool`，用于开发板的硬件设置：`hwtool info` 显示它检测到的硬件，`hwtool --help` 列出它能修改的设置。

### 桌面映像的首次启动 {#first-boot-of-a-desktop-image}

桌面映像会在 HDMI 上显示登录界面（GDM）。选择用户 `roxora`，输入密码 `roxora`。随后登录界面会提示必须修改密码：再输入一次 `roxora` 作为当前密码，然后输入两次新密码；新密码需符合 Ubuntu 的密码规则。之后桌面启动。

首次启动比以后多花几分钟。除了扩展根文件系统，snapd 还要安装映像中自带的 snap（Firefox、App Center 以及它们依赖的 snap）；在它完成之前，这些应用的图标不会出现在应用列表中，或者无法启动。这一步不需要联网。

SSH 的用法和命令行映像相同，账户也相同；先通过 SSH 或在控制台上修改密码，对登录界面同样有效。网络由 NetworkManager 管理，和其他 Ubuntu 桌面一样：有线以太网通过 DHCP 获取地址，Wi-Fi 在系统菜单中设置（`nmtui` 和 `nmcli` 也可以用）。

应用列表中有 Hardware Tool（`hwtool` 的 GTK 应用），`hwtool` 命令的用法和命令行映像相同。Roxora Imager 也在其中，可以把 Roxora 映像写入 U 盘，以及插在 USB 读卡器里的 SD 卡；它不提供开发板自己的 SD 卡槽、eMMC 或 NVMe（要把系统迁移到 eMMC 或 NVMe，请使用 `hwtool boot migrate`）。它随系统的其他软件包一起更新（见[更新](#5-updates)）。壁纸是 Roxora 的 Facet；其他 Roxora 壁纸和 Ubuntu 的壁纸在“设置”的“外观”中。

## 5. 更新 {#5-updates}

Ubuntu 软件包来自 Ubuntu 软件仓库；内核、设备树、U-Boot 和固件软件包来自 Armbian 的仓库；Roxora 自己的软件包来自 [Roxora 的仓库](https://roxora-os.github.io/apt/)：

    sudo apt update && sudo apt full-upgrade

和 Ubuntu 服务器版一样，Ubuntu 软件包的安全更新会自动安装（unattended-upgrades）；其他更新用上面的命令获取。在桌面映像上，snap 会和 Ubuntu 上一样自动从 snap 商店更新。

### 更新到新的 Roxora 发布 {#updating-to-a-new-roxora-release}

从 2026.11.5 版起，映像中已经设置好 Roxora 的 apt 仓库，并装有对应版本类型的发布软件包：`roxora-cli`、`roxora-desktop-gnome-minimal` 或 `roxora-desktop-gnome`，以及它们共用的 `roxora-release`。新的 Roxora 发布推出后，几小时内它的发布软件包就会进入仓库，上面的命令会把它们装上：只要软件包能带来的，系统就会得到那次发布对映像所做的改动。这包括该版本类型的新软件包（2026.11.5 为命令行映像加入了 NetworkManager，2026.11.6 为桌面映像加入了 Roxora Imager）、hwtool 和壁纸的新版本、Roxora 的 apt 源和优先级设置、cloud-init 的设置，以及 apt 无法表达、由软件包运行一次的发布步骤。`cat /etc/roxora-release` 会显示发布版本和版本类型。

更新不会做的事：不会重复首次启动（账户、SSH 主机密钥、根文件系统的大小都保持不变）；不会把新的引导程序写入 SPI 闪存或存储卡（方法见第 2 步和[硬件测试](hardware-test.md)）；也不会重启，新内核在下次重启后生效，和任何内核更新一样。你修改过的配置文件仍归你管：发布软件包带来其中某个文件的新版本时，apt 会先询问再替换，和 Ubuntu 对待自家软件包一样。

2026.11.4 及之前的映像没有这个仓库。请在控制台或通过 SSH 添加一次仓库及其密钥：

<!-- roxora-join:begin -->

    sudo curl -fsSL -o /usr/share/keyrings/roxora-archive-keyring.gpg https://roxora-os.github.io/apt/roxora-archive-keyring.gpg
    gpg --show-keys /usr/share/keyrings/roxora-archive-keyring.gpg
    . /etc/os-release && printf 'Types: deb\nURIs: https://roxora-os.github.io/apt\nSuites: %s\nComponents: main\nSigned-By: /usr/share/keyrings/roxora-archive-keyring.gpg\n' "${VERSION_CODENAME}" | sudo tee /etc/apt/sources.list.d/roxora.sources
    sudo apt update

<!-- roxora-join:end -->

第二条命令会显示密钥：它的指纹必须是 `07353CCFAF21725418E3CE4798FC2BE6A9A8952D`。如果不是，请删除这个文件并停止操作。然后安装与你的映像版本类型对应的发布软件包：

| 映像 | 命令 |
| --- | --- |
| 命令行版 | `sudo apt install --no-install-recommends roxora-cli` |
| GNOME 精简版 | `sudo apt install --no-install-recommends roxora-desktop-gnome-minimal` |
| GNOME 完整版 | `sudo apt install --no-install-recommends roxora-desktop-gnome` |

`apt list --installed 'ubuntu-desktop*'` 可以分辨桌面映像：GNOME 精简版会列出 `ubuntu-desktop-minimal`，GNOME 完整版会列出 `ubuntu-desktop`，命令行映像两者都没有。`--no-install-recommends` 让系统得到与新映像相同的软件包，不多也不少（不加这个选项，apt 会在命令行映像上为 NetworkManager 加装 ModemManager 和 PPP）。发布软件包会接管映像中已有的 Roxora 配置文件：apt 源和优先级设置，以及 cloud-init 的设置。没改过的文件会被替换成它自带的版本；你改过的，apt 会先询问。最后运行

    sudo apt update && sudo apt full-upgrade

从此以后，这条命令会带来每一次新的发布。

### 从 Ubuntu 24.04 升级到 26.04 {#from-ubuntu-2404-to-2604}

目前还不支持升级已安装系统的 Ubuntu 版本：下面的步骤在 CI 中针对 chroot 里的映像可以通过，但还没有人在升级后启动过开发板。在此之前，写入 26.04 映像是稳妥的做法。如果要尝试，请先备份数据。

<!-- roxora-release-upgrade:noble:begin -->

    sudo apt update && sudo apt full-upgrade
    sudo do-release-upgrade

<!-- roxora-release-upgrade:noble:end -->

系统需要先有 Roxora 的仓库和发布软件包（2026.11.5 及以后的任何映像都有，或者按上文添加）。之后升级程序会把 Roxora 和 Armbian 的源与 Ubuntu 自己的源一起切换到 26.04（`roxora-release` 在 `/etc/update-manager/release-upgrades.d/roxora.cfg` 中列出了它们），并安装 26.04 的发布软件包，由它们处理其余部分。其他第三方源（例如 PPA）会被停用，和 Ubuntu 上一样。接受升级程序的建议，在它要求时重启。之后 `cat /etc/roxora-release` 会显示 `ROXORA_UBUNTU_CODENAME=resolute`。升级后的系统与全新的 26.04 映像有哪些不同，见 [architecture.md](architecture.md#ubuntu-release-upgrades)（英文）。

### 从 Ubuntu 26.04 升级到 26.10 {#from-ubuntu-2604-to-2610}

目前还不能升级。Ubuntu 还没有开放从 26.04 到 26.10 的升级：2026-11-16 时，它的可升级版本列表（<https://changelogs.ubuntu.com/meta-release>）中还没有 26.10，所以 `do-release-upgrade` 会提示 "No new release found"。请直接写入 26.10 映像。等 Ubuntu 提供升级后，用下面的命令升级；CI 现在已经在 chroot 中运行这些命令（在那之前用 `do-release-upgrade -d` 代替 `do-release-upgrade`），但还没有人在开发板上试过。这还需要一个带有 26.10 映像的 Roxora 发布：只有从那时起，Roxora 的仓库才提供 26.10 的发布软件包。26.10 只支持到 2027 年 7 月（见[选择映像](#which-image)）；之后，运行它的系统必须升级到下一个 Ubuntu 版本。

<!-- roxora-release-upgrade:resolute:begin -->

    sudo sed -i 's/^Prompt=.*/Prompt=normal/' /etc/update-manager/release-upgrades
    sudo apt update && sudo apt full-upgrade
    sudo do-release-upgrade

<!-- roxora-release-upgrade:resolute:end -->

Ubuntu 的 LTS 版本只提供升级到下一个 LTS 版本；`Prompt=normal` 让升级程序也提供 26.10（以及之后的版本）。之后的升级过程与从 24.04 升级相同，只有一点不同：Armbian 没有 26.10 的套件，所以升级程序找不到时会停用硬件仓库的源，而 26.10 的 `roxora-release` 会用 26.04 的套件重新启用它，26.10 系统会一直使用这个套件（内核、U-Boot 和固件不变）。之后 `cat /etc/roxora-release` 会显示 `ROXORA_UBUNTU_CODENAME=stonking`。

## 问题反馈 {#problems}

请在 <https://github.com/roxora-os/build/issues> 报告问题。内核和硬件问题应该报告到哪里，见[常见问题](faq.md)。
