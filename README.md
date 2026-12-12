<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img alt="Tanishk Malik — Linux systems tooling, Wayland desktop engineering, and applied ML" src="./assets/hero-light.svg" width="100%" />
</picture>

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/workstation-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/workstation-light.svg" />
  <img alt="Workstation stack: CachyOS, Hyprland, Quickshell, BlueZ 5, PipeWire, XGBoost, SHAP, Rust, Matugen" src="./assets/workstation-light.svg" width="100%" />
</picture>

</div>

<br/>

<table width="100%">
<tr>
<td width="56%" valign="top">

### Focus

- **Hardware & Audio Tooling** — Reverse-engineered Bluetooth Classic RFCOMM protocols, L2CAP SDP discovery, and per-app PipeWire stereo routing on Linux.
- **Desktop & Compositor Engineering** — Custom Hyprland + Quickshell (`QML`) interfaces, hybrid-GPU Wayland debugging, and full-system Matugen pipelines across `GTK`, `KDE`, `VSCodium`, `Vesktop`, and `Zen`.
- **Applied ML & Bioinformatics** — End-to-end liquid biopsy cfDNA `5hmC` classification pipelines with L1 LASSO feature selection and SHAP explainability.
- **Systems Programming** — Writing lean CLI utilities and systems software in Rust (`2024` edition).

</td>
<td width="44%" valign="top">

### Toolkit

