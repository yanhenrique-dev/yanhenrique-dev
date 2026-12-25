<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg" />
    <img src="assets/header-light.svg" alt="Yan Henridev, a young person who loves building things" width="900" />
  </picture>
</p>

<p align="center">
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

- Developer from Brazil, building my stuff under **Ycorp**
- Mostly Rust and TypeScript these days. I pick C++ / Qt when a desktop app needs to feel native, and I still write HTML, CSS and the occasional bit of Luau
- Things that take most of my time: **OpenScrcpy** (Android on the desktop), **WhatsPlus** (a native WhatsApp client), **KernelCode** (an OpenCode GUI for Linux) and **RepoDeck** (a local GitHub repo updater in Rust + GPUI Kit)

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

Android on your desktop. Mirror the screen, use the phone as a webcam, open a virtual display, or send its microphone to your PC. It's built on scrcpy and adb in Rust with GPUI, so there's no webview, Node.js or TypeScript inside. It works on Linux x86_64, macOS 11+ (universal) and Windows 10/11 x64.

Before you connect, it checks the phone's Android version, encoders and cameras, so modes the device can't do are disabled with a reason instead of breaking halfway through. Wireless pairing keeps a history, keyboard and mouse can go over HID/OTG (including a control-only Pure HID mode), and on Linux the phone's mic can show up as a virtual input for OBS or Discord, with optional RNNoise filtering. There's also audio routing for the mirrored session, drag and drop for APKs and files, a tray icon, notifications, one-click adb/scrcpy setup with checksum checks, and signed AppImage updates. The interface is translated into eight languages.

**2.6.2** is the current release. Linux gets the most attention (tray, virtual microphone, signed in-app updates). macOS and Windows have the full capture and control UI, and the update dialog links straight to the right package. MITNC-1.0.

