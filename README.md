<p align="center">
  <a href="https://mryofc.vercel.app">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg" />
      <img src="assets/header-light.svg" alt="Yan Henridev — a young person who loves building things" width="900" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://mryofc.vercel.app">mryofc.vercel.app</a>
  &nbsp;·&nbsp;
  <a href="https://x.com/Yanhenriqueofc">@Yanhenriqueofc</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/yanhenrique-dev">@yanhenrique-dev</a>
</p>

<p align="center"><img src="assets/divider.svg" alt="" width="900" /></p>

```
yan; Yan Henridev; Yan Henrique; yanhenrique-dev; mryofc; wtv
```

### About

Just a young person who loves building things:

- Developer from Brazil, building tools under **Ycorp**
- I work mostly in Rust and TypeScript, with C++ / Qt when a desktop wants to feel native — plus HTML, CSS and a bit of Luau
- Currently building **OpenScrcpy**, **WhatsPlus** and **KernelCode**: Android on the desktop, a native WhatsApp client, and a nicer face for OpenCode sessions

### Toolbox

<p>
  <img src="https://skillicons.dev/icons?i=rust,ts,js,cpp,qt,lua,tauri,react,html,css,linux,git" alt="tech stack" />
</p>

<p align="center"><img src="assets/divider.svg" alt="" width="900" /></p>

### Projects

<a href="https://github.com/yanhenrique-dev/OpenScrcpy">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/openscrcpy-dark.svg" />
    <img src="assets/openscrcpy-light.svg" alt="OpenScrcpy: mirror, control and use your Android device from the desktop" width="860" />
  </picture>
</a>

#### [OpenScrcpy](https://github.com/yanhenrique-dev/OpenScrcpy)

Android on your desktop: mirror the screen, use the phone as a webcam, open a virtual display, or route its microphone to your computer — built on scrcpy and adb in Rust with GPUI, with no webview, Node.js or TypeScript inside. Runs on Linux x86_64, macOS 11+ (universal) and Windows 10/11 x64.

Device-aware options probe the connected phone's Android SDK, encoders and cameras, so impossible modes are disabled with a visible reason instead of failing mid-session. There's wireless pairing with history, HID/OTG keyboard and mouse (including a control-only Pure HID mode), a Linux virtual microphone with optional RNNoise filtering for OBS or Discord, mirror-audio routing, drag-and-drop APK installs, tray and notifications, one-click verified adb/scrcpy setup and signed AppImage updates. Localized in eight languages.

**2.6.2** is the current release. Linux is the most complete build (tray, virtual microphone, signed in-app updates); macOS and Windows carry the full capture and control UI, and their update dialog links straight to the matching package. MITNC-1.0.