**Languages**<br/>
![Rust](https://img.shields.io/badge/Rust-1A1714?style=flat-square&logo=rust&logoColor=E59A4C)
![Python](https://img.shields.io/badge/Python-1A1714?style=flat-square&logo=python&logoColor=E59A4C)
![JavaScript](https://img.shields.io/badge/JavaScript-1A1714?style=flat-square&logo=javascript&logoColor=E59A4C)
![Qt / QML](https://img.shields.io/badge/Qt_%2F_QML-1A1714?style=flat-square&logo=qt&logoColor=E59A4C)
![Bash](https://img.shields.io/badge/Bash-1A1714?style=flat-square&logo=gnubash&logoColor=E59A4C)

**Linux & Desktop**<br/>
![CachyOS](https://img.shields.io/badge/CachyOS-1A1714?style=flat-square&logo=archlinux&logoColor=E59A4C)
![Hyprland](https://img.shields.io/badge/Hyprland-1A1714?style=flat-square&logo=hyprland&logoColor=E59A4C)
![Linux](https://img.shields.io/badge/Linux-1A1714?style=flat-square&logo=linux&logoColor=E59A4C)
![VSCodium](https://img.shields.io/badge/VSCodium-1A1714?style=flat-square&logo=vscodium&logoColor=E59A4C)

**ML & Web**<br/>
![XGBoost](https://img.shields.io/badge/XGBoost-1A1714?style=flat-square&logo=xgboost&logoColor=E59A4C)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1A1714?style=flat-square&logo=scikitlearn&logoColor=E59A4C)
![Streamlit](https://img.shields.io/badge/Streamlit-1A1714?style=flat-square&logo=streamlit&logoColor=E59A4C)
![Three.js](https://img.shields.io/badge/Three.js-1A1714?style=flat-square&logo=threedotjs&logoColor=E59A4C)
![Django](https://img.shields.io/badge/Django-1A1714?style=flat-square&logo=django&logoColor=E59A4C)

</td>
</tr>
</table>

---

### Featured Work

<table width="100%">
<tr>
<td width="50%" valign="top">

#### `01` · [OnePlus-Buds-Linux](https://github.com/TanishkMalik01/OnePlus-Buds-Linux)
<sub><code>MIT</code> · Hardware Control Studio &amp; Audio Router</sub>

Clean-room Linux desktop utility, CLI, and 3D workspace for OPOv1 Bluetooth Classic earbuds without needing a phone.

- **Protocol:** `org.bluez` discovery, L2CAP PSM 1 SDP client, `AF_BLUETOOTH` RFCOMM sockets, and `0xAA` LEB128 codec
- **Audio:** PipeWire / `pactl` per-app **Left / Both / Right** stereo ear splitter + loopback `aiohttp` WebSocket bridge
- **UI:** PyQt6-WebEngine studio, Waybar module, and Three.js interactive 3D workspace

[![Source](https://img.shields.io/badge/Source-1A1714?style=flat-square&logo=github&logoColor=F4ECE2)](https://github.com/TanishkMalik01/OnePlus-Buds-Linux)
[![Live 3D Demo](https://img.shields.io/badge/Live_3D_Demo-E59A4C?style=flat-square&logo=threedotjs&logoColor=141210)](https://tanishkmalik01.github.io/OnePlus-Buds-Linux/)

</td>
<td width="50%" valign="top">

#### `02` · [cfdna-cancer-detection](https://github.com/TanishkMalik01/cfdna-cancer-detection)
<sub><code>MIT</code> · Clinical Bioinformatics &amp; Explainable AI</sub>

Non-invasive multi-cancer liquid biopsy screening and Tissue-of-Origin (TOO) classifier built on GEO `GSE89570` blood plasma profiles.

- **Pipeline:** `log2` CPM normalization, low-variance filtering, and L1-penalized LASSO biomarker selection
- **Models:** Stratified 5-fold CV across `XGBoost`, Random Forest, Calibrated SVM, and sparse Logistic Regression
- **Explainability:** Patient-level SHAP beeswarm &amp; waterfall attribution across *KRAS, TP53, APC, SMAD4, GPC3, TG, MUC16* in Streamlit

[![Source](https://img.shields.io/badge/Source-1A1714?style=flat-square&logo=github&logoColor=F4ECE2)](https://github.com/TanishkMalik01/cfdna-cancer-detection)

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### `03` · [rust-todo](https://github.com/TanishkMalik01/rust-todo) &amp; [Rustlings](https://github.com/TanishkMalik01/Rustlings-Solution)
<sub><code>Rust 2024</code> · CLI Tooling &amp; Systems Practice</sub>

Command-line task workflow and systems fundamentals written in idiomatic Rust.

- **`rust-todo`:** `add`, `list`, `done`, and `delete` commands backed by structured JSON persistence (`todos.json`) using `serde` and `clap`
- **`Rustlings-Solution`:** Completed exercises covering ownership, borrowing, traits, generics, lifetimes, smart pointers, and concurrency

[![rust-todo](https://img.shields.io/badge/rust--todo-1A1714?style=flat-square&logo=rust&logoColor=E59A4C)](https://github.com/TanishkMalik01/rust-todo)
[![Rustlings](https://img.shields.io/badge/Rustlings-1A1714?style=flat-square&logo=rust&logoColor=E59A4C)](https://github.com/TanishkMalik01/Rustlings-Solution)

</td>
<td width="50%" valign="top">

#### `04` · [ii-presets](https://github.com/TanishkMalik01/ii-presets) &amp; [ii-p3drovfx](https://github.com/TanishkMalik01/ii-p3drovfx)
<sub><code>QML</code> · <code>Hyprland</code> · Material 3 Desktop Shell</sub>

Material 3 desktop presets, full-system theming pipelines, and upstream compositor/shell fixes.

- **`ii-presets`:** Published desktop preset collection (**Olive**, **Nokia**, **Batman**) for Illogical Impulse / Quickshell
- **`ii-p3drovfx`:** Merged upstream hybrid-GPU Wayland render-loop fix ([`PR #193`](https://github.com/P3DROVFX/ii-p3drovfx/pull/193)) and unified Matugen sync (`GTK`, `KDE`, `VSCodium`, `Vesktop`, `Zen`)

[![ii-presets](https://img.shields.io/badge/ii--presets-1A1714?style=flat-square&logo=hyprland&logoColor=E59A4C)](https://github.com/TanishkMalik01/ii-presets)
[![PR #193](https://img.shields.io/badge/Merged_PR_%23193-E59A4C?style=flat-square&logo=github&logoColor=141210)](https://github.com/P3DROVFX/ii-p3drovfx/pull/193)

</td>
</tr>
</table>

---

### Desktop Showcase · `ii-presets`

<table width="100%">
<tr>
<td width="33%" align="center">
  <a href="https://github.com/TanishkMalik01/ii-presets/tree/main/presets/olive">
    <img src="https://raw.githubusercontent.com/TanishkMalik01/ii-presets/main/presets/olive/screenshots/1-00801486.png" alt="Olive preset screenshot" width="100%"/>
  </a>
  <br/><sub><b>Olive</b> · <code>v1.0.6</code></sub>
</td>
<td width="33%" align="center">
  <a href="https://github.com/TanishkMalik01/ii-presets/tree/main/presets/nokia">
    <img src="https://raw.githubusercontent.com/TanishkMalik01/ii-presets/main/presets/nokia/screenshots/1-4792da10.png" alt="Nokia preset screenshot" width="100%"/>
  </a>
  <br/><sub><b>Nokia</b> · <code>v1.0.1</code></sub>
</td>
<td width="33%" align="center">
  <a href="https://github.com/TanishkMalik01/ii-presets/tree/main/presets/batman">
    <img src="https://raw.githubusercontent.com/TanishkMalik01/ii-presets/main/presets/batman/screenshots/1-c5f76e51.png" alt="Batman preset screenshot" width="100%"/>
  </a>
  <br/><sub><b>Batman</b> · <code>v1.0.2</code></sub>
</td>
</tr>
</table>

<details>
<summary><b>More Public Repositories</b> · Web, Backend &amp; Academic Builds</summary>
<br/>

| Repository | Primary Language | Notes |
| --- | --- | --- |
| [`django-blog-project`](https://github.com/TanishkMalik01/django-blog-project) | `Python` / `CSS` | Full-stack Django blog application |
| [`resume-builder`](https://github.com/TanishkMalik01/resume-builder) | `JavaScript` | Browser-based interactive resume generator |
| [`ExamHub`](https://github.com/TanishkMalik01/ExamHub) | `HTML` | Web study and exam portal |
| [`Book-Store`](https://github.com/TanishkMalik01/Book-Store) | `HTML` | Static storefront layout |

</details>

<br/>

<div align="center">
  <sub>
    <a href="https://github.com/TanishkMalik01?tab=repositories">All Repositories</a> &nbsp;·&nbsp;
    <a href="https://tanishkmalik01.github.io/OnePlus-Buds-Linux/">OnePlus Buds 3D Demo</a> &nbsp;·&nbsp;
    <a href="https://github.com/TanishkMalik01/ii-presets">Hyprland Presets</a>
  </sub>
</div>
