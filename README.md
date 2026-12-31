<div align="center">

<img src="assets/irahax-banner-1280x720.jpg" width="100%" alt="IrahaX — personal banner" />

<br/>

<sub>INDEPENDENT SYSTEMS · LINUX · SOFTWARE</sub>

<h1>IrahaX</h1>

<p><strong>Building systems. Understanding what runs beneath them.</strong><br/>
<sub>Patience is a virtue.</sub></p>

<p>
  <a href="https://github.com/irahax"><img src="https://img.shields.io/badge/GITHUB-000000?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" /></a>
  <a href="https://irahax.github.io"><img src="https://img.shields.io/badge/PORTFOLIO-000000?style=for-the-badge&logo=firefoxbrowser&logoColor=white" alt="Portfolio" /></a>
  <a href="https://github.com/irahax/percent-linux"><img src="https://img.shields.io/badge/PERCENT_LINUX-000000?style=for-the-badge&logo=linux&logoColor=white" alt="Percent Linux" /></a>
</p>

<p>
  <a href="#about">About</a> ·
  <a href="#selected-work">Selected work</a> ·
  <a href="#more-projects">More projects</a> ·
  <a href="#technology">Technology</a> ·
  <a href="#open-source">Open source</a> ·
  <a href="#activity">Activity</a>
</p>

</div>

---

<div align="center">

## <img src="https://api.iconify.design/lucide/user-round.svg?color=%23A51D32" width="19" align="absmiddle" alt="" /> About

</div>

<table>
<tr>
<td width="68%" valign="top">

I'm **IrahaX**, a student focused on systems engineering, Linux, and software development.

I like understanding how things work beneath the interface: how a machine boots, how an operating system is assembled, how packages are installed, and how software components fit together.

Most of my work revolves around turning those questions into practical projects. I build small tools, explore system architecture, and develop the pieces of a Linux ecosystem under the **Percent** name.

<br/>

**Current areas of focus**

Operating systems · Linux internals · Systems programming · Package management · Desktop environments · Developer tools

</td>
<td width="32%" align="center" valign="middle">

<img src="assets/astronaut.jpg" width="100%" alt="Astronaut floating in space" />

</td>
</tr>
</table>

---

<div align="center">

## <img src="https://api.iconify.design/lucide/focus.svg?color=%23A51D32" width="19" align="absmiddle" alt="" /> Current direction

</div>

| Area | What I'm exploring |
|:--|:--|
| **Systems** | Boot process, operating-system structure, init systems, and Linux internals |
| **Distribution engineering** | Debian-based system assembly, reproducible root filesystems, and release design |
| **Package management** | Version selection, APT integration, package metadata, and repository boundaries |
| **Desktop Linux** | Wayland, Hyprland, Quickshell, and cohesive desktop experiences |
| **Developer tools** | Terminal applications, automation, release monitoring, and project infrastructure |

---

<div align="center">

## <img src="https://api.iconify.design/lucide/layers-3.svg?color=%23A51D32" width="19" align="absmiddle" alt="" /> Selected work

<sub>A closer look at the projects receiving most of my attention.</sub>

</div>

<table>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/irahax/percent-linux">Percent Linux</a></h3>
<sub>OPERATING SYSTEM · DEBIAN 13</sub>

A Debian-based Linux distribution project, built around a distinct system identity and a modular package ecosystem.

**Current milestone:** Astraea 0.1 — a reproducible Debian root-filesystem bootstrap with Percent identity and build tooling.

<img src="https://img.shields.io/badge/STATUS-BOOTSTRAP%20DEVELOPMENT-A51D32?style=flat-square" alt="Bootstrap development" />

<sub><a href="https://github.com/irahax/percent-linux/tree/main/docs">Documentation</a> · <a href="https://github.com/irahax/percent-linux">Repository</a></sub>

</td>
<td width="50%" valign="top">

<h3><a href="https://github.com/irahax/Aqua">Aqua</a></h3>
<sub>PACKAGE MANAGEMENT · RUST</sub>

A version-aware package-management frontend for Percent Linux and Debian-based systems.

Aqua adds deliberate package-version and release-channel selection while leaving dependency resolution and package transactions to APT and dpkg.

<img src="https://img.shields.io/badge/STATUS-ACTIVE%20DEVELOPMENT-A51D32?style=flat-square" alt="Active development" />

<sub><a href="https://github.com/irahax/Aqua/tree/main/docs">Design notes</a> · <a href="https://github.com/irahax/Aqua">Repository</a></sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/irahax/percent-shell">Percent Shell</a></h3>
<sub>LINUX DESKTOP · QUICKSHELL</sub>