<sub>[releases](https://github.com/yanhenrique-dev/OpenScrcpy/releases/latest) · [source](https://github.com/yanhenrique-dev/OpenScrcpy) · [donate](https://pt.liberapay.com/mryofc/)</sub>

<br/>

<a href="https://github.com/yanhenrique-dev/whatsplus-releases">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/whatsplus-dark.svg" />
    <img src="assets/whatsplus-light.svg" alt="WhatsPlus: a native WhatsApp client for Linux, macOS and Windows" width="860" />
  </picture>
</a>

#### [WhatsPlus](https://github.com/yanhenrique-dev/whatsplus-releases)

A native WhatsApp client for Linux, macOS and Windows, written in Rust with egui, fastframe and whatsapp-rust. It's a personal fork of ZapFast Plus, which is itself a fork of [ZapFast](https://github.com/crmne/zapfast) by Carmine Paolino. The fork adds options like ghost mode, last seen freeze, anti-delete, preserved view-once media, scheduled messages, auto-replies, a download manager and per-chat wallpapers. Chats are stored with SQLCipher and the key lives in the OS keyring.

The source stays private. Builds, checksums and update signatures are published in [whatsplus-releases](https://github.com/yanhenrique-dev/whatsplus-releases), with **0.38.0** as the current build. I'm not affiliated with WhatsApp, Meta, ZapFast or ZapFast Plus, so use it at your own risk.

<sub>[download](https://github.com/yanhenrique-dev/whatsplus-releases/releases/latest) · [release repo](https://github.com/yanhenrique-dev/whatsplus-releases) · [whatsapp-rust](https://github.com/oxidezap/whatsapp-rust)</sub>

<br/>

<a href="https://github.com/yanhenrique-dev/KernelCode">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/kernelcode-dark.svg" />
    <img src="assets/kernelcode-light.svg" alt="KernelCode: a desktop GUI for OpenCode sessions on Linux" width="860" />
  </picture>
</a>

#### [KernelCode](https://github.com/yanhenrique-dev/KernelCode)

A desktop GUI for OpenCode sessions on Linux. It runs the OpenCode CLI you already installed and logged in to, and puts sessions in tabs: you type in the composer, the transcript is the workspace, and split panes let you keep two sessions side by side.

Projects keep sessions organized, with a file browser and diff review built in. Git worktrees give parallel tasks their own checkout, and there's an editor and terminal in the same window. The footer shows your 5-hour, weekly and monthly usage with reset countdowns. Start a message with `/operator` and the agent can open sessions and manage worktrees itself. On Wayland there's optional KWin blur for a glassy window. The interface ships in English and Brazilian Portuguese, following the system language. It's built with Tauri 2, Rust and React and packaged as `.deb`, `.rpm` and AppImage.

**0.21.1** is out. It's still early: Monos and remote sessions are experimental. You need OpenCode v2 (2.4.2 is the tested release) and Wayland. MITNC-1.0.

<sub>[download](https://github.com/yanhenrique-dev/KernelCode/releases/latest) · [source](https://github.com/yanhenrique-dev/KernelCode) · [appearance docs](https://github.com/yanhenrique-dev/KernelCode/blob/main/docs/appearance.md)</sub>

<br/>

<a href="https://github.com/yanhenrique-dev/RepoDeck">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/repodeck-dark.svg" />
    <img src="assets/repodeck-light.svg" alt="RepoDeck: local GitHub repo updater for ZIP copies with backup and rollback" width="860" />
  </picture>
</a>

#### [RepoDeck](https://github.com/yanhenrique-dev/RepoDeck)

A local updater for GitHub repositories downloaded as ZIP. It scans a folder, detects each repo's owner from naming conventions or metadata, checks the mapped branch against GitHub, downloads the archive pinned to the verified commit and swaps it in with a backup and one-click rollback. There's also an optional ZIP-only mode, map suggestions from the GitHub Search API and a live activity log.

Built with Rust and GPUI Kit for the native desktop app, plus an Axum server that keeps the v1 HTTP contract and shares the same `.ghreposync/` state with the legacy Python/JS version. Linux, macOS and Windows. **2.1.0** is the latest RepoDeck release. MIT.

<sub>[releases](https://github.com/yanhenrique-dev/RepoDeck/releases/latest) · [source](https://github.com/yanhenrique-dev/RepoDeck) · [migration](https://github.com/yanhenrique-dev/RepoDeck/blob/master/docs/MIGRATION-v2.md)</sub>

<br/>

<a href="https://github.com/yanhenrique-dev/kde-plasma-loading">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/kde-plasma-loading-dark.svg" />
    <img src="assets/kde-plasma-loading-light.svg" alt="Cadê Plasma Loading: an animated splash screen for KDE Plasma 6" width="860" />
  </picture>
</a>

#### [Cadê Plasma Loading](https://github.com/yanhenrique-dev/kde-plasma-loading)

A splash screen for KDE Plasma 6 made from the Cadê Plasma logo. The animation is 100 transparent PNG frames (400×400) on a loop of 2.5 s at 40 fps, played by a QML splash page over black. To install it, open System Settings → Colors & Themes → Splash Screen → Get New…, run `./install.sh`, or install the release tarball with `kpackagetool6 -t Plasma/LookAndFeel -i`.

All the frames come from the small browser renderer in `source/` (`render-loop.html` plus `render-frames.cjs`), so you can change the timing and rebuild the whole animation. Needs Plasma 6. MIT.

<sub>[release](https://github.com/yanhenrique-dev/kde-plasma-loading/releases/latest) · [source](https://github.com/yanhenrique-dev/kde-plasma-loading) · [preview](https://github.com/yanhenrique-dev/kde-plasma-loading/blob/main/screenshots/preview.webp)</sub>

<br/>

<a href="https://github.com/yanhenrique-dev/development-harness">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/development-harness-dark.svg" />
    <img src="assets/development-harness-light.svg" alt="development-harness: a plan-driven development harness plugin for OpenCode" width="860" />
  </picture>
</a>

#### [development-harness](https://github.com/yanhenrique-dev/development-harness)

My personal mirror of [andrescevp/development-harness](https://github.com/andrescevp/development-harness), an [OpenCode](https://opencode.ai) V2 plugin that ships 8 agents and 17 skills for plan-driven development. `main` follows upstream and also carries the research-agent proposal I merged from `develop` ([upstream issue #3](https://github.com/andrescevp/development-harness/issues/3), [PR #4](https://github.com/andrescevp/development-harness/pull/4)).

The loop has five steps: plan, execute in phases, review, verify and document. Plans track phases and sub-tasks with separate statuses, and the agent halts if it hits a blocker. It adds `dh_plan_*` tools for plans in `docs/plans`, DuckDB sheet tools, logged command runs, and a QA gate with Biome, Knip, jscpd, dependency-cruiser, OSV-Scanner, Semgrep, Vitest and TypeScript.

<sub>[source](https://github.com/yanhenrique-dev/development-harness) · [upstream](https://github.com/andrescevp/development-harness) · [research-agent PR](https://github.com/yanhenrique-dev/development-harness/pull/1)</sub>

<br/>

> More at **[github.com/yanhenrique-dev](https://github.com/yanhenrique-dev)**

<p align="center"><img src="assets/divider.svg" alt="" width="900" /></p>

### Elsewhere

<p>
  <a href="https://x.com/Yanhenriqueofc"><img src="https://img.shields.io/badge/X-@Yanhenriqueofc-0c1f14?style=for-the-badge&logo=x&logoColor=white" alt="X" /></a>
  <a href="mailto:yanhenriquedev@gmail.com"><img src="https://img.shields.io/badge/email-yanhenriquedev@gmail.com-007a2f?style=for-the-badge&logo=gmail&logoColor=white" alt="email" /></a>
</p>

### Downloads

<p align="center">
  <img src="assets/downloads.gif" alt="Total release asset downloads across all public repositories" />
  <br/>
  <sub>Release file downloads across all my public repos, refreshed every 6 hours</sub>
  <br/>
  <sub>Every file download counts, pre-releases included. Source ZIPs and clones don't. <a href="assets/downloads.json">Breakdown by repository</a> · artwork via <a href="https://github.com/journey-ad/Moe-Counter">Moe Counter</a></sub>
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

<p align="center"><sub>building things in Brazil · @yanhenrique-dev</sub></p>
