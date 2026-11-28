# 常见问题

<!--
Simplified Chinese translation of docs/faq.md in roxora-os/build,
translated from commit 8efb440e5c95. Headings keep the English document's
ids ({#...}) so links to /faq/#... work in both languages.
tools/check_translations.py compares that commit with the newest one.
-->

## Roxora 是什么？ {#what-is-roxora}

Roxora 是为 Rockchip 开发板制作的映像，把 Armbian 的内核、设备树、U-Boot 和固件与原版 Ubuntu 用户空间结合在一起。只有硬件相关的软件包来自 Armbian，其他一切都来自 Ubuntu 软件仓库。具体做法见 [architecture.md](architecture.md)（英文）。

## 在这些开发板上运行 Ubuntu，只有 Roxora 一种方式吗？ {#is-roxora-the-only-way-to-run-ubuntu-on-these-boards}

不是。开发板厂商和其他项目也发布了各自的映像。Roxora 的特点是原版 Ubuntu 用户空间加上 Armbian 的内核和引导程序。

## 为什么不直接用 Armbian 的映像？ {#why-not-armbians-own-images}

Armbian 的映像带有 Armbian 自己的一套设置：首次启动向导、配置工具和它自己的默认值。Roxora 面向想要 Ubuntu 原本那套系统的人。两者使用同样的内核和引导程序。如果你想用 Armbian 的工具，请使用 Armbian 的映像。

## 映像使用什么内核？ {#which-kernel-do-the-images-use}

有两种，映像名称中会写明：`edge` 或 `vendor`。

- `edge` 是 Armbian 基于主线 Linux 构建的内核（按 [`armbian.ref`](../armbian.ref) 中的 armbian/build 提交，为 7.3.y）。除非你需要下面列出的功能，否则就选它。它的驱动是上游驱动，跟随新的内核版本，硬件测试也是用这个内核做的。
- `vendor` 是 Armbian 构建的 Rockchip 自家内核（Linux 6.1）。需要只有 Rockchip 内核才有的功能时选它。在固定的提交下，它的配置内置了：
  - Rockchip 的 NPU 驱动（`CONFIG_ROCKCHIP_RKNPU`），也就是 Rockchip 的 RKNN 运行时（`librknnrt`）所对接的驱动；
  - Rockchip 的 MPP 视频服务（`CONFIG_ROCKCHIP_MPP_SERVICE`）及其硬件解码、编码、JPEG 和 AV1 单元（`_MPP_RKVDEC2`、`_MPP_RKVENC2`、`_MPP_JPGDEC`、`_MPP_AV1DEC` 等），供 Rockchip 的 MPP 库和基于它的程序使用；
  - Rockchip 的摄像头、ISP、RGA 和 HDMI 输入驱动（`CONFIG_VIDEO_ROCKCHIP_*`）。

  这些都只是内核驱动。Roxora 没有安装与之配套的任何 Rockchip 用户空间软件（没有 RKNN 运行时，也没有 MPP 库）：Ubuntu 不打包它们，需要你从自己信任的来源添加。每个驱动能否在某块开发板上工作，还取决于 Rockchip 内核中该开发板的设备树，而 Roxora 还没有测试过其中任何一项。代价是：内核较旧，只能得到 Rockchip 的修复而得不到主线的修复；没有主线的 `rocket` NPU 驱动（所以不能用 charsiu）；测试也更少：Roxora 还没有在开发板上启动过任何 vendor 映像。

两种内核上的桌面相同：Ubuntu 的 Mesa，运行在内核的 panfrost 驱动上。见下一个问题。

## vendor 内核上的桌面使用 Rockchip 的 Mali 驱动吗？ {#does-the-desktop-on-the-vendor-kernel-use-rockchips-mali-driver}

不使用。vendor 桌面映像和 edge 映像完全一样，使用 Mesa 和 panfrost 驱动。内核中没有 Rockchip 的 Mali 驱动，映像中也没有 `libmali`。

原因在于 Armbian 构建 vendor 内核的方式。Rockchip 的内核源码树中有两个驱动支持 RK3576 的 Mali-G52：Arm 自己的驱动（kbase，`CONFIG_MALI_BIFROST`），只能配合 Arm 闭源的 `libmali` 用户空间使用；以及 Mesa 使用的开源 `panfrost` 驱动。Armbian 构建 vendor 内核时启用了 panfrost（`CONFIG_DRM_PANFROST=m`），没有启用 Arm 的驱动，所以在 Roxora 的 vendor 映像上，GPU 由 panfrost 驱动，用户空间是该 Ubuntu 版本的 Mesa。`verify-image.sh` 会在内核配置中检查这两点。桌面能否在这些开发板上以硬件加速运行，还没有在硬件上测试过；在 edge 内核上已经测试过（ROCK 4D）。

因此任何映像中都没有 `libmali`，装上它也无法工作：它没有可以对接的内核驱动。它还会用自己的库替换 Mesa 的 EGL 和 GBM 库，而 Armbian 针对另一块 RK3576 开发板的说明提到，GNOME 的 Wayland 会话在它上面会崩溃。需要 Arm 驱动的软件（例如 Rockchip 的 OpenCL）需要不同于 Armbian 的内核构建。

## 支持硬件视频解码和 NPU 吗？ {#are-hardware-video-decoding-and-the-npu-supported}

这里说的是使用 Armbian `edge` 内核（基于主线 Linux 构建）的映像；`vendor` 内核见[映像使用什么内核？](#which-kernel-do-the-images-use)。GPU 和视频解码器使用上游内核驱动，用户空间来自 Ubuntu 软件仓库：GPU 用 mesa，视频解码器用 V4L2。能用到什么程度，取决于上游内核以及该 Ubuntu 版本（24.04、26.04 或 26.10）中的软件版本。

在 ROCK 4D 上，edge 内核带有 NPU 驱动：映像中附带主线的 Rocket 驱动（`rocket.ko`），开发板的设备树启用了两个 NPU 核心。

[charsiu](https://github.com/gahingwoo/charsiu) 是一个面向 RK3576 NPU 的大语言模型运行时，直接调用这个驱动。它不在映像中；请从 Armbian 的仓库安装（apt 的优先级设置只为这一个软件包开了例外），再获取一个模型：

    sudo apt install charsiu
    sudo charsiu-get llama3.2-1b-q8      # the model directory belongs to root
    charsiu "What is a single-board computer?"

其他程序通过 Mesa 的 Teflon delegate 使用 Rocket 驱动，而 Ubuntu 24.04 中的 Mesa 比支持 Rocket 的 Mesa 版本要旧。Rockchip 自己的 RKNN 运行时需要基于 Rockchip 内核的 Armbian `vendor` 内核分支：可以从 `vendor` 映像开始，也可以用 [hwtool](https://github.com/roxora-os/hwtool) 把已安装的系统切换到这个分支，之后再切回来（`hwtool kernel switch vendor`，然后 `hwtool kernel revert`）。

在 ROCK 4D 上用 Roxora 2026.11.3（Ubuntu 26.04，edge 内核 7.3.3）测试过：`/dev/accel/accel0` 和 Rocket 驱动都在，apt 从 Armbian 只安装了 charsiu，没有其他软件包；Llama 3.2 1B（Q8）回答速度约为每秒 12 个 token（提示处理约 41 个）。CM5-IO 还没有测试。

## 第一次怎么登录？ {#how-do-i-log-in-the-first-time}

接上串口控制台（1500000 波特，8N1）或带 DHCP 的有线以太网，以 `roxora` 登录，密码 `roxora`。无论在控制台还是通过 SSH，都必须马上设置新密码。root 账户已锁定，请使用 `sudo`。桌面映像会在登录界面提出同样的要求（见[桌面映像的首次启动](install.md#first-boot-of-a-desktop-image)）。

首次启动时，cloud-init 还会生成新的 SSH 主机密钥，把根分区扩展到整张卡或整个 eMMC 的大小，并通过 DHCP 启用有线以太网。主机名就是开发板名称，例如 `radxa-rock-4d`。

如果想在首次启动时设置自己的用户、SSH 密钥、主机名或网络，请在开发板第一次启动之前，插上一个文件系统卷标为 `CIDATA` 的 U 盘，在上面放入 cloud-init NoCloud 格式的 `user-data` 和 `meta-data` 文件。cloud-init 会先读取映像自带的种子，再读取 `CIDATA` 文件系统：那里的 `user-data` 会替换映像的 `user-data`，`meta-data` 会与之合并。无论哪种情况，`roxora` 账户都存在；它属于映像本身，而不是 cloud-init 的种子。参见 cloud-init 的 [NoCloud 文档](https://docs.cloud-init.io/en/latest/reference/datasources/nocloud.html)。

## 更新来自哪里？ {#where-do-updates-come-from}

- Ubuntu 软件包来自 Ubuntu 软件仓库（`ports.ubuntu.com`）。系统装有 unattended-upgrades，会按 Ubuntu 的默认设置自动安装安全更新。
- 硬件软件包（`linux-image-*`、`linux-dtb-*`、`linux-headers-*`、`linux-u-boot-*`、`armbian-firmware*`）来自 Armbian 的仓库（`apt.armbian.com`）。Ubuntu 默认的 unattended-upgrades 设置不包括这个仓库，所以这些更新要通过 `sudo apt update && sudo apt full-upgrade` 获取。
- 除此之外，不会从 Armbian 的仓库安装或升级任何东西；例外是你自己安装的 charsiu（见上面关于 NPU 的回答）。这由 apt 优先级设置保证（见 [architecture.md](architecture.md#where-packages-come-from)，英文）。
- 如果 Armbian 的仓库没有为某块开发板提供某个硬件软件包，它会保持映像中的版本。
- ROCK 4D 的 Wi-Fi 驱动（AIC8800）在构建映像时从 Radxa 的 GitHub 发布下载，并用 DKMS 安装。DKMS 会为每个新内核重新编译它，但 apt 不会更新这个驱动本身。

- Roxora 自己的软件包（hwtool、壁纸和发布软件包）来自 Roxora 的仓库（`roxora-os.github.io/apt`），用 Roxora 的密钥签名。优先级设置只允许从那里获取 `roxora-*` 软件包。这些也要通过 `sudo apt update && sudo apt full-upgrade` 获取，不会自动安装。

新的 Roxora 映像以 roxora-os/build 的 [GitHub 发布](https://github.com/roxora-os/build/releases)形式发布。已安装的系统不需要它们：下一个问题说明了已安装的系统如何升级到新的发布。

## 不写入新映像，怎么升级到新的 Roxora 发布？ {#how-do-i-get-to-a-new-roxora-release-without-writing-a-new-image}

从 2026.11.5 版起，用 `sudo apt update && sudo apt full-upgrade` 即可：每次发布都会推出发布软件包，把这次发布对映像的改动带给已安装的系统。2026.11.4 及之前的映像需要先添加一次 Roxora 的仓库。两者都在[更新到新的 Roxora 发布](install.md#updating-to-a-new-roxora-release)中说明。新的引导程序不包括在内。

## apt update 提示 Roxora 的 Release 文件已过期 {#apt-update-says-roxoras-release-file-is-expired}

    E: Release file for https://roxora-os.github.io/apt/dists/noble/InRelease is expired (invalid since ...)

Roxora 仓库的签名每次有效 10 天，它的工作流每隔几小时会重新签名一次，所以出现这个提示说明发布已经停止。Ubuntu 和 Armbian 的更新仍然可以安装，Roxora 的则不行，而且 `apt update` 会以错误退出。请报告这个问题（见下文）；仓库重新发布后，下一次 `apt update` 就会恢复正常，开发板上不需要做任何改动。在此期间要更新其他部分，可以运行 `sudo apt -o Acquire::Check-Valid-Until=false update`。过期机制是为了防止有人把旧的仓库副本冒充为最新版本，所以不要把这个设置改成永久的。

## 能从 Ubuntu 24.04 升级到 26.04 吗？ {#can-i-upgrade-from-ubuntu-2404-to-2604}

目前还不支持。在 CI 中，`sudo do-release-upgrade` 对 2026.11.5 及以后的 Roxora 可以工作，Roxora 和 Armbian 的源由升级程序自己切换，但还没有在开发板上运行过。步骤见[安装 Roxora](install.md#from-ubuntu-2404-to-2604)；在有开发板通过这些步骤之前，写入 26.04 映像是稳妥的做法。

## 能从 Ubuntu 26.04 升级到 26.10 吗？ {#can-i-upgrade-from-ubuntu-2604-to-2610}

还不能：Ubuntu 还没有开放这次升级（2026 年 11 月），所以请写入 26.10 映像。开放之后，设置 `Prompt=normal` 时升级程序就会提供 26.10；升级还需要 26.10 的发布软件包，从第一个带有 26.10 映像的 Roxora 发布起，Roxora 的仓库中就会有。CI 已经在 chroot 中运行这些步骤（在 Ubuntu 开放升级之前用 `do-release-upgrade -d`）；还没有人在开发板上运行过。步骤见[安装 Roxora](install.md#from-ubuntu-2604-to-2610)。Ubuntu 对 26.10 的支持到 2027 年 7 月为止，对 26.04 的支持到 2031 年。

## 能更新内核，再退回去吗？ {#can-i-update-the-kernel-and-go-back}

可以，用 apt。开发板只启动已安装的那一个内核，目前还没有启动菜单。要退回去，用 `apt install --allow-downgrades` 安装较旧版本的内核和 dtb 软件包。具体命令见 [hardware-test.md](hardware-test.md#b7-roll-back-the-kernel) 的 B7 步（英文）。

## ROCK 4D 为什么不从 SD 卡启动？ {#why-does-the-rock-4d-not-boot-from-the-sd-card}

ROCK 4D 的启动 ROM 从 SPI NOR 闪存、UFS 或 USB 启动，从不从 SD 卡启动。SPI 闪存中必须有主线 U-Boot，再由它启动 SD 卡。CM5-IO 则优先从 eMMC 启动，其次才是 SD 卡。见[安装 Roxora](install.md#2-radxa-rock-4d-bootloader-into-spi-nor-flash) 第 2 步。

## 怎么连接 Wi-Fi？ {#how-do-i-connect-to-wi-fi}

桌面映像：在系统菜单中连接。命令行映像（2026.11.4 之后）：用 `sudo nmtui`，或 `sudo nmcli device wifi connect "<network name>" password "<password>"`。在命令行映像上，NetworkManager 只管理 Wi-Fi；有线以太网仍由 systemd-networkd 管理，所以用网线连接的开发板不受影响。在较旧的命令行映像上，先安装它：`sudo apt install network-manager` 会得到同样的设置。

## 有桌面映像吗？ {#are-there-desktop-images}

有。除了命令行映像，每块开发板还有两个带 Ubuntu GNOME 桌面、使用 `edge` 内核的映像：`gnome-minimal`（`ubuntu-desktop-minimal`）和 `gnome`（`ubuntu-desktop`）。见[选择映像](install.md#which-image)。桌面全部是 Ubuntu 自己的软件包和 snap，不含 Armbian 桌面构建中的任何东西；Roxora 只加入了自己的壁纸和 Hardware Tool 应用。

也可以在命令行映像上用 `sudo apt install ubuntu-desktop-minimal` 安装桌面。这样得到的结果与桌面映像有三点不同：apt 会从 snap 商店下载 Firefox snap，而不是使用映像中自带的；cloud-init 会继续写入有线网络的配置（实际仍由 NetworkManager 管理）；systemd-networkd 保持启用，这正是后面一个问题要说的。

## 为什么桌面上的默认用户不是由设置向导创建的？ {#why-is-the-default-user-not-created-by-a-setup-wizard-on-the-desktop}

Ubuntu 的桌面映像在显示器上通过设置向导创建第一个用户。Roxora 的桌面映像沿用命令行映像的账户，即 `roxora`，首次登录时必须修改密码，这样无论哪种映像，都可以不接显示器、通过 SSH 或串口控制台以同样的方式完成设置。登录界面会要求输入新密码。

## 安装桌面后，开发板启动要多花两分钟 {#the-board-takes-two-minutes-longer-to-boot-after-installing-a-desktop}

这说的是在命令行映像上安装桌面的情况；桌面映像没有这个问题。桌面会带来 NetworkManager，由它代替 systemd-networkd 管理有线网络。而 `systemd-networkd-wait-online` 仍在等待 systemd-networkd 启用网络连接，两分钟后才放弃。装了桌面之后不再需要它：

    sudo systemctl disable systemd-networkd-wait-online.service

## Firefox 中的中文、日文或韩文显示为方框 {#firefox-shows-boxes-instead-of-chinese-japanese-or-korean-text}

在 2026.11.4 之前、没有 `/usr/share/fonts` 的命令行映像上安装桌面后，可能会出现这种情况。桌面映像没有这个问题：在 snapd 于首次启动时设置 Firefox 之前，字体就已经就位。如果 apt 先安装了 Firefox snap，后安装字体软件包，snapd 设置 Firefox 时就没有系统字体，之后安装的字体 Firefox 也看不到。重新连接这个 snap 的 desktop 接口，snapd 会带着字体重新设置它：

    sudo snap disconnect firefox:desktop
    sudo snap connect firefox:desktop

然后重启 Firefox。

## Roxora 与 Ubuntu、Armbian 或 Rockchip 有隶属关系吗？ {#is-roxora-affiliated-with-ubuntu-armbian-or-rockchip}

没有。Roxora 基于 Ubuntu 和 Armbian，但与 Canonical、Armbian 项目和 Rockchip 均无隶属关系，也未获得它们的认可。