A Quickshell-based desktop layer for Percent Linux. Its direction includes a responsive bar, an expandable island, desktop widgets, panels, and a shared visual system.

<img src="https://img.shields.io/badge/STATUS-IN%20DEVELOPMENT-A51D32?style=flat-square" alt="In development" />

<sub><a href="https://github.com/irahax/percent-shell">Repository</a></sub>

</td>
<td width="50%" valign="top">

<h3><a href="https://github.com/irahax/INTIUM">INTIUM</a></h3>
<sub>SYSTEM SOFTWARE · RUST</sub>

An experimental initialization and runtime-management foundation for Linux.

The current work focuses on unit parsing, validation, dependency planning, state transitions, event handling, and deterministic simulation.

<img src="https://img.shields.io/badge/STATUS-EXPERIMENTAL-A51D32?style=flat-square" alt="Experimental" />

<sub><a href="https://github.com/irahax/INTIUM/blob/main/ARCHITECTURE.md">Architecture</a> · <a href="https://github.com/irahax/INTIUM">Repository</a></sub>

</td>
</tr>
</table>

<sub>Project scope is described by each repository's current implementation. Percent Linux is not yet a bootable ISO, and INTIUM is not a production init system or a PID 1 replacement.</sub>

---

<div align="center">

## <img src="https://api.iconify.design/lucide/workflow.svg?color=%23A51D32" width="19" align="absmiddle" alt="" /> The Percent ecosystem

<sub>Separate tools, designed to work toward one coherent Linux environment.</sub>

</div>

```text
                         PERCENT LINUX
                    Debian-based system layer
                              |
          +-------------------+-------------------+
          |                   |                   |
        AQUA             PERCENT SHELL            PUR
   Package workflows     Desktop layer      Community recipes
          |                   |                   |
          +-------------------+-------------------+
                              |
                             PRW
                      Release monitoring
```

**The idea:** keep the system foundation, desktop experience, package workflows, and community recipes distinct. Each component has its own scope and implementation status.

---

<div align="center">

## <img src="https://api.iconify.design/lucide/folder-kanban.svg?color=%23A51D32" width="19" align="absmiddle" alt="" /> More projects

<sub>Tools, experiments, and product concepts from my workspace.</sub>

</div>

<table>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/irahax/Percent-User-Repo">Percent User Repository (PUR)</a></h3>
<sub>PACKAGE ECOSYSTEM · PYTHON · JSON</sub>

A community recipe repository for Percent Linux. It currently includes recipe metadata, a JSON schema, a local validator, and CI validation. Package recipes and a production build pipeline are not published yet.

</td>
<td width="50%" valign="top">

<h3><a href="https://github.com/irahax/PRW">PRW — Percent Release Watcher</a></h3>
<sub>DEVELOPER TOOL · GO · BUBBLE TEA</sub>

A terminal-first release monitor for checking the latest stable GitHub releases across configured repositories. Supports an interactive interface and plain-text or JSON output.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/irahax/Prism">Perism Browser</a></h3>
<sub>BROWSER ENGINEERING · CHROMIUM · CEF</sub>

A browser project in early architecture and prototype planning, focused on a customizable interface, practical privacy controls, and a Linux-first development path.

</td>
<td width="50%" valign="top">

<h3><a href="https://irahax.github.io">IrahaX Portfolio</a></h3>
<sub>WEB · HTML · CSS · JAVASCRIPT</sub>

A self-contained editorial portfolio. Its visual language uses black and off-white, ordered dithering, poster-like typography, and a contour-tracking accent.

</td>
</tr>
</table>

---

<div align="center">

## <img src="https://api.iconify.design/lucide/code-2.svg?color=%23A51D32" width="19" align="absmiddle" alt="" /> Technology

</div>

<table>
<tr>
<td width="50%" valign="top">

**Languages & scripting**

<p>
  <img src="https://img.shields.io/badge/RUST-000000?style=for-the-badge&logo=rust&logoColor=white" alt="Rust" />
  <img src="https://img.shields.io/badge/GO-000000?style=for-the-badge&logo=go&logoColor=white" alt="Go" />
  <img src="https://img.shields.io/badge/PYTHON-000000?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/SHELL-000000?style=for-the-badge&logo=gnubash&logoColor=white" alt="Shell" />
  <img src="https://img.shields.io/badge/QML-000000?style=for-the-badge&logo=qt&logoColor=white" alt="QML" />
</p>

</td>
<td width="50%" valign="top">

**Systems & platforms**