<sub>[releases](https://github.com/yanhenrique-dev/OpenScrcpy/releases/latest) · [source](https://github.com/yanhenrique-dev/OpenScrcpy) · [donate](https://pt.liberapay.com/mryofc/)</sub>

<br/>

<a href="https://github.com/yanhenrique-dev/whatsplus-releases">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/whatsplus-dark.svg" />
    <img src="assets/whatsplus-light.svg" alt="WhatsPlus: a native WhatsApp client for Linux, macOS and Windows" width="860" />
  </picture>
</a>

#### [WhatsPlus](https://github.com/yanhenrique-dev/whatsplus-releases)

A native WhatsApp client for Linux, macOS and Windows, written in Rust with egui, fastframe and whatsapp-rust. It's a personal fork of ZapFast Plus — itself a fork of [ZapFast](https://github.com/crmne/zapfast) by Carmine Paolino — that adds privacy, productivity, media, status and interface options: ghost mode, freeze last seen, anti-delete, view-once preservation, scheduled messages, auto-replies, a download manager, per-chat wallpapers and more, with the archive encrypted by SQLCipher and its key kept in the OS keyring.

The source is private; installers, archives, checksums and update signatures are published in [whatsplus-releases](https://github.com/yanhenrique-dev/whatsplus-releases). **0.33.0** is the current build. Not affiliated with WhatsApp, Meta, ZapFast or ZapFast Plus — use at your own risk.

<sub>[download](https://github.com/yanhenrique-dev/whatsplus-releases/releases/latest) · [release repo](https://github.com/yanhenrique-dev/whatsplus-releases) · [whatsapp-rust](https://github.com/oxidezap/whatsapp-rust)</sub>

<br/>

<a href="https://github.com/yanhenrique-dev/KernelCode">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/kernelcode-dark.svg" />
    <img src="assets/kernelcode-light.svg" alt="KernelCode: a desktop GUI for OpenCode sessions on Linux" width="860" />
  </picture>
</a>

#### [KernelCode](https://github.com/yanhenrique-dev/KernelCode)

A desktop GUI for OpenCode sessions on Linux. It runs the OpenCode CLI you already installed and signed in to, and turns sessions into tabs: the composer is the input, the transcript is the workspace, and split panes let you compare work side by side. It doesn't sell tokens.

Projects keep sessions organized with a file browser and diff review, git worktrees give parallel tasks their own checkout, and an editor and terminal live in the same workspace. A usage chip in the footer shows the 5-hour, weekly and monthly allowances with reset countdowns; `/operator` lets an agent open sessions and manage worktrees; and on Wayland there's optional KWin background blur. English and Brazilian Portuguese interface following the system language, Tauri 2 + Rust + React, packaged as `.deb`, `.rpm` and AppImage.

**0.21.1** is current. Early maturity — Monos and remote sessions are experimental. Requires OpenCode v2 (2.4.2 tested) and Wayland; MITNC-1.0.

<sub>[download](https://github.com/yanhenrique-dev/KernelCode/releases/latest) · [source](https://github.com/yanhenrique-dev/KernelCode) · [appearance docs](https://github.com/yanhenrique-dev/KernelCode/blob/main/docs/appearance.md)</sub>

<br/>

<a href="https://github.com/yanhenrique-dev/QtScrcpyKde">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/qtscrcpy-kde-dark.svg" />
    <img src="assets/qtscrcpy-kde-light.svg" alt="QtScrcpy KDE: Android mirroring for KDE Plasma 6 and Wayland, in Brazilian Portuguese" width="860" />
  </picture>
</a>

#### [QtScrcpy KDE](https://github.com/yanhenrique-dev/QtScrcpyKde)

A fork of [QtScrcpy](https://github.com/barry-ran/QtScrcpy) focused on KDE Plasma 6, real Wayland and a 100% Brazilian Portuguese experience. It keeps the original's lightness — USB or Wi-Fi mirroring, 30–60 fps, multi-device control, audio, key mapping — and fixes what modern Linux desktops ran into.

223 translated strings with live switching between PT-BR, EN, ZH, JP, KO and PT-PT; a theme that follows Breeze (System / Light / Dark) and reacts to `colorSchemeChanged`; XDG config that persists inside the AppImage; native Wayland with `xdg-desktop-portal` and KWin gestures; C++17 with `Dialog` split into widgets; a translated `.desktop` file and validated AppStream metadata. Qt 6.5+, CMake / Ninja, Apache-2.0.

<sub>[source](https://github.com/yanhenrique-dev/QtScrcpyKde) · [upstream](https://github.com/barry-ran/QtScrcpy) · [telegram](https://t.me/+Ylf_5V_rDCMyODQ1)</sub>

<br/>

<a href="https://github.com/yanhenrique-dev/kde-plasma-loading">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/kde-plasma-loading-dark.svg" />
    <img src="assets/kde-plasma-loading-light.svg" alt="Cadê Plasma Loading: an animated splash screen for KDE Plasma 6" width="860" />
  </picture>
</a>

#### [Cadê Plasma Loading](https://github.com/yanhenrique-dev/kde-plasma-loading)

An animated splash screen for KDE Plasma 6: the Cadê Plasma logo drawn as 100 transparent PNG frames (400×400) looping every 2.5 s at 40 fps, in a QML splash page over black. Install it from System Settings → Colors & Themes → Splash Screen → Get New…, run `./install.sh`, or install the release tarball with `kpackagetool6 -t Plasma/LookAndFeel -i`.

The frames come from a browser renderer in `source/` (`render-loop.html` + `render-frames.cjs`), so the whole animation can be rebuilt. Requires Plasma 6; MIT.

<sub>[release](https://github.com/yanhenrique-dev/kde-plasma-loading/releases/latest) · [source](https://github.com/yanhenrique-dev/kde-plasma-loading) · [preview](https://github.com/yanhenrique-dev/kde-plasma-loading/blob/main/screenshots/preview.webp)</sub>

<br/>

<a href="https://github.com/yanhenrique-dev/development-harness">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/development-harness-dark.svg" />
    <img src="assets/development-harness-light.svg" alt="development-harness: a plan-driven development harness plugin for OpenCode" width="860" />
  </picture>
</a>

#### [development-harness](https://github.com/yanhenrique-dev/development-harness)

A personal mirror of [andrescevp/development-harness](https://github.com/andrescevp/development-harness): an [OpenCode](https://opencode.ai) V2 plugin that bundles an opinionated, plan-driven development harness with 8 agents and 17 skills. `main` tracks upstream plus the research-agent proposal merged from `develop` ([upstream issue #3](https://github.com/andrescevp/development-harness/issues/3) · [PR #4](https://github.com/andrescevp/development-harness/pull/4)).

The loop is five steps — plan, execute in phases, review, verify and document — with dual-status tracking and halt-on-blocker safeguards. It adds `dh_plan_*` tools for plans in `docs/plans`, DuckDB sheet tools, logged command execution and a full QA gate: Biome, Knip, jscpd, dependency-cruiser, OSV-Scanner, Semgrep, Vitest and TypeScript.

<sub>[source](https://github.com/yanhenrique-dev/development-harness) · [upstream](https://github.com/andrescevp/development-harness) · [research-agent PR](https://github.com/yanhenrique-dev/development-harness/pull/1)</sub>

<br/>

> More at **[mryofc.vercel.app](https://mryofc.vercel.app)** and **[github.com/yanhenrique-dev](https://github.com/yanhenrique-dev)**

<p align="center"><img src="assets/divider.svg" alt="" width="900" /></p>

### Elsewhere

<p>
  <a href="https://mryofc.vercel.app"><img src="https://img.shields.io/badge/website-mryofc.vercel.app-007a2f?style=for-the-badge&logo=safari&logoColor=white" alt="website" /></a>
  <a href="https://x.com/Yanhenriqueofc"><img src="https://img.shields.io/badge/X-@Yanhenriqueofc-0c1f14?style=for-the-badge&logo=x&logoColor=white" alt="X" /></a>
  <a href="https://www.instagram.com/mryhofc/"><img src="https://img.shields.io/badge/instagram-@mryhofc-002776?style=for-the-badge&logo=instagram&logoColor=white" alt="instagram" /></a>
  <a href="https://www.tiktok.com/@ithe.y"><img src="https://img.shields.io/badge/tiktok-@ithe.y-0c1f14?style=for-the-badge&logo=tiktok&logoColor=FFDF00" alt="tiktok" /></a>
  <a href="mailto:yanhenriquedev@gmail.com"><img src="https://img.shields.io/badge/email-yanhenriquedev@gmail.com-007a2f?style=for-the-badge&logo=gmail&logoColor=white" alt="email" /></a>
</p>

### Downloads

<p align="center">
  <img src="assets/downloads.gif" alt="Total release asset downloads across all public repositories" />
  <br/>
  <sub>Release file downloads across all my public repositories · refreshed every 6 hours</sub>
  <br/>
  <sub>Counts each file download, including pre-releases; excludes source ZIPs and clones. <a href="assets/downloads.json">Breakdown by repository</a> · artwork via <a href="https://github.com/journey-ad/Moe-Counter">Moe Counter</a></sub>
</p>

### Stats

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-stats-extended.vercel.app/api?username=yanhenrique-dev&show_icons=true&hide_border=true&hide_title=true&bg_color=00000000&title_color=1fc35c&icon_color=ffdf00&text_color=eef7ef&ring_color=1fc35c" />
    <img src="https://github-stats-extended.vercel.app/api?username=yanhenrique-dev&show_icons=true&hide_border=true&hide_title=true&bg_color=00000000&title_color=007a2f&icon_color=007a2f&text_color=0c1f14&ring_color=009739" alt="github stats" height="150" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-stats-extended.vercel.app/api/top-langs/?username=yanhenrique-dev&layout=compact&hide_border=true&hide_title=true&langs_count=8&bg_color=00000000&title_color=1fc35c&text_color=eef7ef" />
    <img src="https://github-stats-extended.vercel.app/api/top-langs/?username=yanhenrique-dev&layout=compact&hide_border=true&hide_title=true&langs_count=8&bg_color=00000000&title_color=007a2f&text_color=0c1f14" alt="top languages" height="150" />
  </picture>
</p>

<p align="center"><sub>building things in Brazil — @yanhenrique-dev</sub></p>