<p>
  <img src="https://img.shields.io/badge/LINUX-000000?style=for-the-badge&logo=linux&logoColor=white" alt="Linux" />
  <img src="https://img.shields.io/badge/DEBIAN-000000?style=for-the-badge&logo=debian&logoColor=white" alt="Debian" />
  <img src="https://img.shields.io/badge/WAYLAND-000000?style=for-the-badge&logo=wayland&logoColor=white" alt="Wayland" />
  <img src="https://img.shields.io/badge/HYPRLAND-000000?style=for-the-badge&logo=hyprland&logoColor=white" alt="Hyprland" />
  <img src="https://img.shields.io/badge/QUICKSHELL-000000?style=for-the-badge&logo=qt&logoColor=white" alt="Quickshell" />
</p>

</td>
</tr>
<tr>
<td width="50%" valign="top">

**Developer tooling**

<p>
  <img src="https://img.shields.io/badge/GIT-000000?style=for-the-badge&logo=git&logoColor=white" alt="Git" />
  <img src="https://img.shields.io/badge/GITHUB-000000?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
  <img src="https://img.shields.io/badge/GITHUB_ACTIONS-000000?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions" />
  <img src="https://img.shields.io/badge/CARGO-000000?style=for-the-badge&logo=rust&logoColor=white" alt="Cargo" />
</p>

</td>
<td width="50%" valign="top">

**Frameworks & interfaces**

<p>
  <img src="https://img.shields.io/badge/BUBBLE_TEA-000000?style=for-the-badge" alt="Bubble Tea" />
  <img src="https://img.shields.io/badge/LIP_GLOSS-000000?style=for-the-badge" alt="Lip Gloss" />
  <img src="https://img.shields.io/badge/APT_/_DPKG-000000?style=for-the-badge&logo=debian&logoColor=white" alt="APT and dpkg" />
</p>

</td>
</tr>
</table>

---

<div align="center">

## <img src="https://api.iconify.design/lucide/git-pull-request.svg?color=%23A51D32" width="19" align="absmiddle" alt="" /> Open source

</div>

I also contribute outside my own repositories.

**GitHub Advisory Database** — [PR #13346](https://github.com/github/advisory-database/pull/13346)

A contribution clarifying the affected Go HTML package in a security advisory, correcting its description, and adding an upstream vulnerability reference. The pull request is currently open and under review; it has not been merged.

---

<div align="center">

## <img src="https://api.iconify.design/lucide/chart-no-axes-combined.svg?color=%23A51D32" width="19" align="absmiddle" alt="" /> Activity

<sub>A snapshot of my public GitHub activity.</sub>

</div>

<div align="center">

<table>
<tr>
<td width="50%">
<img src="https://github-readme-stats.vercel.app/api?username=irahax&show_icons=true&hide_border=false&bg_color=000000&title_color=FFFFFF&icon_color=A51D32&text_color=FFFFFF&border_color=30363d" height="180" alt="IrahaX GitHub statistics" />
</td>
<td width="50%">
<img src="https://streak-stats.demolab.com?user=irahax&hide_border=false&background=000000&ring=A51D32&fire=A51D32&currStreakLabel=FFFFFF&sideLabels=AAAAAA&currStreakNum=FFFFFF&sideNums=FFFFFF&dates=777777&border=30363d" height="180" alt="IrahaX contribution streak" />
</td>
</tr>
<tr>
<td colspan="2">
<img src="https://github-readme-stats.vercel.app/api/top-langs/?username=irahax&layout=compact&langs_count=8&hide_border=false&bg_color=000000&title_color=FFFFFF&text_color=FFFFFF&border_color=30363d" width="55%" alt="Most used programming languages" />
</td>
</tr>
</table>

<br/>

<a href="https://github.com/irahax">
<img src="https://github.pumbas.net/api/contributions/irahax?colour=FFFFFF&bgColour=000000&dotColour=A51D32&days=90" width="100%" alt="IrahaX GitHub contribution graph" />
</a>

</div>

---

<div align="center">

## <img src="https://api.iconify.design/lucide/fingerprint.svg?color=%23A51D32" width="19" align="absmiddle" alt="" /> Elsewhere

<a href="https://github.com/irahax">GitHub</a>
&nbsp;·&nbsp;
<a href="https://irahax.github.io">Website</a>
&nbsp;·&nbsp;
<a href="https://github.com/irahax?tab=repositories">All repositories</a>

<br/><br/>

<strong>PATIENCE IS A VIRTUE.</strong>

<sub>© IrahaX · Designed around systems, built one layer at a time.</sub>

</div>
