# RuneCast v1.0 — Development plan / Plan de développement / Geliştirme planı

<p align="center">
  <a href="#-english">🇬🇧 English</a> · <a href="#-français">🇫🇷 Français</a> · <a href="#-türkçe">🇹🇷 Türkçe</a>
</p>

---

## 🇬🇧 English

**RuneCast v1.0: technical opinion, dependencies and development plan**

> **First deliverable requested (rule no. 2): no code.**
> Written on 18 October 2026, **updated the same day with your answers** (online engines, languages, local mode, GitHub, icon, direct installation). Status: **validated ("OK plan") on 18 October 2026.**
> Project: RuneCast, created by HARPUTOGLU David, assisted by AI. GPLv3 license.

### Contents

1. Decisions at a glance
2. Reasoned opinion on the 7 points of section 13
3. Evolving architecture (phases 2, 3 and 4)
4. Full list of dependencies
5. Development plan (51 steps)
6. Questions to settle before coding
7. Sources

---

### 1. Decisions at a glance

| # | Subject | My proposal | Related question |
|---|---|---|---|
| 1 | Language | **Python 3.13** (confirmed), installed and managed by **uv** on your two PCs | — |
| 2 | Local translation | **Argos models** (run by CTranslate2, int8-quantized) by default. **NLLB-200 600M** as an option for the languages Argos does not cover | Q6 |
| 3 | Online engines | **Yandex first** (your favourite): free through the "widget" method (the one of the LocoAI WordPress plugin) if it works, or with an official key. **Free Google without an account** second. DeepL, LibreTranslate, Google Cloud and Microsoft with a key, as options | ✅ settled |
| 4 | Interface | **PySide6 (Qt 6, Qt Widgets)** | — |
| 5 | apt/dnf repository | Static repository **signed with GPG**, published automatically on **GitHub Pages** at each release | — |
| 6 | Ren'Py | **Ren'Py's official translation system** (`game/tl/<language>/`), generated if possible by the game's own engine. Systematic backup and restore. **Two ways to install, your choice**: adding a translation, or replacing the original texts (advanced mode) | Q12 |
| 7 | Turkic languages | **Turkish, Azerbaijani, Uzbek, Kazakh, Turkmen, Kyrgyz, Tatar, Uyghur** (8 languages; 15 interface languages in total) | ✅ settled |

---

### 2. Reasoned opinion on the 7 points of section 13

#### Point 1: Python or an alternative?

**Verdict: Python, confirmed.**

Why:

- **Ren'Py is written in Python.** The games' compiled scripts (`.rpyc`) are serialized Python objects ("pickles"): only Python can read them back properly. The reference tool, unrpyc, covers Ren'Py 6.18 to 8. Moreover, the Ren'Py engine shipped with each game is itself a Python program that RuneCast will be able to drive (see point 6).
- **Local translation and OCR (phase 2)**: the serious building blocks (CTranslate2, SentencePiece, OCR engines in ONNX format) have mature Python interfaces. The heavy computing is done in C++ by these libraries: Python only orchestrates, so speed is not a problem.
- **A single language** for the whole project: simpler for you to install and test, simpler for contributors to pick up.

Why not Tauri + Rust: the executables would be lighter and the interface in web technologies, but Python would have to be shipped alongside **anyway** (for Ren'Py and the models). That would mean two languages, two toolchains and twice as many sources of failure. On Linux, Tauri also depends on WebKitGTK, whose version varies between distributions.

Python's real drawbacks, and how to counter them:

| Drawback | Counter-measure |
|---|---|
| Larger application (order of magnitude 100 to 150 MB installed, to be measured) | Acceptable for desktop software. Translation models are downloaded separately |
| Slow start if everything is packed into a single .exe that unpacks itself at each launch | "Folder" distribution (see Q7 for the portable version) |
| Unsigned .exe files built by PyInstaller sometimes trigger SmartScreen or the antivirus | Free code signing through the SignPath Foundation's open-source programme (step 49) |
| The interface may freeze during heavy computing | Translations run in the background: the interface stays smooth |

Version: **Python 3.13**, installed by **uv** on both machines (uv is in the Fedora 44 repositories and installs with one command on Windows). We **do not touch** Fedora 44's system Python (3.14). The key libraries (PySide6, CTranslate2) already publish packages for 3.13 and 3.14; 3.13 is the safest choice for the whole chain, packaging included.

#### Point 2: local translation model (8 GB of RAM, no GPU)

Fact checked in the official Argos index (October 2026): Argos offers models **English ↔** French, Spanish, Portuguese (Portugal and Brazil), Italian, Arabic, Turkish, Azerbaijani, Kyrgyz, and about forty other languages. However, **no Kazakh, Uzbek or Turkmen.**

| Option | Coverage | Disk / RAM (order of magnitude, measured in step 14) | License | Proposed role |
|---|---|---|---|---|
| **Argos Translate** (CTranslate2 format, int8) | ~50 languages, going through English | ~100 MB per translation direction / a few hundred MB | Free (shown for each model) | **Default** |
| **NLLB-200 distilled 600M** (int8) | 200 languages, including Kazakh, Uzbek, Turkmen, Uyghur, Tatar, in direct translation | ~600 MB / ~1 to 1.5 GB | **CC-BY-NC 4.0**: non-commercial use; Meta presents it as a "research model" | **Option**, downloaded after explicit acceptance of the license |
| OPUS-MT English → Turkic languages | 24 Turkic variants | ~300 MB | Apache 2.0 | Ruled out: very low scores in Uzbek (BLEU 3.4), Turkmen (5.9) and Kazakh (11.1) |
| Small local language model (Ollama, LM Studio) | Variable | 3 to 5 GB of RAM, slow on CPU | Variable | Later (v1.x), advanced option |

Important technical choice: **I will not use the `argostranslate` Python library itself**, only its **model files**, read directly by CTranslate2 and SentencePiece. Reason: in version 1.10 (October 2025), it still depends on Stanza, which pulls PyTorch, i.e. several hundred useless MB and a lot of RAM. Game lines are short: a simple sentence splitter is enough.

**Bundled or downloaded? Downloaded on first use**, only for the chosen languages (bundling every model would take several GB). With: progress bar, SHA-256 fingerprint check, resume after a cut, deletion. An **offline pack** can be imported (downloaded on another PC, copied by USB stick) for machines without internet. The model catalogue is versioned and hosted on a dedicated GitHub repository.

Limits to know:

- Argos goes through English for pairs without English (French → Turkish becomes French → English → Turkish), which lowers quality. Since the vast majority of Ren'Py games are in English, the common case (English → X) is direct.
- To translate a game **into** Kazakh, Uzbek or Turkmen locally, only NLLB gives a usable result (see Q6).
- Local machine translation remains clearly below a human translator: the built-in editor is there for corrections.

#### Point 3: access to Yandex and alternative engines

**Method: the official Yandex Translate v2 API**, now part of Yandex AI Studio, called by a small client written in RuneCast.

- Endpoint: `translate.api.cloud.yandex.net/translate/v2/translate`, with an API key and a folder identifier (folderId).
- Useful assets: HTML mode (helps protect tags), native glossary (up to 50 pairs per request), up to 10,000 characters per request.
- Displayed cost: about **$4.10 excl. tax per million characters**, with no free offer mentioned. A big game (about 1 million characters) would therefore cost about $4. RuneCast will show an estimate before starting the translation.

Why not the `deep-translator` library: its Yandex part targets the old v1.5 API, whose free keys Yandex stopped. For the other engines, a home-made client of a few dozen lines per engine does better (fine handling of errors, quotas and fallback).

**Three reservations I must point out to you:**

1. **Opening an account from France is uncertain.** Customers outside Russia are billed in dollars through entities in Serbia or Dubai, and Yandex's "international" page only offered a "Business (non-resident)" account type. I could not confirm that a French individual can sign up and pay.
2. **Context of European sanctions** on payments linked to Russia: to be checked on your side (I am not a lawyer).
3. **Current reliability**: according to Meduza (15 October 2026), drone strikes on three Yandex data centres (7 to 11 October) disrupted its cloud services, and Yandex's status page showed AI Studio as unavailable. I could not consult that page myself.

Consequence: Yandex remains the **default engine of online mode**, as the specification asks, and the **automatic fallback** (to the next engine, then to local) will cover not only an internet cut, but also a service outage, a block, an exceeded quota or a refused key.

Alternative engines (all through official APIs, key entered by the user):

| Engine | Access | Remark |
|---|---|---|
| DeepL | API Free (free monthly quota, account required) or Pro | Excellent quality in European languages; handles tags |
| LibreTranslate | Configurable address (personal server, or public instance with a key) | Free software; uses the same family of models as Argos |
| Google Cloud Translation | Google Cloud key (paid beyond the free quota) | Very wide coverage, Turkic languages included |
| Microsoft Translator | Azure key (free tier) | Optional |

**Your decision (18 October): all these engines, plus two free accesses without an account.**

| Default order | Engine | How | Reliability |
|---|---|---|---|
| 1 | **Yandex free** | Yandex's "page translation widget" method, the one used by the LocoAI WordPress plugin (more than 70,000 sites, updated in October 2026). Tested in step 16 | Unofficial: Yandex may change or stop it |
| 1 bis | **Yandex with an official key** | If a key is entered, it goes before the free method | Reliable (paid) |
| 2 | **Google free** | Like the Google Translate website, without an account | Unofficial: already broke once for other software, then was repaired |
| 3 | Engines with a key (DeepL, Google Cloud, Microsoft, LibreTranslate) | Key entered in Settings | Reliable |
| Last resort | **Local translation** | On the PC | Always available |

The order will be adjustable in Settings. Good to know about the free accesses:

- Yandex's website now shows a captcha ("I am not a robot") to programs: other game translation software, such as Translumo, had to give up this route. That is why I will go through the widget, which still works.
- Yandex and Google do not intend these accesses for software like RuneCast (their official APIs are made for that): they may stop or block overnight. RuneCast will say so in the warning, and the automatic fallback will take over if one of them goes down.
- If the widget can only work with a built-in browser (Qt WebEngine), it would add about 150 to 200 MB to the application and a few hundred MB of RAM during translation. I will try without it first.

Design: every engine follows the same "contract" (available languages read live from the engine, batch translation, rate limits, native glossary or not). Keys are stored in the **system's secure keyring** (Windows Credential Manager; GNOME Keyring or KWallet on Linux), except in portable mode, where they stay in the portable folder, with a warning.

#### Point 4: interface framework

**Verdict: PySide6** (Qt 6, Qt's official library for Python, LGPLv3 license compatible with GPLv3), with **Qt Widgets**.

- **Themes**: Qt style sheets (QSS, close to CSS) are generated from a JSON theme file (colours, rounded corners, fonts). The 4 built-in themes and custom themes use the same mechanism; the theme editor changes this file with a live preview.
- **Multilingual**: Qt's native translation system (`.ts` files editable with Qt Linguist, compatible with collaborative translation platforms such as Weblate). Language change without restarting.
- **Arabic (RTL)**: Qt automatically mirrors the whole layout (menus, tables, dialog boxes) and handles the joining of Arabic letters.
- **Bundled fonts**: Noto Sans (extended Latin and Cyrillic: ə, ğ, ı, ş, ң, ү, ө, қ…) and Noto Sans Arabic, under the OFL license. Same rendering on Windows and Fedora, no empty box.
- **Large volumes**: Qt tables only draw the visible rows, so the editor stays smooth even with 50,000 lines.
- **Fedora 44 runs on Wayland only by default** (X11 removed from the default installation). Qt 6 works there natively; it just needs a properly linked `.desktop` file for the icon to show in the dock (planned in step 4).
- Version consequence: PySide6 6.12 (October 2026) requires glibc 2.34 or newer on Linux. **Minimum distributions: Ubuntu 22.04, Debian 12, Linux Mint 21, Fedora 35, Mageia 9.** Debian 11 and Ubuntu 20.04 will not be supported.

Ruled out: Tkinter (very limited RTL and themes), wxPython (limited themes), Dear PyGui (no RTL nor joining of Arabic letters), Flet/Flutter (extra layer, heavier), QML/Qt Quick (more modern looking, but more complex for little gain here).

#### Point 5: GPG-signed apt/dnf repository

Principle (as for Firefox or Chrome): a "static" repository, i.e. plain files on a website, that apt and dnf consult. The metadata are **signed** with a RuneCast GPG key, which avoids any security warning.

How a release goes, fully automatic:

1. You create a version tag (for example `v1.0.0`) on GitHub.
2. GitHub Actions builds the .exe, .deb, .rpm and AppImage files.
3. They are published in GitHub Releases, with their SHA-256 fingerprints and signatures.
4. The apt and dnf repositories are regenerated, signed and published on GitHub Pages.
5. .deb/.rpm users receive the update through their usual package manager.

Details:

- A dedicated **GPG key** "RuneCast Repository", RSA 4096 bits (accepted everywhere, including by old rpm versions), valid for 3 years and renewable. You create it yourself on Fedora, I will guide you step by step, with a revocation certificate and an offline copy (USB stick). It is handed to GitHub as an encrypted "secret" to sign automatically.
- **apt** (Debian, Ubuntu, Mint): metadata generated by `apt-ftparchive`, signed `InRelease` file. On the user side, a `runecast.sources` file in the modern format with `Signed-By` (and not the obsolete `apt-key`).
- **dnf** (Fedora, Mageia): `createrepo_c` metadata, **each .rpm signed** as well as `repomd.xml`. On the user side, a `runecast.repo` file with `gpgcheck=1` and `repo_gpgcheck=1`. Fedora 44 uses dnf5, whose command to add a repository differs from dnf4: install.sh will handle both.
- **openSUSE** uses `zypper`, not dnf: same rpm repository, another command, handled by install.sh.
- **Hosting: GitHub Pages**, free. Limits: site of 1 GB at most and about 100 GB of traffic per month (soft limit). The last 3 versions are kept in the repository. If RuneCast becomes popular, we switch to a CDN (Cloudflare R2, for example) by changing only the address; a domain name of your own would make this switch easier (optional).
- Alternative studied: openSUSE Build Service (free, signs for every distribution). It requires "native" packaging per distribution, much more complex with PySide6 and CTranslate2. Ruled out for v1.

#### Point 6: Ren'Py extraction and translation module

Central idea: **use Ren'Py's official translation system.** Ren'Py can load translations stored in `game/tl/<language>/` without touching the original scripts. It is the format human translators use, and it survives game updates.

Processing chain:

1. **Game detection**: `game/` folder, Ren'Py version (6, 7 or 8; latest stable version: 8.5.3), included platforms (Windows, Linux), `.rpa` archives, presence of `.rpy` source scripts or only `.rpyc` compiled scripts, translations already present.
2. **Reading `.rpa` archives** read-only (RPA-2.0, RPA-3.0 formats and common variants), extraction into a RuneCast workspace, **never into the game**. Reader written in RuneCast, with a **safe** reading of the index: an archive's index is a Python "pickle" which, read carelessly, could run malicious code.
3. **Text extraction**, with three strategies:
   - **A (preferred)**: have **the game's own Ren'Py engine** generate the official translation template. Identifiers are then exact, including for games shipped only as `.rpyc`, and the engine's interface texts (Save, Preferences…) are included.
   - **B (fallback)**: decompile the `.rpyc` files with unrpyc and generate the translation blocks ourselves.
   - **C (special case)**: Windows game copied to Fedora, without a Linux engine in its folder. We download the official Ren'Py SDK of the same version once, or use strategy B.

   Step 20 (experiment) will validate A, B and C on your real games **before** the final module is written.
4. **Single internal model**: each text becomes a "translation unit" (identifier, file, line, character, type: dialogue, menu, interface or description, source text, translation, status). The three work modes, the cache, the glossary, and later OCR and plugins, all handle this same object.
5. **Protection of tags and variables** before sending to the engine, then restoration and check. Protected: Ren'Py tags `{b}`, `{i}`, `{u}`, `{s}`, `{color=…}`, `{size=…}`, `{font=…}`, `{a=…}`, `{w}`, `{p}`, `{nw}`, `{fast}`, `{cps=…}`, `{image=…}`, `{rb}`/`{rt}`…; interpolations `[name]`, `[name!t]`, `[object.attribute]`; escapes `{{`, `[[`, `%%`, `\n`; Python formats `%s`, `%(name)s`, `{0}`. Any line whose restoration fails is marked "to check" instead of being written.
6. **Fonts and writing direction in the game**: many games use a font without Cyrillic or Arabic, which gives empty squares. The language activation file adds a fallback font (Noto) for the target language and enables Ren'Py's right-to-left mode for Arabic (to be validated on your games).
7. **Output** (the two modes of the specification):
   - **Separate patch**: folder or zip holding `tl/<language>/`, a small language activation file and a README. Just copy it into `game/`.
   - **Direct installation, at the user's choice** (your decision of 18 October):
     - *Adding a translation* (recommended): the same files are written into the game, **after an automatic backup** of any file that would be overwritten; the original scripts are not modified. "Restore" removes what RuneCast added and puts the originals back.
     - *Replacing the original texts* (advanced mode): the texts are replaced directly in the game's scripts, after a full backup. Riskier, because a decompiled script is not always faithful: RuneCast says so clearly before starting, and "Restore" puts the game back exactly as before.
8. **Backup and restore**: before any write, the originals are copied into the RuneCast data folder with a manifest (path, size, SHA-256 fingerprint). The copy is verified, and only then is the game modified. Restoring checks the fingerprints again. Disk space is checked before the backup.
9. **Limits**: some games encrypt or modify their archives (home-made formats) or their script loader. RuneCast will detect them and say so clearly, rather than produce a broken translation.

Similar tools exist (for example RenLocalizer or renpy-translator-gui). I looked at their approaches, but RuneCast does not reuse their code.

#### Point 7: exact list of the interface's Turkic languages

| Language | Native name | Code | Proposed script | Direction | Remark |
|---|---|---|---|---|---|
| Turkish | Türkçe | tr | Latin | left → right | |
| Azerbaijani | Azərbaycan dili | az | Latin | left → right | Azerbaijani of Azerbaijan; Iranian Azerbaijani is written in the Arabic alphabet |
| Uzbek | Oʻzbekcha | uz | Latin | left → right | Official script; Cyrillic is still very widespread |
| Kazakh | Қазақша | kk | **Cyrillic** | left → right | Switch to Latin announced, still without a timetable (September 2026). Latin variant can be added later |
| Turkmen | Türkmençe | tk | Latin | left → right | |
| Kyrgyz | Кыргызча | ky | Cyrillic | left → right | |
| Tatar | Татарча | tt | Cyrillic | left → right | Added on 18 October |
| Uyghur | ئۇيغۇرچە | ug | Arabic | **right → left** | Added on 18 October; reuses Arabic's RTL support |

Interface: **15 languages** (8 Turkic, plus Arabic, French, English, Spanish, Portuguese and Italian). Two are written right to left: Arabic and Uyghur.

I can produce the translations of the interface and the legal pages in all these languages. For Turkmen, Kyrgyz, Kazakh, Uzbek, Tatar and Uyghur, a **review by a native speaker** is strongly recommended before v1.0. A platform such as Weblate (free for free-software projects) will then let the community make corrections.

---

### 3. Evolving architecture (phases 2, 3 and 4)

Code organised in layers (in `src/runecast/`):

| Layer | Content | Depends on Qt? |
|---|---|---|
| `core` | Translation units, glossaries, cache, tag protection, backups, configuration | No |
| `engines` | Translation engines (local, Yandex, DeepL…) | No |
| `formats` | Game readers and writers. **Ren'Py is the first "format"** | No |
| `platform` | System folders, updates, keyring, network detection | No |
| `ui` | Windows, themes, interface languages | Yes |

- **Phase 2 (OCR and overlay)**: adding a "text source" (screen capture + OCR) and a "display output" (overlay or floating window), which produce and consume the same translation units. Point of attention noted right now: under Wayland (Fedora 44), "always on top" windows and screen capture are deliberately restricted; the system portals will have to be used. Nothing to do in v1.
- **Phase 3 (plugins)**: a plugin is a new "format" (Unity, RPG Maker…) that follows the same contract as the Ren'Py module. The Ren'Py module is built from v1 on as if it were a plugin.
- **Phase 4 (online games)**: same logic (source = chat, display = floating window).
- **Utilities (your decision of 14 December 2026)**: RuneCast will also translate utilities, local as well as online: ordinary software (menus, buttons, messages) and tools around games (launchers, mod tools, editors). It will come in a phase after v1, whose number and content are still to be decided together; v1 stays focused on Ren'Py. On the code side, they are new "formats" (for example `.po`, `.ts`/`.qm`, `.properties`, JSON language files, or the resources of Windows `.exe` files: leads to study, nothing chosen). They will use the same contract as the Ren'Py module: v1 needs no change to welcome them.
  - Example you gave: **WPS Office on Linux**, shipped in Chinese or English, should be able to show in the chosen language. WPS Office stores its interface languages in "mui" folders (language packs already exist, for example for French on Arch Linux): RuneCast could add the wanted language there.
  - Points of attention: software installed in a system folder (`/opt`, `C:\Program Files`) needs administrator rights to write there; an update of the software may erase the added translation (it will have to be applied again); the rule of automatic backup before any change applies as for games.
- The logic (`core`, `engines`, `formats`) does not depend on the interface: it can be tested automatically and can also serve on the command line.

Data location:

| Data | Windows | Linux | Portable mode |
|---|---|---|---|
| Configuration, themes, glossaries, game profiles | `%APPDATA%\RuneCast` | `~/.config/runecast` | `RuneCast-Portable\data\` |
| Models, cache, history, game backups (large) | `%LOCALAPPDATA%\RuneCast` | `~/.local/share/runecast` | `RuneCast-Portable\data\` |

**Decision of 18 October**: separation according to the standard (Q11). The user can also choose **a folder of their own for all the data** (Help → RuneCast folders…). On a change, RuneCast copies everything, verifies the copy, then offers to delete the old location, never without their consent.

The specification mentions `~/.config`. I propose to follow the Linux standard (XDG), which stores large files (models of several hundred MB) in `~/.local/share` (Q11). Installers and updates **never** touch these folders. Each data file carries a version number so that it can be migrated without loss.

**Local mode, as you specified it**: at the first launch, RuneCast asks whether to translate with the internet or locally (changeable later in Settings). In local mode, **no sentence is sent to a translation service**: everything is translated on the PC. The internet is still used for the rest: RuneCast updates and downloading translation models. In online mode, RuneCast sends the sentences to the chosen engine (Yandex, Google…).

---

### 4. Full list of dependencies

#### 4.1 To install on your Windows 10 PC (development)

| Tool | Use | From step |
|---|---|---|
| Git for Windows | Code history, sending to GitHub | 1 |
| uv | Installs Python 3.13 and every library, without touching the system | 1 |
| Visual Studio Code (recommended) | Code editor | 1 |
| GitHub account | Code hosting | 1 |
| Inno Setup 6 | Building RuneCast-Setup.exe for your tests (the official version is built by GitHub) | 36 |

No need to install Python by hand: uv takes care of it.

#### 4.2 To install on your Fedora 44 PC (development)

| Package(s) | Use | From step |
|---|---|---|
| `git`, `uv` | As on Windows (uv is in the Fedora 44 repositories) | 1 |
| VS Code (Microsoft repository) or another editor | Code editing | 1 |
| `xcb-util-cursor` | Library required by Qt 6 in X11/XWayland mode | 4 |
| `distrobox` and/or GNOME Boxes | Testing .deb and AppImage on Ubuntu, Mint or Debian without another PC | 39 |
| `dpkg` (optional) | Inspecting .deb files from Fedora | 39 |
| `gnupg2`, `rpm-sign`, `createrepo_c` | GPG key, signing and testing the repository | 43 |

The exact commands will be given at each step.

#### 4.3 Python libraries (bundled in RuneCast: nothing to install for the user)

| Library | Role | License | Step |
|---|---|---|---|
| PySide6-Essentials | Qt 6 interface (light version, without useless modules) | LGPLv3 | 4 |
| PySide6-Addons (Qt WebEngine), **only if needed** | Built-in browser, in case the free Yandex widget required it | LGPLv3 | 16 |
| platformdirs | Right data folders for each system | MIT | 6 |
| httpx | Network exchanges (online engines, models, updates) | BSD | 13 |
| ctranslate2 | Running local models on the CPU (int8) | MIT | 13 |
| sentencepiece | Splitting text for the models | Apache 2.0 | 13 |
| psutil | Measuring RAM and CPU (model choice, number of cores) | BSD | 13 |
| keyring | Secure storage of API keys | MIT | 16 |
| unrpyc (copied into the source code, license kept) | Decompiling `.rpyc` files (strategy B) | MIT, checked again on integration | 24 |
| cryptography | Checking the signature of updates | Apache 2.0 / BSD | 46 |
| packaging | Comparing version numbers | Apache 2.0 / BSD | 46 |

Python standard library (already included): sqlite3 (cache, history), json, zipfile, zlib, hashlib, logging.

Development tools (not shipped to users): pytest and pytest-qt (automatic tests), ruff (code quality and formatting), PyInstaller (building executables), Qt translation tools lupdate and lrelease (shipped with PySide6).

All these licenses are compatible with GPLv3.

#### 4.4 Build tools (run automatically by GitHub Actions)

Inno Setup (Windows installer), PyInstaller, nfpm (.deb and .rpm), appimagetool with the new AppImage runtime, apt-ftparchive, createrepo_c, rpmsign, GnuPG. The Linux version is built in a container with glibc 2.34–2.35, to stay compatible with somewhat older distributions.

#### 4.5 What the end user must have

| Platform | Prerequisites |
|---|---|
| Windows 10 (22H2) or 11, 64-bit | Nothing |
| Fedora, Mageia (.rpm) | Standard graphics libraries (Mesa/OpenGL, fontconfig, freetype, libxkbcommon, xcb-util-cursor, D-Bus). Declared by library name ("soname") in the .rpm: dnf installs them automatically, whatever the package name in the distribution |
| openSUSE (.rpm through zypper) | As Fedora |
| Debian, Ubuntu, Mint (.deb) | `libgl1`, `libegl1`, `libfontconfig1`, `libfreetype6`, `libxkbcommon0`, `libxkbcommon-x11-0`, `libxcb-cursor0`, the `libxcb-*` libraries used by Qt, `libdbus-1-3`. Installed automatically by apt; exact list fixed in step 39 |
| AppImage (any recent x86_64 distribution) | FUSE 3, present by default almost everywhere. The new AppImage runtime no longer requires libfuse2; without FUSE, it can be started with `--appimage-extract-and-run`. install.sh checks and offers the installation |
| Source code | Git and uv (documented procedure, identical on Windows and Linux) |
| Optional on Linux | A keyring (GNOME Keyring or KWallet) for API keys; otherwise local storage with a warning |
| Hardware | 8 GB of RAM, 64-bit processor, no GPU. Disk: about 300 MB for the application, plus the chosen models |

Minimum distributions: glibc 2.34 or newer (see point 4).
The internet is only needed for online mode, model downloads and updates.

---

### 5. Development plan (51 steps)

Rules applied at **every** step:

- one step at a time;
- I provide the complete code of the files created or changed, the test commands for **Windows 10 and Fedora 44**, the list of points to check and the new dependencies with their purpose;
- you test on a **copy** of a game, never on your only copy;
- a **git commit** is created at each validated step;
- I wait for your "OK step X" before going on. *(Changed later by your decision: I chain the steps without waiting, and stop only when you are needed.)*

The last column refers to the sections of your checklist (document 2).

#### Milestone 1: start (steps 1 to 5)

| No. | Step | What you will be able to check | Checklist |
|---|---|---|---|
| 1 | Prepare both PCs (Git, uv, Python 3.13, editor) and create the public repository `davidharputoglu/RuneCast` (main folder: `C:\ai\RuneCast`) | `git --version` and `uv run python --version` (3.13) answer on both PCs; repository visible on GitHub | B |
| 2 | Project skeleton: GPLv3 LICENSE, README with the folder layout, configuration, standard GPL header, first automatic test | `uv run pytest` succeeds on both PCs; LICENSE visible on GitHub | B |
| 3 | Logo → icons: your image **untouched**, cut into a square around the hexagon then scaled down. Windows .ico (16 to 256 px), Linux PNG (16 to 512 px), favicon | Icons identical to the preview of 18 October | B |
| 4 | First window: icon, basic turquoise theme, Help → About menu (credits, e-mail, version, GPLv3) | Starts on Windows 10 and Fedora 44 (Wayland); icon in the taskbar and the dock | E |
| 5 | Automatic tests on GitHub (Windows and Linux) at every code push | Green check mark on GitHub | A |

#### Milestone 2: application base (steps 6 to 10)

| No. | Step | What you will be able to check | Checklist |
|---|---|---|---|
| 6 | Data folders, versioned configuration, portable mode, log | Files created in the right places; in portable mode, everything is written next to the executable | — |
| 7 | Interface languages: mechanism, French, English, trial Arabic (RTL), Noto fonts | FR/EN switch without restarting; Arabic is shown mirrored | E |
| 8 | The 4 built-in themes, Turquoise by default | Turquoise at the first launch; switch to Black, Dark, Light | E |
| 9 | Custom theme editor: create, save, reload, import, export | Custom theme kept after a restart | E |
| 10 | Full main window: real menus and Settings box; every visible element works | No dummy button or menu | E |

#### Milestone 3: translation (steps 11 to 19)

| No. | Step | What you will be able to check | Checklist |
|---|---|---|---|
| 11 | Protection of Ren'Py tags and variables (masking, restoration, check), with about a hundred test cases | Tests pass; command-line demonstration | D |
| 12 | Translation cache and history (SQLite) | An identical sentence is not translated again (visible in the log) | D |
| 13 | Local engine: Argos models through CTranslate2, model manager (catalogue, download, SHA-256, deletion, offline pack) | English → French translation with the Wi-Fi off | D |
| 14 | Benchmark on your two PCs: speed and RAM; default settings (cores, batch size) | Measured figures; stable RAM | D |
| 15 | *(if Q6 = yes)* NLLB-200 extended model, with license acceptance | English → Kazakh translation, locally | D |
| 16 | Online engines: Yandex free (widget) and Yandex with key, Google free, DeepL, LibreTranslate, Google Cloud, Microsoft; adjustable order; keys in the keyring; "Test" button; cost estimate for paid engines | Real test of free Yandex and Google, and of at least one key engine | D |
| 17 | Automatic fallback (next engine, then local) and local mode | Wi-Fi cut mid-translation: it goes on locally. In local mode, no connection to a translation service (only updates and models use the internet) | D |
| 18 | Per-game glossaries: editable table, CSV import/export, forced application and control report | An imposed term is identical everywhere | D |
| 19 | First-launch wizard (language, theme, online or local, model) | Appears on a blank profile; the choices stay changeable in Settings | E |

#### Milestone 4: Ren'Py core (steps 20 to 27)

| No. | Step | What you will be able to check | Checklist |
|---|---|---|---|
| 20 | Experiment on your test games, without an interface: versions, archives, games with `.rpyc` only, generation by the game's engine. Report and final choice between strategies A, B, C | Report read together | C |
| 21 | Game detection and analysis, creation of its profile | Correct information on your games, on both PCs | C |
| 22 | Backup and restore (SHA-256 manifest), before any write | Change then restore: fingerprints identical to the original | C |
| 23 | Reading `.rpa` archives (read-only) | Successful extraction of a game on Fedora and of a game on Windows | C |
| 24 | Text extraction: dialogue, menus, interface, engine texts | Consistent counts and examples; menus correctly detected | C |
| 25 | Writing `tl/<language>`, language activation, fonts and RTL; direct installation and uninstallation | The game starts translated on both PCs; restoring works | C |
| 26 | "Separate patch" export (zip + README) | Patch installed by hand on a clean copy: it works | C |
| 27 | Advanced mode: replacing the original texts in the game's scripts (after a full backup) | Game translated, then restore identical to the original | C |

#### Milestone 5: work modes (steps 28 to 32)

| No. | Step | What you will be able to check | Checklist |
|---|---|---|---|
| 28 | Game library (one profile per game) | Add, remove and reopen a game | C |
| 29 | Mode 1: built-in editor with preview, then application | A corrected line shows corrected in the game | C |
| 30 | Mode 2: fully automatic translation (progress, pause, resume, cancel, remaining time) | Full game translated; interface never frozen; stable RAM | C, D |
| 31 | Mode 3: editing existing translations afterwards (including ones made by other tools) | Reopen, change, apply again | C |
| 32 | Export and import of configurations, glossaries and profiles | Export on Windows, then import on Fedora | H |

#### Milestone 6: languages and legal pages (steps 33 and 34)

| No. | Step | What you will be able to check | Checklist |
|---|---|---|---|
| 33 | Full translation of the interface into the 15 languages | Every language switches; in Arabic, no truncated or reversed text | E |
| 34 | Disclaimer, About, License, Credits pages in every language. For the License: translated summary + official English text of the GPLv3 (the only legally valid version) | Pages present in each language; credits and e-mail visible | E |

#### Milestone 7: Windows packages (steps 35 to 37)

> **Brought forward on 16 December 2026 (your request):** a test build ("dev") already exists since version 0.1.18: Windows installer (step 36, basic), `.deb` and `.rpm` (steps 38 and 39, basic), built, installed and tested by GitHub, published in Releases on every push (part of step 42). Steps 35 to 42 stay in the plan to finish it: portable version, AppImage, ARM, signatures, update repositories, built-in update.

| No. | Step | What you will be able to check | Checklist |
|---|---|---|---|
| 35 | Windows executable (PyInstaller, folder format) | Starts on a Windows 10 without Python (virtual machine or Windows Sandbox) | F |
| 36 | RuneCast-Setup.exe (Inno Setup): per-user installation without administrator rights, shortcuts, uninstallation that keeps your data | Install, start, uninstall: the data stay intact | F |
| 37 | RuneCast-Portable.exe | Works from a USB stick, without installation, data next to it | F |

#### Milestone 8: Linux packages (steps 38 to 41)

| No. | Step | What you will be able to check | Checklist |
|---|---|---|---|
| 38 | Linux executable and .rpm package | Installing the file with dnf on Fedora 44; menu entry and icon | F |
| 39 | .deb package | Installation with apt on Mint or Ubuntu (virtual machine or distrobox) | F |
| 40 | AppImage | Starts on Fedora 44 and on at least one other distribution | F |
| 41 | *(if Q8 = yes)* ARM64 packages | Built by GitHub (cannot be tested on your PCs) | F |

#### Milestone 9: publication and updates (steps 42 to 48)

| No. | Step | What you will be able to check | Checklist |
|---|---|---|---|
| 42 | Automatic publication: a version tag produces every file, fingerprint and signature in GitHub Releases | Test version published with all its files | G |
| 43 | GPG key (you create it, I guide you) and apt and dnf repositories on GitHub Pages | After adding the repository on Fedora, `dnf install runecast` without a warning; same with apt on Mint (virtual machine) | G |
| 44 | System updates: publishing a fake version 1.0.1 | `dnf upgrade` and `apt upgrade` pick it up | G |
| 45 | install.sh: detection of the distribution, the architecture and missing dependencies; choice of format; adding the repository | Cases tested: Fedora, Mint, unknown distribution, ARM | F |
| 46 | Built-in Windows update (Setup and portable): background download, signature check, silent installation | Going from 1.0 to a test 1.1 without intervention (or a simple confirmation if administrator rights are needed) | G |
| 47 | Built-in AppImage update | Same test | G |
| 48 | Keeping the data after an update (migrations) | Themes, glossaries and profiles intact | G |

#### Milestone 10: finalisation (steps 49 to 51)

| No. | Step | What you will be able to check | Checklist |
|---|---|---|---|
| 49 | *(optional, in parallel)* SignPath application to sign the Windows executable | No more "unknown publisher" SmartScreen alert | H |
| 50 | Documentation: full README, user guide (EN/FR/TR), contribution guide, installation from source | "From source" procedure tested on both PCs | H |
| 51 | Final v1.0 acceptance: end-to-end test, RAM, clean console, GPL headers checked automatically, restore; publication of v1.0.0 | Every box of section H ticked | H |

---

### 6. Questions

#### Settled on 18 October

| Q | Subject | Your answer |
|---|---|---|
| Q1 | Online engines | All of them: Yandex free (trial through the widget) and Yandex with key, Google free, and the key engines. Yandex first |
| Q2 | Direct installation into the game | Both ways, at the user's choice; replacing the original texts is marked "advanced" |
| Q3 | Turkic languages | All 8: Turkish, Azerbaijani, Uzbek, Kazakh, Turkmen, Kyrgyz, Tatar, Uyghur |
| Q5 | Local mode | Local = no translation over the internet; updates and models may use the internet |
| Q9 | GitHub | Public repository `davidharputoglu/RuneCast`, main folder `C:\ai\RuneCast` |
| Q10 | Icon | Your image untouched: square cut around the hexagon, then scaled down to the standard sizes |
| Q11 | Data folders | Separation according to each system's standard, plus the possibility for the user to choose a single folder (verified copy, old one deleted only with consent) |

**Adjustment of your checklist (section D)** following your answer to Q5: the box "In local mode: no outgoing network connection" becomes "In local mode: no sentence sent to a translation service".

#### To ask later, one at a time, when we reach the step

| Q | Question (in plain words) | My proposal | Step |
|---|---|---|---|
| Q6 | Offer the NLLB-200 model (non-commercial license) as an optional download, for Kazakh, Uzbek and Turkmen locally? | Yes, with an acceptance screen | 15 |
| Q12 | Which Ren'Py games to use for the tests? | 2 or 3 games: an old one, a recent one (Doki Doki Literature Club is free on Steam) | 20 |
| Q4 | Portuguese of Portugal or Brazil? Spanish of Spain or Latin America? | Brazil; Spain | 33 |
| Q7 | Windows portable version: unpacks once into a folder (fast) or at each launch (slow)? | Only once | 37 |
| Q8 | Linux on ARM processors: dedicated packages, or installation from source? | From source in v1 | 41 |

**Your answers (end of October 2026):** Q6 yes, with license acceptance; Q4 Portuguese of Portugal and Spanish of Spain; Q7 and Q8 as proposed (unpacks only once; ARM from source in v1). Q12 still open: the test games are expected in `C:\ai\RuneCast\jeux-test\` for step 20.

---

### 7. Sources (consulted on 18 October 2026)

The list of sources (links) is common to the three languages: see the end of this document.

---

## 🇫🇷 Français

**RuneCast v1.0 : avis technique, dépendances et plan de développement**

> **Premier livrable demandé (règle n° 2) : aucun code.**
> Rédigé le 18 octobre 2026, **mis à jour le même jour avec tes réponses** (moteurs en ligne, langues, mode local, GitHub, icône, installation directe). Statut : **validé (« OK plan ») le 18 octobre 2026.**
> Projet : RuneCast, créé par HARPUTOGLU David, aidé par l'IA. Licence GPLv3.

### Sommaire

1. Décisions en un coup d'œil
2. Avis argumenté sur les 7 points de la section 13
3. Architecture évolutive (phases 2, 3 et 4)
4. Liste complète des dépendances
5. Plan de développement (51 étapes)
6. Questions à trancher avant de coder
7. Sources

---

### 1. Décisions en un coup d'œil

| # | Sujet | Ma proposition | Question liée |
|---|---|---|---|
| 1 | Langage | **Python 3.13** (confirmé), installé et géré par **uv** sur tes deux PC | — |
| 2 | Traduction locale | **Modèles Argos** (exécutés par CTranslate2, quantifiés int8) par défaut. **NLLB-200 600M** en option pour les langues qu'Argos ne couvre pas | Q6 |
| 3 | Moteurs en ligne | **Yandex en premier** (ton préféré) : gratuit par la méthode du « widget » (celle de l'extension WordPress LocoAI) si elle fonctionne, ou par clé officielle. **Google gratuit sans compte** en second. DeepL, LibreTranslate, Google Cloud et Microsoft avec clé, en option | ✅ tranché |
| 4 | Interface | **PySide6 (Qt 6, Qt Widgets)** | — |
| 5 | Dépôt apt/dnf | Dépôt statique **signé GPG**, publié automatiquement sur **GitHub Pages** à chaque version | — |
| 6 | Ren'Py | **Système de traduction officiel de Ren'Py** (`game/tl/<langue>/`), généré si possible par le moteur du jeu lui-même. Sauvegarde et restauration systématiques. **Deux façons d'installer, au choix** : ajout d'une traduction, ou remplacement des textes d'origine (mode avancé) | Q12 |
| 7 | Langues turciques | **Turc, azéri, ouzbek, kazakh, turkmène, kirghiz, tatar, ouïghour** (8 langues ; 15 langues d'interface au total) | ✅ tranché |

---

### 2. Avis argumenté sur les 7 points de la section 13

#### Point 1 : Python ou une alternative ?

**Verdict : Python, confirmé.**

Pourquoi :

- **Ren'Py est écrit en Python.** Les scripts compilés des jeux (`.rpyc`) sont des objets Python sérialisés (« pickles ») : seul Python sait les relire proprement. L'outil de référence, unrpyc, couvre Ren'Py 6.18 à 8. De plus, le moteur Ren'Py livré avec chaque jeu est lui-même un programme Python que RuneCast pourra piloter (voir point 6).
- **Traduction locale et OCR (phase 2)** : les briques sérieuses (CTranslate2, SentencePiece, moteurs OCR au format ONNX) ont des interfaces Python matures. Le calcul lourd est fait en C++ par ces bibliothèques : Python ne fait qu'orchestrer, donc la vitesse n'est pas un problème.
- **Un seul langage** pour tout le projet : plus simple à installer et à tester pour toi, plus simple à reprendre pour des contributeurs.

Pourquoi pas Tauri + Rust : les exécutables seraient plus légers et l'interface en technologies web, mais il faudrait **de toute façon** embarquer Python à côté (pour Ren'Py et les modèles). On aurait deux langages, deux chaînes d'outils et deux fois plus de sources de panne. Sous Linux, Tauri dépend en plus de WebKitGTK, dont la version varie selon les distributions.

Les vrais inconvénients de Python, et leurs parades :

| Inconvénient | Parade |
|---|---|
| Application plus volumineuse (ordre de grandeur 100 à 150 Mo installée, à mesurer) | Acceptable pour un logiciel de bureau. Les modèles de traduction sont téléchargés à part |
| Démarrage lent si tout est empaqueté dans un seul .exe qui se décompresse à chaque lancement | Distribution « en dossier » (voir Q7 pour la version portable) |
| Les .exe fabriqués par PyInstaller et non signés déclenchent parfois SmartScreen ou l'antivirus | Signature de code gratuite via le programme open source de la SignPath Foundation (étape 49) |
| L'interface peut se figer pendant les gros calculs | Traductions exécutées en arrière-plan : l'interface reste fluide |

Version : **Python 3.13**, installée par **uv** sur les deux machines (uv est dans les dépôts de Fedora 44 et s'installe en une commande sous Windows). On **ne touche pas** au Python du système Fedora 44 (3.14). Les bibliothèques clés (PySide6, CTranslate2) publient déjà des paquets pour 3.13 et 3.14 ; 3.13 est le choix le plus sûr pour l'ensemble de la chaîne, empaquetage compris.

#### Point 2 : modèle de traduction local (8 Go de RAM, sans GPU)

Constat vérifié dans l'index officiel Argos (octobre 2026) : Argos propose des modèles **anglais ↔** français, espagnol, portugais (Portugal et Brésil), italien, arabe, turc, azéri, kirghiz, et une quarantaine d'autres langues. En revanche, **pas de kazakh, ni d'ouzbek, ni de turkmène.**

| Option | Couverture | Disque / RAM (ordre de grandeur, mesuré à l'étape 14) | Licence | Rôle proposé |
|---|---|---|---|---|
| **Argos Translate** (format CTranslate2, int8) | ~50 langues, en passant par l'anglais | ~100 Mo par sens de traduction / quelques centaines de Mo | Libres (affichées pour chaque modèle) | **Par défaut** |
| **NLLB-200 distillé 600M** (int8) | 200 langues, dont kazakh, ouzbek, turkmène, ouïghour, tatar, en traduction directe | ~600 Mo / ~1 à 1,5 Go | **CC-BY-NC 4.0** : usage non commercial ; Meta le présente comme un « modèle de recherche » | **Option**, téléchargée après acceptation explicite de la licence |
| OPUS-MT anglais → langues turciques | 24 variantes turciques | ~300 Mo | Apache 2.0 | Écarté : scores très faibles en ouzbek (BLEU 3,4), turkmène (5,9) et kazakh (11,1) |
| Petit modèle de langage local (Ollama, LM Studio) | Variable | 3 à 5 Go de RAM, lent sur CPU | Variable | Plus tard (v1.x), option avancée |

Choix technique important : **je n'utiliserai pas la bibliothèque Python `argostranslate` elle-même**, seulement ses **fichiers de modèles**, lus directement par CTranslate2 et SentencePiece. Raison : en version 1.10 (octobre 2025), elle dépend encore de Stanza, qui entraîne PyTorch, soit plusieurs centaines de Mo inutiles et beaucoup de RAM. Les répliques de jeux sont courtes : un découpage en phrases simple suffit.

**Embarqués ou téléchargés ? Téléchargés au premier usage**, uniquement pour les langues choisies (embarquer tous les modèles représenterait plusieurs Go). Avec : barre de progression, vérification d'empreinte SHA-256, reprise après coupure, suppression. Un **pack hors-ligne** pourra être importé (téléchargé sur un autre PC, copié par clé USB) pour les machines sans internet. Le catalogue des modèles est versionné et hébergé sur un dépôt GitHub dédié.

Limites à connaître :

- Argos passe par l'anglais pour les paires sans anglais (français → turc devient français → anglais → turc), ce qui baisse la qualité. Comme la grande majorité des jeux Ren'Py sont en anglais, le cas courant (anglais → X) est direct.
- Pour traduire un jeu **vers** le kazakh, l'ouzbek ou le turkmène en local, seul NLLB donne un résultat utilisable (voir Q6).
- La traduction automatique locale reste nettement en dessous d'un traducteur humain : l'éditeur intégré sert à corriger.

#### Point 3 : accès à Yandex et moteurs alternatifs

**Méthode : l'API officielle Yandex Translate v2**, aujourd'hui rattachée à Yandex AI Studio, appelée par un petit client écrit dans RuneCast.

- Point d'accès : `translate.api.cloud.yandex.net/translate/v2/translate`, avec une clé API et un identifiant de dossier (folderId).
- Atouts utiles : mode HTML (aide à protéger les balises), glossaire natif (jusqu'à 50 paires par requête), jusqu'à 10 000 caractères par requête.
- Coût affiché : environ **4,10 $ HT par million de caractères**, sans offre gratuite mentionnée. Un gros jeu (environ 1 million de caractères) coûterait donc environ 4 $. RuneCast affichera une estimation avant de lancer la traduction.

Pourquoi pas la bibliothèque `deep-translator` : sa partie Yandex vise l'ancienne API v1.5, dont Yandex a arrêté les clés gratuites. Pour les autres moteurs, un client maison de quelques dizaines de lignes par moteur fait mieux (gestion fine des erreurs, des quotas et du repli).

**Trois réserves que je dois te signaler :**

1. **Ouverture d'un compte depuis la France incertaine.** Les clients hors de Russie sont facturés en dollars via des entités en Serbie ou à Dubaï, et la page « international » de Yandex ne proposait qu'un type de compte « Entreprise (non-résident) ». Je n'ai pas pu confirmer qu'un particulier français peut s'inscrire et payer.
2. **Contexte des sanctions européennes** sur les paiements liés à la Russie : à vérifier de ton côté (je ne suis pas juriste).
3. **Fiabilité actuelle** : selon Meduza (15 octobre 2026), des frappes de drones sur trois centres de données de Yandex (7 au 11 octobre) ont perturbé ses services cloud, et la page d'état de Yandex indiquait AI Studio indisponible. Je n'ai pas pu consulter cette page moi-même.

Conséquence : Yandex reste le **moteur par défaut du mode en ligne**, comme le demande le cahier des charges, et le **repli automatique** (vers le moteur suivant, puis vers le local) couvrira non seulement la coupure d'internet, mais aussi un service en panne, un blocage, un quota dépassé ou une clé refusée.

Moteurs alternatifs (tous par API officielle, clé saisie par l'utilisateur) :

| Moteur | Accès | Remarque |
|---|---|---|
| DeepL | API Free (quota mensuel gratuit, compte requis) ou Pro | Excellente qualité en langues européennes ; gère les balises |
| LibreTranslate | Adresse configurable (serveur personnel, ou instance publique avec clé) | Libre ; utilise la même famille de modèles qu'Argos |
| Google Cloud Translation | Clé Google Cloud (payant au-delà du quota gratuit) | Très large couverture, langues turciques comprises |
| Microsoft Translator | Clé Azure (palier gratuit) | Optionnel |

**Ta décision (18 octobre) : tous ces moteurs, plus deux accès gratuits sans compte.**

| Ordre par défaut | Moteur | Comment | Fiabilité |
|---|---|---|---|
| 1 | **Yandex gratuit** | Méthode du « widget de traduction de page » de Yandex, celle qu'utilise l'extension WordPress LocoAI (plus de 70 000 sites, mise à jour en octobre 2026). Testée à l'étape 16 | Non officielle : Yandex peut la modifier ou l'arrêter |
| 1 bis | **Yandex avec clé officielle** | Si une clé est saisie, elle passe avant la méthode gratuite | Fiable (payant) |
| 2 | **Google gratuit** | Comme sur le site Google Traduction, sans compte | Non officielle : a déjà cassé une fois chez d'autres logiciels, puis a été réparée |
| 3 | Moteurs avec clé (DeepL, Google Cloud, Microsoft, LibreTranslate) | Clé saisie dans Paramètres | Fiables |
| Dernier recours | **Traduction locale** | Sur le PC | Toujours disponible |

L'ordre sera réglable dans Paramètres. À savoir sur les accès gratuits :

- Le site de Yandex affiche aujourd'hui un captcha (« je ne suis pas un robot ») aux programmes : d'autres logiciels de traduction de jeux, comme Translumo, ont dû abandonner cette voie. C'est pour cela que je passerai par le widget, qui fonctionne encore.
- Yandex et Google ne prévoient pas ces accès pour un logiciel comme RuneCast (leurs API officielles sont faites pour cela) : ils peuvent s'arrêter ou bloquer du jour au lendemain. RuneCast le dira dans l'avertissement, et le repli automatique prendra le relais si l'un d'eux tombe.
- Si le widget ne peut fonctionner qu'avec un navigateur intégré (Qt WebEngine), cela ajouterait environ 150 à 200 Mo à l'application et quelques centaines de Mo de RAM pendant la traduction. J'essaierai d'abord sans.

Conception : tous les moteurs respectent le même « contrat » (langues disponibles lues en direct auprès du moteur, traduction par lots, limites de débit, glossaire natif ou non). Les clés sont rangées dans le **trousseau sécurisé du système** (Gestionnaire d'identification Windows ; GNOME Trousseau ou KWallet sous Linux), sauf en mode portable, où elles restent dans le dossier portable, avec un avertissement.

#### Point 4 : framework d'interface

**Verdict : PySide6** (Qt 6, la bibliothèque officielle de Qt pour Python, licence LGPLv3 compatible GPLv3), avec **Qt Widgets**.

- **Thèmes** : les feuilles de style Qt (QSS, proches du CSS) sont générées à partir d'un fichier de thème JSON (couleurs, arrondis, polices). Les 4 thèmes intégrés et les thèmes personnels utilisent le même mécanisme ; l'éditeur de thème modifie ce fichier avec un aperçu en direct.
- **Multilingue** : système de traduction natif de Qt (fichiers `.ts` éditables avec Qt Linguist, compatibles avec les plateformes de traduction collaborative comme Weblate). Changement de langue sans redémarrer.
- **Arabe (RTL)** : Qt inverse automatiquement toute la mise en page (menus, tableaux, boîtes de dialogue) et gère la liaison des lettres arabes.
- **Polices embarquées** : Noto Sans (latin étendu et cyrillique : ə, ğ, ı, ş, ң, ү, ө, қ…) et Noto Sans Arabic, sous licence OFL. Même rendu sur Windows et Fedora, aucune case vide.
- **Gros volumes** : les tableaux Qt n'affichent que les lignes visibles, donc l'éditeur reste fluide même avec 50 000 répliques.
- **Fedora 44 fonctionne en Wayland uniquement par défaut** (X11 retiré de l'installation par défaut). Qt 6 y fonctionne nativement ; il faut juste un fichier `.desktop` bien relié pour que l'icône s'affiche dans le dock (prévu à l'étape 4).
- Conséquence de version : PySide6 6.12 (octobre 2026) exige sous Linux une glibc 2.34 ou plus récente. **Distributions minimales : Ubuntu 22.04, Debian 12, Linux Mint 21, Fedora 35, Mageia 9.** Debian 11 et Ubuntu 20.04 ne seront pas prises en charge.

Écartés : Tkinter (RTL et thèmes très limités), wxPython (thèmes limités), Dear PyGui (pas de RTL ni de liaison des lettres arabes), Flet/Flutter (couche supplémentaire, plus lourd), QML/Qt Quick (plus moderne visuellement, mais plus complexe pour un gain faible ici).

#### Point 5 : dépôt apt/dnf signé GPG

Principe (comme pour Firefox ou Chrome) : un dépôt « statique », c'est-à-dire de simples fichiers sur un site web, que apt et dnf consultent. Les métadonnées sont **signées** avec une clé GPG RuneCast, ce qui évite tout avertissement de sécurité.

Déroulement d'une publication, entièrement automatique :

1. Tu crées une étiquette de version (par exemple `v1.0.0`) sur GitHub.
2. GitHub Actions construit les fichiers .exe, .deb, .rpm et AppImage.
3. Ils sont publiés dans GitHub Releases, avec leurs empreintes SHA-256 et leurs signatures.
4. Les dépôts apt et dnf sont régénérés, signés et publiés sur GitHub Pages.
5. Les utilisateurs .deb/.rpm reçoivent la mise à jour par leur gestionnaire de paquets habituel.

Détails :

- **Clé GPG** dédiée « RuneCast Repository », RSA 4096 bits (acceptée partout, y compris par les rpm anciens), valable 3 ans et renouvelable. Tu la crées toi-même sur Fedora, je te guiderai pas à pas, avec un certificat de révocation et une copie hors-ligne (clé USB). Elle est confiée à GitHub sous forme de « secret » chiffré pour signer automatiquement.
- **apt** (Debian, Ubuntu, Mint) : métadonnées générées par `apt-ftparchive`, fichier `InRelease` signé. Côté utilisateur, un fichier `runecast.sources` au format moderne avec `Signed-By` (et non `apt-key`, obsolète).
- **dnf** (Fedora, Mageia) : métadonnées `createrepo_c`, **chaque .rpm signé** ainsi que `repomd.xml`. Côté utilisateur, un fichier `runecast.repo` avec `gpgcheck=1` et `repo_gpgcheck=1`. Fedora 44 utilise dnf5, dont la commande d'ajout de dépôt diffère de dnf4 : install.sh gérera les deux.
- **openSUSE** utilise `zypper` et non dnf : même dépôt rpm, autre commande, gérée par install.sh.
- **Hébergement : GitHub Pages**, gratuit. Limites : site de 1 Go maximum et environ 100 Go de trafic par mois (limite souple). On conserve les 3 dernières versions dans le dépôt. Si RuneCast devient populaire, on bascule vers un CDN (Cloudflare R2, par exemple) en changeant seulement l'adresse ; un nom de domaine à toi faciliterait cette bascule (facultatif).
- Alternative étudiée : openSUSE Build Service (gratuit, signe pour toutes les distributions). Il impose un empaquetage « natif » par distribution, beaucoup plus complexe avec PySide6 et CTranslate2. Écarté pour la v1.

#### Point 6 : module d'extraction et de traduction Ren'Py

Idée centrale : **utiliser le système de traduction officiel de Ren'Py.** Ren'Py sait charger des traductions rangées dans `game/tl/<langue>/` sans toucher aux scripts d'origine. C'est le format qu'utilisent les traducteurs humains, et il résiste aux mises à jour du jeu.

Chaîne de traitement :

1. **Détection du jeu** : dossier `game/`, version de Ren'Py (6, 7 ou 8 ; dernière version stable : 8.5.3), plateformes incluses (Windows, Linux), archives `.rpa`, présence de scripts sources `.rpy` ou seulement de scripts compilés `.rpyc`, traductions déjà présentes.
2. **Lecture des archives `.rpa`** en lecture seule (formats RPA-2.0, RPA-3.0 et variantes courantes), extraction vers un espace de travail RuneCast, **jamais dans le jeu**. Lecteur écrit dans RuneCast, avec une lecture **sécurisée** de l'index : l'index d'une archive est un « pickle » Python qui, mal lu, pourrait exécuter du code malveillant.
3. **Extraction des textes**, selon trois stratégies :
   - **A (préférée)** : faire générer **par le moteur Ren'Py du jeu lui-même** le modèle de traduction officiel. Les identifiants sont alors exacts, y compris pour les jeux livrés uniquement en `.rpyc`, et les textes de l'interface du moteur (Sauvegarder, Préférences…) sont inclus.
   - **B (repli)** : décompiler les `.rpyc` avec unrpyc et générer nous-mêmes les blocs de traduction.
   - **C (cas particulier)** : jeu Windows copié sous Fedora, sans moteur Linux dans son dossier. On télécharge une seule fois le SDK Ren'Py officiel de la même version, ou on utilise la stratégie B.

   L'étape 20 (expérimentation) validera A, B et C sur tes vrais jeux **avant** l'écriture du module définitif.
4. **Modèle interne unique** : chaque texte devient une « unité de traduction » (identifiant, fichier, ligne, personnage, type : dialogue, menu, interface ou description, texte source, traduction, statut). Les trois modes de travail, le cache, le glossaire, et plus tard l'OCR et les plugins, manipulent tous ce même objet.
5. **Protection des balises et des variables** avant l'envoi au moteur, puis restauration et contrôle. Sont protégés : les balises Ren'Py `{b}`, `{i}`, `{u}`, `{s}`, `{color=…}`, `{size=…}`, `{font=…}`, `{a=…}`, `{w}`, `{p}`, `{nw}`, `{fast}`, `{cps=…}`, `{image=…}`, `{rb}`/`{rt}`… ; les interpolations `[nom]`, `[nom!t]`, `[objet.attribut]` ; les échappements `{{`, `[[`, `%%`, `\n` ; les formats Python `%s`, `%(nom)s`, `{0}`. Toute ligne dont la restauration échoue est marquée « à vérifier » au lieu d'être écrite.
6. **Polices et sens d'écriture dans le jeu** : beaucoup de jeux utilisent une police sans cyrillique ni arabe, ce qui donne des carrés vides. Le fichier d'activation de la langue ajoute une police de remplacement (Noto) pour la langue cible et active le mode droite-à-gauche de Ren'Py pour l'arabe (à valider sur tes jeux).
7. **Sortie** (les deux modes du cahier des charges) :
   - **Patch séparé** : dossier ou zip contenant `tl/<langue>/`, un petit fichier d'activation de la langue et un LISEZMOI. Il suffit de le copier dans `game/`.
   - **Installation directe, au choix de l'utilisateur** (ta décision du 18 octobre) :
     - *Ajout d'une traduction* (recommandé) : les mêmes fichiers sont écrits dans le jeu, **après sauvegarde automatique** de tout fichier qui serait écrasé ; les scripts d'origine ne sont pas modifiés. « Restaurer » supprime ce que RuneCast a ajouté et remet les originaux.
     - *Remplacement des textes d'origine* (mode avancé) : les textes sont remplacés directement dans les scripts du jeu, après sauvegarde complète. Plus risqué, car un script décompilé n'est pas toujours fidèle : RuneCast l'indique clairement avant de lancer, et « Restaurer » remet le jeu exactement comme avant.
8. **Sauvegarde et restauration** : avant toute écriture, les originaux sont copiés dans le dossier de données RuneCast avec un manifeste (chemin, taille, empreinte SHA-256). La copie est vérifiée, et seulement ensuite le jeu est modifié. La restauration revérifie les empreintes. L'espace disque est contrôlé avant la sauvegarde.
9. **Limites** : certains jeux chiffrent ou modifient leurs archives (formats maison) ou leur chargeur de scripts. RuneCast les détectera et le dira clairement, plutôt que de produire une traduction cassée.

Des outils proches existent (par exemple RenLocalizer ou renpy-translator-gui). J'ai regardé leurs approches, mais RuneCast ne reprend pas leur code.

#### Point 7 : liste exacte des langues turciques de l'interface

| Langue | Nom natif | Code | Écriture proposée | Sens | Remarque |
|---|---|---|---|---|---|
| Turc | Türkçe | tr | latine | gauche → droite | |
| Azéri | Azərbaycan dili | az | latine | gauche → droite | Azéri d'Azerbaïdjan ; l'azéri d'Iran s'écrit en alphabet arabe |
| Ouzbek | Oʻzbekcha | uz | latine | gauche → droite | Écriture officielle ; le cyrillique reste très répandu |
| Kazakh | Қазақша | kk | **cyrillique** | gauche → droite | Passage au latin annoncé, toujours sans calendrier (septembre 2026). Variante latine ajoutable plus tard |
| Turkmène | Türkmençe | tk | latine | gauche → droite | |
| Kirghiz | Кыргызча | ky | cyrillique | gauche → droite | |
| Tatar | Татарча | tt | cyrillique | gauche → droite | Ajouté le 18 octobre |
| Ouïghour | ئۇيغۇرچە | ug | arabe | **droite → gauche** | Ajouté le 18 octobre ; réutilise le support RTL de l'arabe |

Interface : **15 langues** (8 turciques, plus arabe, français, anglais, espagnol, portugais et italien). Deux s'écrivent de droite à gauche : l'arabe et l'ouïghour.

Je peux produire les traductions de l'interface et des pages légales dans toutes ces langues. Pour le turkmène, le kirghiz, le kazakh, l'ouzbek, le tatar et l'ouïghour, une **relecture par un locuteur natif** est vivement recommandée avant la v1.0. Une plateforme comme Weblate (gratuite pour les projets libres) permettra ensuite à la communauté de corriger.

---

### 3. Architecture évolutive (phases 2, 3 et 4)

Organisation du code en couches (dans `src/runecast/`) :

| Couche | Contenu | Dépend de Qt ? |
|---|---|---|
| `core` | Unités de traduction, glossaires, cache, protection des balises, sauvegardes, configuration | Non |
| `engines` | Moteurs de traduction (local, Yandex, DeepL…) | Non |
| `formats` | Lecteurs et écrivains de jeux. **Ren'Py est le premier « format »** | Non |
| `platform` | Dossiers système, mises à jour, trousseau, détection du réseau | Non |
| `ui` | Fenêtres, thèmes, langues de l'interface | Oui |

- **Phase 2 (OCR et overlay)** : ajout d'une « source de texte » (capture d'écran + OCR) et d'une « sortie d'affichage » (overlay ou fenêtre flottante), qui produisent et consomment les mêmes unités de traduction. Point de vigilance noté dès maintenant : sous Wayland (Fedora 44), les fenêtres « toujours au premier plan » et la capture d'écran sont volontairement restreintes ; il faudra passer par les portails du système. Rien à faire en v1.
- **Phase 3 (plugins)** : un plugin est un nouveau « format » (Unity, RPG Maker…) qui respecte le même contrat que le module Ren'Py. Le module Ren'Py est construit dès la v1 comme s'il était un plugin.
- **Phase 4 (jeux en ligne)** : même logique (source = chat, affichage = fenêtre flottante).
- **Utilitaires (ta décision du 14 décembre 2026)** : RuneCast traduira aussi les utilitaires, en local comme en ligne : logiciels ordinaires (menus, boutons, messages) et outils autour des jeux (lanceurs, outils de mods, éditeurs). Ce sera dans une phase après la v1, dont le numéro et le contenu restent à décider ensemble ; la v1 reste centrée sur Ren'Py. Côté code, ce sont de nouveaux « formats » (par exemple les fichiers de langue `.po`, `.ts`/`.qm`, `.properties`, JSON, ou les ressources des `.exe` Windows : pistes à étudier, rien n'est choisi). Ils utiliseront le même contrat que le module Ren'Py : la v1 n'a rien à changer pour les accueillir.
  - Exemple donné par toi : **WPS Office sous Linux**, livré en chinois ou en anglais, doit pouvoir s'afficher dans la langue choisie. WPS Office range les langues de son interface dans des dossiers « mui » (des paquets de langue existent déjà, par exemple pour le français sous Arch Linux) : RuneCast pourrait y ajouter la langue voulue.
  - Points de vigilance : un logiciel installé dans un dossier du système (`/opt`, `C:\Program Files`) demande les droits administrateur pour y écrire ; une mise à jour du logiciel peut effacer la traduction ajoutée (il faudra la réappliquer) ; la règle de sauvegarde automatique avant toute modification s'applique comme pour les jeux.
- La logique (`core`, `engines`, `formats`) ne dépend pas de l'interface : elle est testable automatiquement et pourra aussi servir en ligne de commande.

Emplacement des données :

| Données | Windows | Linux | Mode portable |
|---|---|---|---|
| Configuration, thèmes, glossaires, profils de jeux | `%APPDATA%\RuneCast` | `~/.config/runecast` | `RuneCast-Portable\data\` |
| Modèles, cache, historique, sauvegardes des jeux (volumineux) | `%LOCALAPPDATA%\RuneCast` | `~/.local/share/runecast` | `RuneCast-Portable\data\` |

**Décision du 18 octobre** : séparation selon la norme (Q11). L'utilisateur peut aussi choisir **un dossier de son choix pour toutes les données** (Aide → Dossiers de RuneCast…). Au changement, RuneCast copie tout, vérifie la copie, puis propose de supprimer l'ancien emplacement, jamais sans son accord.

Le cahier des charges mentionne `~/.config`. Je propose de suivre la norme Linux (XDG), qui range les gros fichiers (modèles de plusieurs centaines de Mo) dans `~/.local/share` (Q11). Les installeurs et les mises à jour ne touchent **jamais** ces dossiers. Chaque fichier de données porte un numéro de version pour pouvoir le migrer sans perte.

**Mode local, tel que tu l'as précisé** : au premier lancement, RuneCast demande si l'on veut traduire avec internet ou en local (modifiable ensuite dans Paramètres). En mode local, **aucune phrase n'est envoyée à un service de traduction** : tout est traduit sur le PC. Internet reste utilisé pour le reste : mises à jour de RuneCast et téléchargement des modèles de traduction. En mode en ligne, RuneCast envoie les phrases au moteur choisi (Yandex, Google…).

---

### 4. Liste complète des dépendances

#### 4.1 À installer sur ton PC Windows 10 (développement)

| Outil | Utilité | À partir de l'étape |
|---|---|---|
| Git for Windows | Historique du code, envoi vers GitHub | 1 |
| uv | Installe Python 3.13 et toutes les bibliothèques, sans toucher au système | 1 |
| Visual Studio Code (recommandé) | Éditeur de code | 1 |
| Compte GitHub | Hébergement du code | 1 |
| Inno Setup 6 | Fabrication de RuneCast-Setup.exe pour tes tests (la version officielle est construite par GitHub) | 36 |

Pas besoin d'installer Python à la main : uv s'en charge.

#### 4.2 À installer sur ton PC Fedora 44 (développement)

| Paquet(s) | Utilité | À partir de l'étape |
|---|---|---|
| `git`, `uv` | Comme sous Windows (uv est dans les dépôts Fedora 44) | 1 |
| VS Code (dépôt Microsoft) ou un autre éditeur | Édition du code | 1 |
| `xcb-util-cursor` | Bibliothèque exigée par Qt 6 en mode X11/XWayland | 4 |
| `distrobox` et/ou GNOME Boxes | Tester .deb et AppImage sur Ubuntu, Mint ou Debian sans autre PC | 39 |
| `dpkg` (facultatif) | Inspecter les .deb depuis Fedora | 39 |
| `gnupg2`, `rpm-sign`, `createrepo_c` | Clé GPG, signature et test du dépôt | 43 |

Les commandes exactes seront données à chaque étape.

#### 4.3 Bibliothèques Python (embarquées dans RuneCast : rien à installer pour l'utilisateur)

| Bibliothèque | Rôle | Licence | Étape |
|---|---|---|---|
| PySide6-Essentials | Interface Qt 6 (version allégée, sans modules inutiles) | LGPLv3 | 4 |
| PySide6-Addons (Qt WebEngine), **seulement si nécessaire** | Navigateur intégré, au cas où le widget Yandex gratuit l'exigerait | LGPLv3 | 16 |
| platformdirs | Bons dossiers de données selon le système | MIT | 6 |
| httpx | Échanges réseau (moteurs en ligne, modèles, mises à jour) | BSD | 13 |
| ctranslate2 | Exécution des modèles locaux sur CPU (int8) | MIT | 13 |
| sentencepiece | Découpage du texte pour les modèles | Apache 2.0 | 13 |
| psutil | Mesure de la RAM et du CPU (choix du modèle, nombre de cœurs) | BSD | 13 |
| keyring | Rangement sécurisé des clés API | MIT | 16 |
| unrpyc (copié dans le code source, licence conservée) | Décompilation des `.rpyc` (stratégie B) | MIT, revérifiée lors de l'intégration | 24 |
| cryptography | Vérification de la signature des mises à jour | Apache 2.0 / BSD | 46 |
| packaging | Comparaison des numéros de version | Apache 2.0 / BSD | 46 |

Bibliothèque standard de Python (déjà incluse) : sqlite3 (cache, historique), json, zipfile, zlib, hashlib, logging.

Outils de développement (non livrés aux utilisateurs) : pytest et pytest-qt (tests automatiques), ruff (qualité et mise en forme du code), PyInstaller (fabrication des exécutables), outils de traduction Qt lupdate et lrelease (fournis avec PySide6).

Toutes ces licences sont compatibles avec la GPLv3.

#### 4.4 Outils de fabrication (exécutés automatiquement par GitHub Actions)

Inno Setup (installeur Windows), PyInstaller, nfpm (.deb et .rpm), appimagetool avec le nouveau runtime AppImage, apt-ftparchive, createrepo_c, rpmsign, GnuPG. La version Linux est construite dans un conteneur à glibc 2.34–2.35, pour rester compatible avec les distributions un peu anciennes.

#### 4.5 Ce que l'utilisateur final doit avoir

| Plateforme | Prérequis |
|---|---|
| Windows 10 (22H2) ou 11, 64 bits | Rien |
| Fedora, Mageia (.rpm) | Bibliothèques graphiques standard (Mesa/OpenGL, fontconfig, freetype, libxkbcommon, xcb-util-cursor, D-Bus). Déclarées par nom de bibliothèque (« soname ») dans le .rpm : dnf les installe automatiquement, quel que soit le nom du paquet dans la distribution |
| openSUSE (.rpm via zypper) | Comme Fedora |
| Debian, Ubuntu, Mint (.deb) | `libgl1`, `libegl1`, `libfontconfig1`, `libfreetype6`, `libxkbcommon0`, `libxkbcommon-x11-0`, `libxcb-cursor0`, les bibliothèques `libxcb-*` utilisées par Qt, `libdbus-1-3`. Installées automatiquement par apt ; liste exacte figée à l'étape 39 |
| AppImage (toute distribution x86_64 récente) | FUSE 3, présent par défaut presque partout. Le nouveau runtime AppImage n'exige plus libfuse2 ; à défaut de FUSE, lancement possible avec `--appimage-extract-and-run`. install.sh vérifie et propose l'installation |
| Code source | Git et uv (procédure documentée, identique sous Windows et Linux) |
| Facultatif sous Linux | Un trousseau (GNOME Keyring ou KWallet) pour les clés API ; sinon stockage local avec avertissement |
| Matériel | 8 Go de RAM, processeur 64 bits, pas de GPU. Disque : environ 300 Mo pour l'application, plus les modèles choisis |

Distributions minimales : glibc 2.34 ou plus récente (voir point 4).
Internet n'est nécessaire que pour le mode en ligne, le téléchargement des modèles et les mises à jour.

---

### 5. Plan de développement (51 étapes)

Règles appliquées à **chaque** étape :

- une seule étape à la fois ;
- je fournis le code complet des fichiers créés ou modifiés, les commandes de test pour **Windows 10 et Fedora 44**, la liste des points à vérifier et les nouvelles dépendances avec leur utilité ;
- tu testes sur une **copie** de jeu, jamais sur ton seul exemplaire ;
- un **commit git** est créé à chaque étape validée ;
- j'attends ton « OK étape X » avant de continuer. *(Changé ensuite par ta décision : j'enchaîne les étapes sans attendre, et je m'arrête seulement quand j'ai besoin de toi.)*

La dernière colonne renvoie aux sections de ta checklist (document 2).

#### Jalon 1 : démarrage (étapes 1 à 5)

| N° | Étape | Ce que tu pourras vérifier | Checklist |
|---|---|---|---|
| 1 | Préparer les deux PC (Git, uv, Python 3.13, éditeur) et créer le dépôt public `davidharputoglu/RuneCast` (dossier principal : `C:\ai\RuneCast`) | `git --version` et `uv run python --version` (3.13) répondent sur les deux PC ; dépôt visible sur GitHub | B |
| 2 | Squelette du projet : LICENSE GPLv3, README avec la structure des dossiers, configuration, en-tête GPL type, premier test automatique | `uv run pytest` réussit sur les deux PC ; LICENSE visible sur GitHub | B |
| 3 | Logo → icônes : ton image **sans retouche**, découpée en carré autour de l'hexagone puis réduite. .ico Windows (16 à 256 px), PNG Linux (16 à 512 px), favicon | Icônes identiques à l'aperçu du 18 octobre | B |
| 4 | Première fenêtre : icône, thème turquoise de base, menu Aide → À propos (crédits, e-mail, version, GPLv3) | Se lance sur Windows 10 et Fedora 44 (Wayland) ; icône dans la barre des tâches et le dock | E |
| 5 | Tests automatiques sur GitHub (Windows et Linux) à chaque envoi de code | Coche verte sur GitHub | A |

#### Jalon 2 : socle de l'application (étapes 6 à 10)

| N° | Étape | Ce que tu pourras vérifier | Checklist |
|---|---|---|---|
| 6 | Dossiers de données, configuration versionnée, mode portable, journal (logs) | Fichiers créés aux bons endroits ; en mode portable, tout est écrit à côté de l'exécutable | — |
| 7 | Langues de l'interface : mécanisme, français, anglais, arabe d'essai (RTL), polices Noto | Bascule FR/EN sans redémarrer ; l'arabe s'affiche en miroir | E |
| 8 | Les 4 thèmes intégrés, Turquoise par défaut | Turquoise au premier lancement ; bascule vers Noir, Sombre, Clair | E |
| 9 | Éditeur de thèmes personnels : créer, enregistrer, recharger, importer, exporter | Thème personnel conservé après redémarrage | E |
| 10 | Fenêtre principale complète : vrais menus et boîte Paramètres ; tout élément visible fonctionne | Aucun bouton ni menu factice | E |

#### Jalon 3 : traduction (étapes 11 à 19)

| N° | Étape | Ce que tu pourras vérifier | Checklist |
|---|---|---|---|
| 11 | Protection des balises et variables Ren'Py (masquage, restauration, contrôle), avec une centaine de cas de test | Tests réussis ; démonstration en ligne de commande | D |
| 12 | Cache et historique des traductions (SQLite) | Une phrase identique n'est pas retraduite (visible dans le journal) | D |
| 13 | Moteur local : modèles Argos via CTranslate2, gestionnaire de modèles (catalogue, téléchargement, SHA-256, suppression, pack hors-ligne) | Traduction anglais → français avec le Wi-Fi coupé | D |
| 14 | Banc d'essai sur tes deux PC : vitesse et RAM ; réglages par défaut (cœurs, taille des lots) | Chiffres mesurés ; RAM stable | D |
| 15 | *(si Q6 = oui)* Modèle étendu NLLB-200, avec acceptation de la licence | Traduction anglais → kazakh en local | D |
| 16 | Moteurs en ligne : Yandex gratuit (widget) et Yandex avec clé, Google gratuit, DeepL, LibreTranslate, Google Cloud, Microsoft ; ordre réglable ; clés dans le trousseau ; bouton « Tester » ; estimation du coût pour les moteurs payants | Test réel de Yandex et de Google gratuit, et d'au moins un moteur avec clé | D |
| 17 | Repli automatique (moteur suivant, puis local) et mode local | Wi-Fi coupé en pleine traduction : ça continue en local. En mode local, aucune connexion vers un service de traduction (seuls les mises à jour et les modèles utilisent internet) | D |
| 18 | Glossaires par jeu : tableau éditable, import/export CSV, application forcée et rapport de contrôle | Un terme imposé est identique partout | D |
| 19 | Assistant de premier lancement (langue, thème, en ligne ou local, modèle) | Apparaît sur un profil vierge ; les choix restent modifiables dans Paramètres | E |

#### Jalon 4 : cœur Ren'Py (étapes 20 à 27)

| N° | Étape | Ce que tu pourras vérifier | Checklist |
|---|---|---|---|
| 20 | Expérimentation sur tes jeux de test, sans interface : versions, archives, jeux en `.rpyc` seuls, génération par le moteur du jeu. Rapport et choix final entre les stratégies A, B, C | Rapport relu ensemble | C |
| 21 | Détection et analyse d'un jeu, création de son profil | Informations correctes sur tes jeux, sur les deux PC | C |
| 22 | Sauvegarde et restauration (manifeste SHA-256), avant toute écriture | Modification puis restauration : empreintes identiques à l'original | C |
| 23 | Lecture des archives `.rpa` (lecture seule) | Extraction réussie sur un jeu sous Fedora et sur un jeu sous Windows | C |
| 24 | Extraction des textes : dialogues, menus, interface, textes du moteur | Comptes et exemples cohérents ; menus bien détectés | C |
| 25 | Écriture de `tl/<langue>`, activation de la langue, polices et RTL ; installation directe et désinstallation | Le jeu se lance traduit sur les deux PC ; la restauration fonctionne | C |
| 26 | Export « patch séparé » (zip + LISEZMOI) | Patch installé à la main sur une copie propre : il fonctionne | C |
| 27 | Mode avancé : remplacement des textes d'origine dans les scripts du jeu (après sauvegarde complète) | Jeu traduit, puis restauration identique à l'original | C |

#### Jalon 5 : modes de travail (étapes 28 à 32)

| N° | Étape | Ce que tu pourras vérifier | Checklist |
|---|---|---|---|
| 28 | Bibliothèque de jeux (un profil par jeu) | Ajouter, retirer et rouvrir un jeu | C |
| 29 | Mode 1 : éditeur intégré avec prévisualisation, puis application | Une ligne corrigée apparaît corrigée dans le jeu | C |
| 30 | Mode 2 : traduction entièrement automatique (progression, pause, reprise, annulation, temps restant) | Jeu complet traduit ; interface jamais figée ; RAM stable | C, D |
| 31 | Mode 3 : édition a posteriori de traductions existantes (y compris faites par d'autres outils) | Rouvrir, modifier, réappliquer | C |
| 32 | Export et import des configurations, glossaires et profils | Export sous Windows, puis import sous Fedora | H |

#### Jalon 6 : langues et pages légales (étapes 33 et 34)

| N° | Étape | Ce que tu pourras vérifier | Checklist |
|---|---|---|---|
| 33 | Traduction complète de l'interface dans les 15 langues | Toutes les langues basculent ; en arabe, aucun texte tronqué ni inversé | E |
| 34 | Pages Avertissement, À propos, Licence, Crédits dans toutes les langues. Pour la Licence : résumé traduit + texte officiel anglais de la GPLv3 (seule version juridiquement valable) | Pages présentes dans chaque langue ; crédits et e-mail visibles | E |

#### Jalon 7 : paquets Windows (étapes 35 à 37)

> **Avancé le 16 décembre 2026 (ta demande) :** une version de test (« dev ») existe dès la version 0.1.18 : installateur Windows (étape 36, version de base), `.deb` et `.rpm` (étapes 38 et 39, version de base), fabriqués, installés et testés par GitHub, publiés dans Releases à chaque envoi (une partie de l'étape 42). Les étapes 35 à 42 restent au plan pour la terminer : version portable, AppImage, ARM, signatures, dépôts de mise à jour, mise à jour intégrée.

| N° | Étape | Ce que tu pourras vérifier | Checklist |
|---|---|---|---|
| 35 | Exécutable Windows (PyInstaller, format dossier) | Se lance sur un Windows 10 sans Python (machine virtuelle ou Bac à sable Windows) | F |
| 36 | RuneCast-Setup.exe (Inno Setup) : installation pour l'utilisateur sans droits administrateur, raccourcis, désinstallation qui conserve tes données | Installer, lancer, désinstaller : les données restent intactes | F |
| 37 | RuneCast-Portable.exe | Fonctionne depuis une clé USB, sans installation, données à côté | F |

#### Jalon 8 : paquets Linux (étapes 38 à 41)

| N° | Étape | Ce que tu pourras vérifier | Checklist |
|---|---|---|---|
| 38 | Exécutable Linux et paquet .rpm | Installation du fichier avec dnf sur Fedora 44 ; entrée de menu et icône | F |
| 39 | Paquet .deb | Installation avec apt sur Mint ou Ubuntu (machine virtuelle ou distrobox) | F |
| 40 | AppImage | Se lance sur Fedora 44 et sur au moins une autre distribution | F |
| 41 | *(si Q8 = oui)* Paquets ARM64 | Construits par GitHub (non testables sur tes PC) | F |

#### Jalon 9 : publication et mises à jour (étapes 42 à 48)

| N° | Étape | Ce que tu pourras vérifier | Checklist |
|---|---|---|---|
| 42 | Publication automatique : une étiquette de version produit tous les fichiers, empreintes et signatures dans GitHub Releases | Version de test publiée avec tous ses fichiers | G |
| 43 | Clé GPG (tu la crées, je te guide) et dépôts apt et dnf sur GitHub Pages | Après ajout du dépôt sur Fedora, `dnf install runecast` sans avertissement ; idem avec apt sur Mint (machine virtuelle) | G |
| 44 | Mises à jour système : publication d'une fausse version 1.0.1 | `dnf upgrade` et `apt upgrade` la récupèrent | G |
| 45 | install.sh : détection de la distribution, de l'architecture et des dépendances manquantes ; choix du format ; ajout du dépôt | Cas testés : Fedora, Mint, distribution inconnue, ARM | F |
| 46 | Mise à jour intégrée Windows (Setup et portable) : téléchargement en arrière-plan, vérification de signature, installation silencieuse | Passage 1.0 → 1.1 de test sans intervention (ou une simple confirmation si droits administrateur) | G |
| 47 | Mise à jour intégrée de l'AppImage | Même test | G |
| 48 | Conservation des données après mise à jour (migrations) | Thèmes, glossaires et profils intacts | G |

#### Jalon 10 : finalisation (étapes 49 à 51)

| N° | Étape | Ce que tu pourras vérifier | Checklist |
|---|---|---|---|
| 49 | *(facultatif, en parallèle)* Candidature SignPath pour signer l'exécutable Windows | Plus d'alerte SmartScreen « éditeur inconnu » | H |
| 50 | Documentation : README complet, guide utilisateur EN/FR/TR, guide de contribution, installation depuis les sources | Procédure « depuis les sources » testée sur les deux PC | H |
| 51 | Recette finale v1.0 : test de bout en bout, RAM, console propre, en-têtes GPL vérifiés automatiquement, restauration ; publication de la v1.0.0 | Toutes les cases de la section H cochées | H |

---

### 6. Questions

#### Tranchées le 18 octobre

| Q | Sujet | Ta réponse |
|---|---|---|
| Q1 | Moteurs en ligne | Tous : Yandex gratuit (essai par le widget) et Yandex avec clé, Google gratuit, et les moteurs avec clé. Yandex en premier |
| Q2 | Installation directe dans le jeu | Les deux façons, au choix de l'utilisateur ; le remplacement des textes d'origine est marqué « avancé » |
| Q3 | Langues turciques | Les 8 : turc, azéri, ouzbek, kazakh, turkmène, kirghiz, tatar, ouïghour |
| Q5 | Mode local | Local = aucune traduction par internet ; les mises à jour et les modèles peuvent utiliser internet |
| Q9 | GitHub | Dépôt public `davidharputoglu/RuneCast`, dossier principal `C:\ai\RuneCast` |
| Q10 | Icône | Ton image sans retouche : découpe carrée autour de l'hexagone, puis réduction aux tailles standard |
| Q11 | Dossiers de données | Séparation selon la norme de chaque système, plus le choix possible d'un dossier unique par l'utilisateur (copie vérifiée, suppression de l'ancien seulement avec accord) |

**Ajustement de ta checklist (section D)** suite à ta réponse Q5 : la case « En mode local : aucune connexion réseau sortante » devient « En mode local : aucune phrase envoyée à un service de traduction ».

#### À poser plus tard, une par une, quand on arrivera à l'étape

| Q | Question (en clair) | Ma proposition | Étape |
|---|---|---|---|
| Q6 | Proposer le modèle NLLB-200 (licence non commerciale) en téléchargement optionnel, pour le kazakh, l'ouzbek et le turkmène en local ? | Oui, avec écran d'acceptation | 15 |
| Q12 | Quels jeux Ren'Py utiliser pour les tests ? | 2 ou 3 jeux : un ancien, un récent (Doki Doki Literature Club est gratuit sur Steam) | 20 |
| Q4 | Portugais du Portugal ou du Brésil ? Espagnol d'Espagne ou d'Amérique latine ? | Brésil ; Espagne | 33 |
| Q7 | Version portable Windows : se décompresse une seule fois dans un dossier (rapide) ou à chaque lancement (lent) ? | Une seule fois | 37 |
| Q8 | Linux sur processeur ARM : paquets dédiés, ou installation depuis les sources ? | Depuis les sources en v1 | 41 |

**Tes réponses (fin octobre 2026) :** Q6 oui, avec acceptation de la licence ; Q4 portugais du Portugal et espagnol d'Espagne ; Q7 et Q8 comme proposé (décompression une seule fois ; ARM depuis les sources en v1). Q12 toujours ouverte : les jeux de test sont attendus dans `C:\ai\RuneCast\jeux-test\` pour l'étape 20.

---

### 7. Sources (consultées le 18 octobre 2026)

La liste des sources (liens) est commune aux trois langues : voir la fin de ce document.

---

## 🇹🇷 Türkçe

**RuneCast v1.0: teknik görüş, bağımlılıklar ve geliştirme planı**

> **İstenen ilk teslimat (2 numaralı kural): kod yok.**
> 18 Ekim 2026'da yazıldı, **aynı gün senin yanıtlarınla güncellendi** (çevrim içi motorlar, diller, yerel mod, GitHub, simge, doğrudan kurulum). Durum: **18 Ekim 2026'da onaylandı ("OK plan").**
> Proje: RuneCast, HARPUTOGLU David tarafından yapay zekâ yardımıyla oluşturuldu. GPLv3 lisansı.

### İçindekiler

1. Bir bakışta kararlar
2. 13. bölümün 7 maddesi hakkında gerekçeli görüş
3. Gelişebilen mimari (2., 3. ve 4. aşamalar)
4. Bağımlılıkların tam listesi
5. Geliştirme planı (51 adım)
6. Kodlamadan önce karara bağlanacak sorular
7. Kaynaklar

---

### 1. Bir bakışta kararlar

| # | Konu | Önerim | İlgili soru |
|---|---|---|---|
| 1 | Dil | **Python 3.13** (onaylandı), iki bilgisayarında **uv** ile kurulup yönetilir | — |
| 2 | Yerel çeviri | Varsayılan olarak **Argos modelleri** (CTranslate2 ile çalıştırılır, int8 nicemlenmiş). Argos'un kapsamadığı diller için seçenek olarak **NLLB-200 600M** | S6 |
| 3 | Çevrim içi motorlar | **Önce Yandex** (senin favorin): çalışıyorsa "parçacık" yöntemiyle (LocoAI WordPress eklentisinin yöntemi) ücretsiz ya da resmî anahtarla. İkinci olarak **hesapsız ücretsiz Google**. DeepL, LibreTranslate, Google Cloud ve Microsoft anahtarla, seçenek olarak | ✅ karara bağlandı |
| 4 | Arayüz | **PySide6 (Qt 6, Qt Widgets)** | — |
| 5 | apt/dnf deposu | Her sürümde **GitHub Pages** üzerinde otomatik yayımlanan, **GPG ile imzalı** statik depo | — |
| 6 | Ren'Py | **Ren'Py'ın resmî çeviri sistemi** (`game/tl/<dil>/`), mümkünse oyunun kendi motoru tarafından üretilir. Her zaman yedekleme ve geri yükleme. **İki kurulum yolu, seçim senin**: bir çeviri eklemek veya özgün metinleri değiştirmek (gelişmiş mod) | S12 |
| 7 | Türk dilleri | **Türkçe, Azerbaycanca, Özbekçe, Kazakça, Türkmence, Kırgızca, Tatarca, Uygurca** (8 dil; toplam 15 arayüz dili) | ✅ karara bağlandı |

---

### 2. 13. bölümün 7 maddesi hakkında gerekçeli görüş

#### Madde 1: Python mu, başka bir seçenek mi?

**Karar: Python, onaylandı.**

Neden:

- **Ren'Py Python ile yazılmıştır.** Oyunların derlenmiş betikleri (`.rpyc`) serileştirilmiş Python nesneleridir ("pickle"): onları düzgün okuyabilen yalnızca Python'dur. Başvuru aracı unrpyc, Ren'Py 6.18'den 8'e kadar kapsar. Ayrıca her oyunla gelen Ren'Py motoru, RuneCast'in yönetebileceği bir Python programıdır (bkz. madde 6).
- **Yerel çeviri ve OCR (2. aşama)**: ciddi yapı taşlarının (CTranslate2, SentencePiece, ONNX biçimindeki OCR motorları) olgun Python arayüzleri vardır. Ağır hesaplamayı bu kitaplıklar C++ ile yapar: Python yalnızca yönetir, bu yüzden hız sorun değildir.
- Tüm proje için **tek bir dil**: senin için kurması ve test etmesi, katkıda bulunanlar için devralması daha kolay.

Neden Tauri + Rust değil: çalıştırılabilir dosyalar daha hafif ve arayüz web teknolojileriyle olurdu, ama **her durumda** yanında Python da götürülmesi gerekirdi (Ren'Py ve modeller için). İki dil, iki araç zinciri ve iki kat arıza kaynağı olurdu. Linux'ta Tauri ayrıca sürümü dağıtıma göre değişen WebKitGTK'ya bağlıdır.

Python'un gerçek sakıncaları ve çareleri:

| Sakınca | Çare |
|---|---|
| Daha büyük uygulama (kurulu olarak 100 ile 150 MB mertebesinde, ölçülecek) | Bir masaüstü yazılımı için kabul edilebilir. Çeviri modelleri ayrıca indirilir |
| Her şey her açılışta kendini açan tek bir .exe içine paketlenirse yavaş başlangıç | "Klasör" biçiminde dağıtım (taşınabilir sürüm için bkz. S7) |
| PyInstaller ile üretilen imzasız .exe dosyaları bazen SmartScreen'i veya antivirüsü tetikler | SignPath Foundation'ın açık kaynak programı aracılığıyla ücretsiz kod imzalama (49. adım) |
| Ağır hesaplamalar sırasında arayüz donabilir | Çeviriler arka planda çalışır: arayüz akıcı kalır |

Sürüm: **Python 3.13**, iki makineye de **uv** ile kurulur (uv, Fedora 44 depolarındadır ve Windows'ta tek bir komutla kurulur). Fedora 44'ün sistem Python'una (3.14) **dokunulmaz**. Temel kitaplıklar (PySide6, CTranslate2) 3.13 ve 3.14 için paketler yayımlıyor; paketleme dahil tüm zincir için en güvenli seçim 3.13'tür.

#### Madde 2: yerel çeviri modeli (8 GB RAM, GPU yok)

Resmî Argos dizininde denetlenen durum (Ekim 2026): Argos **İngilizce ↔** Fransızca, İspanyolca, Portekizce (Portekiz ve Brezilya), İtalyanca, Arapça, Türkçe, Azerbaycanca, Kırgızca ve kırk kadar başka dil için modeller sunuyor. Buna karşılık **Kazakça, Özbekçe ve Türkmence yok.**

| Seçenek | Kapsam | Disk / RAM (yaklaşık, 14. adımda ölçüldü) | Lisans | Önerilen rol |
|---|---|---|---|---|
| **Argos Translate** (CTranslate2 biçimi, int8) | İngilizce üzerinden ~50 dil | Çeviri yönü başına ~100 MB / birkaç yüz MB | Özgür (her model için gösterilir) | **Varsayılan** |
| **NLLB-200 damıtılmış 600M** (int8) | Kazakça, Özbekçe, Türkmence, Uygurca, Tatarca dahil 200 dil, doğrudan çeviri | ~600 MB / ~1 ile 1,5 GB | **CC-BY-NC 4.0**: ticari olmayan kullanım; Meta onu bir "araştırma modeli" olarak sunar | **Seçenek**, lisans açıkça kabul edildikten sonra indirilir |
| OPUS-MT İngilizce → Türk dilleri | 24 Türk dili çeşidi | ~300 MB | Apache 2.0 | Elendi: Özbekçe (BLEU 3,4), Türkmence (5,9) ve Kazakçada (11,1) çok düşük puanlar |
| Küçük yerel dil modeli (Ollama, LM Studio) | Değişken | 3 ile 5 GB RAM, işlemcide yavaş | Değişken | Daha sonra (v1.x), gelişmiş seçenek |

Önemli teknik seçim: **`argostranslate` Python kitaplığının kendisini kullanmayacağım**, yalnızca **model dosyalarını** CTranslate2 ve SentencePiece ile doğrudan okuyacağım. Neden: 1.10 sürümünde (Ekim 2025) hâlâ PyTorch'u getiren Stanza'ya bağlıdır; bu da birkaç yüz MB gereksiz yük ve çok fazla RAM demektir. Oyun replikleri kısadır: basit bir cümle bölücü yeterlidir.

**Paketle mi gelir, indirilir mi? İlk kullanımda indirilir**, yalnızca seçilen diller için (tüm modelleri paketlemek birkaç GB tutardı). İlerleme çubuğu, SHA-256 parmak izi denetimi, kesintiden sonra devam ve silme ile birlikte. İnternetsiz makineler için bir **çevrim dışı paket** içe aktarılabilecek (başka bir bilgisayarda indirilmiş, USB bellekle kopyalanmış). Model kataloğu sürümlenir ve ayrı bir GitHub deposunda barındırılır.

Bilinmesi gereken sınırlar:

- Argos, İngilizce içermeyen çiftlerde İngilizce üzerinden geçer (Fransızca → Türkçe, Fransızca → İngilizce → Türkçe olur); bu da kaliteyi düşürür. Ren'Py oyunlarının büyük çoğunluğu İngilizce olduğu için sık durum (İngilizce → X) doğrudandır.
- Bir oyunu yerel olarak Kazakçaya, Özbekçeye veya Türkmenceye çevirmek için kullanılabilir sonucu yalnızca NLLB verir (bkz. S6).
- Yerel makine çevirisi bir insan çevirmenin belirgin biçimde altında kalır: yerleşik düzenleyici düzeltmeler içindir.

#### Madde 3: Yandex erişimi ve alternatif motorlar

**Yöntem: resmî Yandex Translate v2 API'si**, bugün Yandex AI Studio'ya bağlı; RuneCast içinde yazılmış küçük bir istemciyle çağrılır.

- Erişim noktası: `translate.api.cloud.yandex.net/translate/v2/translate`, bir API anahtarı ve bir klasör kimliği (folderId) ile.
- Yararlı özellikler: HTML modu (etiketleri korumaya yardım eder), yerleşik sözlük (istek başına en fazla 50 çift), istek başına en fazla 10.000 karakter.
- Gösterilen maliyet: milyon karakter başına yaklaşık **vergisiz 4,10 $**, belirtilmiş ücretsiz teklif yok. Büyük bir oyun (yaklaşık 1 milyon karakter) bu durumda yaklaşık 4 $ tutar. RuneCast çeviriyi başlatmadan önce bir tahmin gösterecek.

Neden `deep-translator` kitaplığı değil: Yandex bölümü, Yandex'in ücretsiz anahtarlarını durdurduğu eski v1.5 API'sini hedefler. Diğer motorlar için motor başına birkaç düzine satırlık kendi istemcimiz daha iyidir (hataların, kotaların ve yedeğe geçişin ince yönetimi).

**Sana belirtmem gereken üç çekince:**

1. **Fransa'dan hesap açmak belirsiz.** Rusya dışındaki müşteriler Sırbistan veya Dubai'deki şirketler üzerinden dolar ile faturalandırılıyor ve Yandex'in "uluslararası" sayfası yalnızca "Şirket (yerleşik olmayan)" hesap türü sunuyordu. Fransız bir bireyin kaydolup ödeme yapabildiğini doğrulayamadım.
2. Rusya ile bağlantılı ödemelere ilişkin **Avrupa yaptırımları bağlamı**: senin tarafından denetlenmeli (hukukçu değilim).
3. **Güncel güvenilirlik**: Meduza'ya göre (15 Ekim 2026), Yandex'in üç veri merkezine yapılan insansız hava aracı saldırıları (7-11 Ekim) bulut hizmetlerini aksattı ve Yandex'in durum sayfası AI Studio'yu kullanılamaz gösteriyordu. Bu sayfaya kendim bakamadım.

Sonuç: Yandex, şartnamenin istediği gibi **çevrim içi modun varsayılan motoru** olarak kalıyor ve **otomatik yedeğe geçiş** (bir sonraki motora, sonra yerele) yalnızca internet kesintisini değil, çöken bir hizmeti, bir engellemeyi, aşılan bir kotayı veya reddedilen bir anahtarı da kapsayacak.

Alternatif motorlar (hepsi resmî API'lerle, anahtar kullanıcı tarafından girilir):

| Motor | Erişim | Not |
|---|---|---|
| DeepL | API Free (aylık ücretsiz kota, hesap gerekir) veya Pro | Avrupa dillerinde mükemmel kalite; etiketleri yönetir |
| LibreTranslate | Ayarlanabilir adres (kişisel sunucu veya anahtarlı herkese açık örnek) | Özgür; Argos ile aynı model ailesini kullanır |
| Google Cloud Translation | Google Cloud anahtarı (ücretsiz kotanın ötesinde ücretli) | Türk dilleri dahil çok geniş kapsam |
| Microsoft Translator | Azure anahtarı (ücretsiz katman) | İsteğe bağlı |

**Senin kararın (18 Ekim): tüm bu motorlar ve ayrıca hesapsız iki ücretsiz erişim.**

| Varsayılan sıra | Motor | Nasıl | Güvenilirlik |
|---|---|---|---|
| 1 | **Ücretsiz Yandex** | Yandex'in "sayfa çeviri parçacığı" yöntemi; LocoAI WordPress eklentisinin kullandığı yöntem (70.000'den fazla site, Ekim 2026'da güncellendi). 16. adımda denendi | Resmî değil: Yandex onu değiştirebilir veya durdurabilir |
| 1 bis | **Resmî anahtarlı Yandex** | Bir anahtar girilirse ücretsiz yöntemden önce gelir | Güvenilir (ücretli) |
| 2 | **Ücretsiz Google** | Google Çeviri web sitesindeki gibi, hesapsız | Resmî değil: başka yazılımlarda bir kez bozuldu, sonra onarıldı |
| 3 | Anahtarlı motorlar (DeepL, Google Cloud, Microsoft, LibreTranslate) | Anahtar Ayarlar'da girilir | Güvenilir |
| Son çare | **Yerel çeviri** | Bilgisayarda | Her zaman kullanılabilir |

Sıra Ayarlar'dan değiştirilebilecek. Ücretsiz erişimler hakkında bilinmesi gerekenler:

- Yandex'in sitesi bugün programlara bir captcha ("ben robot değilim") gösteriyor: Translumo gibi başka oyun çeviri yazılımları bu yoldan vazgeçmek zorunda kaldı. Bu yüzden hâlâ çalışan parçacık üzerinden geçeceğim.
- Yandex ve Google bu erişimleri RuneCast gibi bir yazılım için öngörmüyor (resmî API'leri bunun için yapılmıştır): bir gün ansızın durabilir veya engelleyebilirler. RuneCast bunu uyarıda söyleyecek ve biri çökerse otomatik yedeğe geçiş devralacak.
- Parçacık yalnızca yerleşik bir tarayıcıyla (Qt WebEngine) çalışabiliyorsa, uygulamaya yaklaşık 150 ile 200 MB ve çeviri sırasında birkaç yüz MB RAM eklerdi. Önce onsuz deneyeceğim.

Tasarım: tüm motorlar aynı "sözleşmeye" uyar (motordan canlı okunan kullanılabilir diller, toplu çeviri, hız sınırları, yerleşik sözlük olup olmadığı). Anahtarlar **sistemin güvenli anahtarlığında** saklanır (Windows Kimlik Bilgileri Yöneticisi; Linux'ta GNOME Keyring veya KWallet); taşınabilir mod hariç: orada bir uyarıyla birlikte taşınabilir klasörde kalırlar.

#### Madde 4: arayüz çatısı

**Karar: PySide6** (Qt 6, Qt'nin Python için resmî kitaplığı, GPLv3 ile uyumlu LGPLv3 lisansı), **Qt Widgets** ile.

- **Temalar**: Qt stil sayfaları (CSS'e yakın QSS) bir JSON tema dosyasından (renkler, yuvarlak köşeler, yazı tipleri) üretilir. 4 yerleşik tema ve özel temalar aynı mekanizmayı kullanır; tema düzenleyicisi bu dosyayı canlı önizlemeyle değiştirir.
- **Çok dillilik**: Qt'nin yerleşik çeviri sistemi (Qt Linguist ile düzenlenebilen, Weblate gibi ortak çeviri platformlarıyla uyumlu `.ts` dosyaları). Yeniden başlatmadan dil değişikliği.
- **Arapça (RTL)**: Qt tüm yerleşimi (menüler, tablolar, iletişim kutuları) otomatik olarak tersine çevirir ve Arap harflerinin birleşmesini yönetir.
- **Paketle gelen yazı tipleri**: Noto Sans (genişletilmiş Latin ve Kiril: ə, ğ, ı, ş, ң, ү, ө, қ…) ve Noto Sans Arabic, OFL lisansıyla. Windows'ta ve Fedora'da aynı görünüm, boş kutu yok.
- **Büyük hacimler**: Qt tabloları yalnızca görünen satırları çizer; bu yüzden düzenleyici 50.000 replikle bile akıcı kalır.
- **Fedora 44 varsayılan olarak yalnızca Wayland ile çalışır** (X11 varsayılan kurulumdan kaldırıldı). Qt 6 orada doğal olarak çalışır; simgenin dock'ta görünmesi için yalnızca doğru bağlanmış bir `.desktop` dosyası gerekir (4. adımda planlandı).
- Sürüm sonucu: PySide6 6.12 (Ekim 2026) Linux'ta glibc 2.34 veya daha yenisini gerektirir. **En düşük dağıtımlar: Ubuntu 22.04, Debian 12, Linux Mint 21, Fedora 35, Mageia 9.** Debian 11 ve Ubuntu 20.04 desteklenmeyecek.

Elenenler: Tkinter (RTL ve temalar çok sınırlı), wxPython (temalar sınırlı), Dear PyGui (RTL ve Arap harflerinin birleşmesi yok), Flet/Flutter (ek katman, daha ağır), QML/Qt Quick (görsel olarak daha modern, ama burada az kazanç için daha karmaşık).

#### Madde 5: GPG imzalı apt/dnf deposu

İlke (Firefox veya Chrome'daki gibi): apt ve dnf'nin baktığı "statik" bir depo, yani bir web sitesindeki basit dosyalar. Üst veriler bir RuneCast GPG anahtarıyla **imzalanır**; bu da her türlü güvenlik uyarısını önler.

Bir sürümün yayımlanması, tamamen otomatik:

1. GitHub'da bir sürüm etiketi oluşturursun (örneğin `v1.0.0`).
2. GitHub Actions .exe, .deb, .rpm ve AppImage dosyalarını üretir.
3. Dosyalar SHA-256 parmak izleri ve imzalarıyla GitHub Releases'te yayımlanır.
4. apt ve dnf depoları yeniden üretilir, imzalanır ve GitHub Pages'te yayımlanır.
5. .deb/.rpm kullanıcıları güncellemeyi alışık oldukları paket yöneticisiyle alır.

Ayrıntılar:

- Özel bir **GPG anahtarı** "RuneCast Repository", RSA 4096 bit (eski rpm sürümleri dahil her yerde kabul edilir), 3 yıl geçerli ve yenilenebilir. Onu Fedora'da kendin oluşturursun, ben adım adım yol gösteririm; bir iptal sertifikası ve çevrim dışı bir kopyayla (USB bellek). Otomatik imzalamak için GitHub'a şifreli bir "secret" olarak verilir.
- **apt** (Debian, Ubuntu, Mint): `apt-ftparchive` ile üretilen üst veriler, imzalı `InRelease` dosyası. Kullanıcı tarafında, `Signed-By` içeren modern biçimde bir `runecast.sources` dosyası (eskimiş `apt-key` değil).
- **dnf** (Fedora, Mageia): `createrepo_c` üst verileri, `repomd.xml` gibi **her .rpm de imzalı**. Kullanıcı tarafında `gpgcheck=1` ve `repo_gpgcheck=1` içeren bir `runecast.repo` dosyası. Fedora 44, depo ekleme komutu dnf4'ten farklı olan dnf5'i kullanır: install.sh ikisini de yönetecek.
- **openSUSE** dnf değil `zypper` kullanır: aynı rpm deposu, başka bir komut; install.sh tarafından yönetilir.
- **Barındırma: GitHub Pages**, ücretsiz. Sınırlar: en fazla 1 GB site ve ayda yaklaşık 100 GB trafik (esnek sınır). Depoda son 3 sürüm tutulur. RuneCast popüler olursa yalnızca adres değiştirilerek bir CDN'e (örneğin Cloudflare R2) geçilir; sana ait bir alan adı bu geçişi kolaylaştırır (isteğe bağlı).
- İncelenen alternatif: openSUSE Build Service (ücretsiz, her dağıtım için imzalar). Dağıtım başına "yerel" paketleme gerektirir; PySide6 ve CTranslate2 ile çok daha karmaşık. v1 için elendi.

#### Madde 6: Ren'Py çıkarma ve çeviri modülü

Temel fikir: **Ren'Py'ın resmî çeviri sistemini kullanmak.** Ren'Py, özgün betiklere dokunmadan `game/tl/<dil>/` içinde saklanan çevirileri yükleyebilir. İnsan çevirmenlerin kullandığı biçim budur ve oyun güncellemelerine dayanıklıdır.

İşlem zinciri:

1. **Oyunun algılanması**: `game/` klasörü, Ren'Py sürümü (6, 7 veya 8; son kararlı sürüm: 8.5.3), dahil edilen platformlar (Windows, Linux), `.rpa` arşivleri, `.rpy` kaynak betiklerinin veya yalnızca `.rpyc` derlenmiş betiklerinin varlığı, zaten var olan çeviriler.
2. **`.rpa` arşivlerinin** salt okunur olarak **okunması** (RPA-2.0, RPA-3.0 biçimleri ve yaygın çeşitleri), bir RuneCast çalışma alanına çıkarma, **asla oyunun içine değil**. Okuyucu RuneCast içinde yazılır ve dizini **güvenli** okur: bir arşivin dizini, dikkatsizce okunursa kötü amaçlı kod çalıştırabilecek bir Python "pickle"ıdır.
3. **Metinlerin çıkarılması**, üç stratejiyle:
   - **A (tercih edilen)**: resmî çeviri şablonunu **oyunun kendi Ren'Py motoruna** ürettirmek. Kimlikler o zaman, yalnızca `.rpyc` ile gelen oyunlar dahil, tam doğrudur ve motorun arayüz metinleri (Kaydet, Tercihler…) de dahildir.
   - **B (yedek)**: `.rpyc` dosyalarını unrpyc ile kaynak koda çevirmek ve çeviri bloklarını kendimiz üretmek.
   - **C (özel durum)**: Fedora'ya kopyalanmış, klasöründe Linux motoru olmayan bir Windows oyunu. Aynı sürümün resmî Ren'Py SDK'sı bir kez indirilir veya B stratejisi kullanılır.

   20. adım (deney), son modül yazılmadan **önce** A, B ve C'yi senin gerçek oyunlarında doğrulayacak.
4. **Tek iç model**: her metin bir "çeviri birimi" olur (kimlik, dosya, satır, karakter, tür: diyalog, menü, arayüz veya açıklama, kaynak metin, çeviri, durum). Üç çalışma modu, önbellek, sözlük ve daha sonra OCR ve eklentiler hep bu aynı nesneyi kullanır.
5. Motora göndermeden önce **etiketlerin ve değişkenlerin korunması**, ardından geri yükleme ve denetim. Korunanlar: Ren'Py etiketleri `{b}`, `{i}`, `{u}`, `{s}`, `{color=…}`, `{size=…}`, `{font=…}`, `{a=…}`, `{w}`, `{p}`, `{nw}`, `{fast}`, `{cps=…}`, `{image=…}`, `{rb}`/`{rt}`…; enterpolasyonlar `[ad]`, `[ad!t]`, `[nesne.özellik]`; kaçışlar `{{`, `[[`, `%%`, `\n`; Python biçimleri `%s`, `%(ad)s`, `{0}`. Geri yüklemesi başarısız olan her replik, yazılmak yerine "kontrol edilecek" olarak işaretlenir.
6. **Oyundaki yazı tipleri ve yazı yönü**: birçok oyun Kiril veya Arap harfi olmayan bir yazı tipi kullanır; bu da boş kareler verir. Dil etkinleştirme dosyası hedef dil için bir yedek yazı tipi (Noto) ekler ve Arapça için Ren'Py'ın sağdan sola modunu açar (oyunlarında doğrulanacak).
7. **Çıktı** (şartnamenin iki modu):
   - **Ayrı yama**: `tl/<dil>/`, küçük bir dil etkinleştirme dosyası ve bir BENİOKU içeren klasör veya zip. Onu `game/` içine kopyalamak yeterlidir.
   - **Doğrudan kurulum, kullanıcının seçimiyle** (18 Ekim kararın):
     - *Bir çeviri eklemek* (önerilen): aynı dosyalar, üzerine yazılacak her dosyanın **otomatik yedeği alındıktan sonra** oyuna yazılır; özgün betikler değiştirilmez. "Geri yükle", RuneCast'in eklediklerini kaldırır ve özgün dosyaları geri koyar.
     - *Özgün metinleri değiştirmek* (gelişmiş mod): metinler, tam bir yedekten sonra doğrudan oyunun betiklerinde değiştirilir. Daha risklidir, çünkü kaynak koda çevrilmiş bir betik her zaman aslına uygun değildir: RuneCast başlatmadan önce bunu açıkça söyler ve "Geri yükle" oyunu tam olarak önceki haline getirir.
8. **Yedekleme ve geri yükleme**: her yazmadan önce özgün dosyalar bir bildirimle (yol, boyut, SHA-256 parmak izi) RuneCast veri klasörüne kopyalanır. Kopya doğrulanır ve oyun ancak ondan sonra değiştirilir. Geri yükleme parmak izlerini yeniden denetler. Yedeklemeden önce disk alanı denetlenir.
9. **Sınırlar**: bazı oyunlar arşivlerini (kendi biçimleri) veya betik yükleyicilerini şifreler ya da değiştirir. RuneCast bozuk bir çeviri üretmek yerine bunları algılayıp açıkça söyleyecek.

Benzer araçlar var (örneğin RenLocalizer veya renpy-translator-gui). Yaklaşımlarına baktım ama RuneCast onların kodunu kullanmaz.

#### Madde 7: arayüzün Türk dillerinin tam listesi

| Dil | Kendi dilindeki adı | Kod | Önerilen yazı | Yön | Not |
|---|---|---|---|---|---|
| Türkçe | Türkçe | tr | Latin | soldan sağa | |
| Azerbaycanca | Azərbaycan dili | az | Latin | soldan sağa | Azerbaycan'ın Azerbaycancası; İran Azerbaycancası Arap alfabesiyle yazılır |
| Özbekçe | Oʻzbekcha | uz | Latin | soldan sağa | Resmî yazı; Kiril hâlâ çok yaygın |
| Kazakça | Қазақша | kk | **Kiril** | soldan sağa | Latin alfabesine geçiş duyuruldu, hâlâ takvimi yok (Eylül 2026). Latin çeşidi daha sonra eklenebilir |
| Türkmence | Türkmençe | tk | Latin | soldan sağa | |
| Kırgızca | Кыргызча | ky | Kiril | soldan sağa | |
| Tatarca | Татарча | tt | Kiril | soldan sağa | 18 Ekim'de eklendi |
| Uygurca | ئۇيغۇرچە | ug | Arap | **sağdan sola** | 18 Ekim'de eklendi; Arapçanın RTL desteğini yeniden kullanır |

Arayüz: **15 dil** (8 Türk dili, ayrıca Arapça, Fransızca, İngilizce, İspanyolca, Portekizce ve İtalyanca). İkisi sağdan sola yazılır: Arapça ve Uygurca.

Arayüzün ve yasal sayfaların çevirilerini tüm bu dillerde üretebilirim. Türkmence, Kırgızca, Kazakça, Özbekçe, Tatarca ve Uygurca için v1.0'dan önce **anadili konuşan birinin gözden geçirmesi** şiddetle önerilir. Weblate gibi bir platform (özgür projeler için ücretsiz) ardından topluluğun düzeltme yapmasını sağlayacak.

---

### 3. Gelişebilen mimari (2., 3. ve 4. aşamalar)

Kodun katmanlar halinde düzeni (`src/runecast/` içinde):

| Katman | İçerik | Qt'ye bağlı mı? |
|---|---|---|
| `core` | Çeviri birimleri, sözlükler, önbellek, etiket koruması, yedekler, yapılandırma | Hayır |
| `engines` | Çeviri motorları (yerel, Yandex, DeepL…) | Hayır |
| `formats` | Oyun okuyucuları ve yazıcıları. **Ren'Py ilk "biçimdir"** | Hayır |
| `platform` | Sistem klasörleri, güncellemeler, anahtarlık, ağ algılama | Hayır |
| `ui` | Pencereler, temalar, arayüz dilleri | Evet |

- **2. aşama (OCR ve bindirme)**: aynı çeviri birimlerini üreten ve kullanan bir "metin kaynağı" (ekran görüntüsü + OCR) ve bir "görüntü çıkışı" (bindirme veya yüzen pencere) eklenmesi. Şimdiden not edilen dikkat noktası: Wayland altında (Fedora 44) "her zaman üstte" pencereler ve ekran görüntüsü bilerek kısıtlanmıştır; sistem portalları kullanılmak zorunda kalınacak. v1'de yapılacak bir şey yok.
- **3. aşama (eklentiler)**: bir eklenti, Ren'Py modülüyle aynı sözleşmeye uyan yeni bir "biçimdir" (Unity, RPG Maker…). Ren'Py modülü, v1'den itibaren bir eklentiymiş gibi kurulur.
- **4. aşama (çevrim içi oyunlar)**: aynı mantık (kaynak = sohbet, görüntü = yüzen pencere).
- **Yardımcı programlar (14 Aralık 2026 kararın)**: RuneCast yardımcı programları da yerel olarak veya çevrim içi çevirecek: sıradan yazılımlar (menüler, düğmeler, iletiler) ve oyun çevresindeki araçlar (başlatıcılar, mod araçları, düzenleyiciler). Bu, numarası ve içeriği birlikte kararlaştırılacak, v1'den sonraki bir aşamada olacak; v1 Ren'Py'a odaklı kalır. Kod tarafında bunlar yeni "biçimlerdir" (örneğin `.po`, `.ts`/`.qm`, `.properties`, JSON dil dosyaları veya Windows `.exe` dosyalarının kaynakları: incelenecek yollar, hiçbir şey seçilmedi). Ren'Py modülüyle aynı sözleşmeyi kullanacaklar: v1'in onları ağırlamak için hiçbir şey değiştirmesi gerekmez.
  - Senin verdiğin örnek: Çince veya İngilizce gelen **Linux'taki WPS Office**, seçilen dilde görünebilmeli. WPS Office arayüz dillerini "mui" klasörlerinde saklar (dil paketleri zaten var, örneğin Arch Linux'ta Fransızca için): RuneCast istenen dili oraya ekleyebilir.
  - Dikkat noktaları: bir sistem klasörüne (`/opt`, `C:\Program Files`) kurulmuş bir yazılım, oraya yazmak için yönetici hakları ister; yazılımın bir güncellemesi eklenen çeviriyi silebilir (yeniden uygulanması gerekir); her değişiklikten önce otomatik yedekleme kuralı oyunlardaki gibi geçerlidir.
- Mantık (`core`, `engines`, `formats`) arayüze bağlı değildir: otomatik olarak test edilebilir ve komut satırında da kullanılabilir.

Verilerin konumu:

| Veriler | Windows | Linux | Taşınabilir mod |
|---|---|---|---|
| Yapılandırma, temalar, sözlükler, oyun profilleri | `%APPDATA%\RuneCast` | `~/.config/runecast` | `RuneCast-Portable\data\` |
| Modeller, önbellek, geçmiş, oyun yedekleri (büyük) | `%LOCALAPPDATA%\RuneCast` | `~/.local/share/runecast` | `RuneCast-Portable\data\` |

**18 Ekim kararı**: standarda göre ayırma (S11). Kullanıcı ayrıca **tüm veriler için kendi seçtiği bir klasör** seçebilir (Yardım → RuneCast klasörleri…). Değişiklikte RuneCast her şeyi kopyalar, kopyayı doğrular, sonra eski konumu silmeyi önerir; asla onayı olmadan değil.

Şartname `~/.config` diyor. Büyük dosyaları (birkaç yüz MB'lık modeller) `~/.local/share` içinde saklayan Linux standardını (XDG) izlemeyi öneriyorum (S11). Kurulum programları ve güncellemeler bu klasörlere **asla** dokunmaz. Her veri dosyası, kayıpsız taşınabilmesi için bir sürüm numarası taşır.

**Yerel mod, senin belirttiğin gibi**: ilk açılışta RuneCast internetle mi yoksa yerel olarak mı çeviri yapılacağını sorar (daha sonra Ayarlar'dan değiştirilebilir). Yerel modda **hiçbir cümle bir çeviri hizmetine gönderilmez**: her şey bilgisayarda çevrilir. İnternet geri kalanı için kullanılmaya devam eder: RuneCast güncellemeleri ve çeviri modellerinin indirilmesi. Çevrim içi modda RuneCast cümleleri seçilen motora (Yandex, Google…) gönderir.

---

### 4. Bağımlılıkların tam listesi

#### 4.1 Windows 10 bilgisayarına kurulacaklar (geliştirme)

| Araç | Kullanım | Hangi adımdan itibaren |
|---|---|---|
| Git for Windows | Kod geçmişi, GitHub'a gönderme | 1 |
| uv | Sisteme dokunmadan Python 3.13'ü ve tüm kitaplıkları kurar | 1 |
| Visual Studio Code (önerilen) | Kod düzenleyici | 1 |
| GitHub hesabı | Kodun barındırılması | 1 |
| Inno Setup 6 | Testlerin için RuneCast-Setup.exe üretimi (resmî sürümü GitHub üretir) | 36 |

Python'u elle kurmaya gerek yok: uv bununla ilgilenir.

#### 4.2 Fedora 44 bilgisayarına kurulacaklar (geliştirme)

| Paket(ler) | Kullanım | Hangi adımdan itibaren |
|---|---|---|
| `git`, `uv` | Windows'taki gibi (uv, Fedora 44 depolarındadır) | 1 |
| VS Code (Microsoft deposu) veya başka bir düzenleyici | Kod düzenleme | 1 |
| `xcb-util-cursor` | X11/XWayland modunda Qt 6'nın gerektirdiği kitaplık | 4 |
| `distrobox` ve/veya GNOME Boxes | .deb ve AppImage'ı başka bilgisayar olmadan Ubuntu, Mint veya Debian'da denemek | 39 |
| `dpkg` (isteğe bağlı) | .deb dosyalarını Fedora'dan incelemek | 39 |
| `gnupg2`, `rpm-sign`, `createrepo_c` | GPG anahtarı, imzalama ve deponun denenmesi | 43 |

Tam komutlar her adımda verilecek.

#### 4.3 Python kitaplıkları (RuneCast ile gelir: kullanıcının kuracağı bir şey yok)

| Kitaplık | Rol | Lisans | Adım |
|---|---|---|---|
| PySide6-Essentials | Qt 6 arayüzü (gereksiz modüller olmadan hafif sürüm) | LGPLv3 | 4 |
| PySide6-Addons (Qt WebEngine), **yalnızca gerekirse** | Ücretsiz Yandex parçacığı gerektirirse yerleşik tarayıcı | LGPLv3 | 16 |
| platformdirs | Sisteme göre doğru veri klasörleri | MIT | 6 |
| httpx | Ağ alışverişleri (çevrim içi motorlar, modeller, güncellemeler) | BSD | 13 |
| ctranslate2 | Yerel modellerin işlemcide çalıştırılması (int8) | MIT | 13 |
| sentencepiece | Modeller için metnin bölünmesi | Apache 2.0 | 13 |
| psutil | RAM ve işlemci ölçümü (model seçimi, çekirdek sayısı) | BSD | 13 |
| keyring | API anahtarlarının güvenli saklanması | MIT | 16 |
| unrpyc (kaynak koda kopyalanır, lisansı korunur) | `.rpyc` dosyalarının kaynak koda çevrilmesi (B stratejisi) | MIT, bütünleştirmede yeniden denetlenecek | 24 |
| cryptography | Güncellemelerin imzasının denetlenmesi | Apache 2.0 / BSD | 46 |
| packaging | Sürüm numaralarının karşılaştırılması | Apache 2.0 / BSD | 46 |

Python standart kitaplığı (zaten dahil): sqlite3 (önbellek, geçmiş), json, zipfile, zlib, hashlib, logging.

Geliştirme araçları (kullanıcılara gönderilmez): pytest ve pytest-qt (otomatik testler), ruff (kod kalitesi ve biçimlendirme), PyInstaller (çalıştırılabilir dosyaların üretimi), Qt çeviri araçları lupdate ve lrelease (PySide6 ile gelir).

Bu lisansların hepsi GPLv3 ile uyumludur.

#### 4.4 Üretim araçları (GitHub Actions tarafından otomatik çalıştırılır)

Inno Setup (Windows kurulum programı), PyInstaller, nfpm (.deb ve .rpm), yeni AppImage çalışma zamanıyla appimagetool, apt-ftparchive, createrepo_c, rpmsign, GnuPG. Linux sürümü, biraz eski dağıtımlarla da uyumlu kalmak için glibc 2.34–2.35'li bir kapsayıcıda üretilir.

#### 4.5 Son kullanıcının sahip olması gerekenler

| Platform | Ön koşullar |
|---|---|
| Windows 10 (22H2) veya 11, 64 bit | Hiçbir şey |
| Fedora, Mageia (.rpm) | Standart grafik kitaplıkları (Mesa/OpenGL, fontconfig, freetype, libxkbcommon, xcb-util-cursor, D-Bus). .rpm içinde kitaplık adıyla ("soname") bildirilir: dağıtımdaki paket adı ne olursa olsun dnf onları otomatik kurar |
| openSUSE (zypper ile .rpm) | Fedora gibi |
| Debian, Ubuntu, Mint (.deb) | `libgl1`, `libegl1`, `libfontconfig1`, `libfreetype6`, `libxkbcommon0`, `libxkbcommon-x11-0`, `libxcb-cursor0`, Qt'nin kullandığı `libxcb-*` kitaplıkları, `libdbus-1-3`. apt tarafından otomatik kurulur; kesin liste 39. adımda belirlenecek |
| AppImage (yeni herhangi bir x86_64 dağıtımı) | Hemen her yerde varsayılan olarak bulunan FUSE 3. Yeni AppImage çalışma zamanı artık libfuse2 gerektirmez; FUSE yoksa `--appimage-extract-and-run` ile başlatılabilir. install.sh denetler ve kurmayı önerir |
| Kaynak kod | Git ve uv (belgelenmiş yöntem, Windows'ta ve Linux'ta aynı) |
| Linux'ta isteğe bağlı | API anahtarları için bir anahtarlık (GNOME Keyring veya KWallet); yoksa uyarıyla yerel saklama |
| Donanım | 8 GB RAM, 64 bit işlemci, GPU yok. Disk: uygulama için yaklaşık 300 MB, artı seçilen modeller |

En düşük dağıtımlar: glibc 2.34 veya daha yenisi (bkz. madde 4).
İnternet yalnızca çevrim içi mod, model indirmeleri ve güncellemeler için gereklidir.

---

### 5. Geliştirme planı (51 adım)

**Her** adımda uygulanan kurallar:

- her seferinde tek bir adım;
- oluşturulan veya değiştirilen dosyaların tam kodunu, **Windows 10 ve Fedora 44** için test komutlarını, denetlenecek noktaların listesini ve yeni bağımlılıkları kullanım amaçlarıyla birlikte veririm;
- testi oyunun bir **kopyası** üzerinde yaparsın, asla tek kopyan üzerinde değil;
- onaylanan her adımda bir **git commit** oluşturulur;
- devam etmeden önce "OK adım X" demeni beklerim. *(Daha sonra senin kararınla değişti: adımları beklemeden art arda yapıyorum ve yalnızca sana ihtiyaç olduğunda duruyorum.)*

Son sütun, kontrol listenin (2. belge) bölümlerine gönderme yapar.

#### 1. kilometre taşı: başlangıç (1-5. adımlar)

| No | Adım | Neyi denetleyebileceksin | Kontrol listesi |
|---|---|---|---|
| 1 | İki bilgisayarı hazırla (Git, uv, Python 3.13, düzenleyici) ve herkese açık `davidharputoglu/RuneCast` deposunu oluştur (ana klasör: `C:\ai\RuneCast`) | İki bilgisayarda da `git --version` ve `uv run python --version` (3.13) yanıt veriyor; depo GitHub'da görünüyor | B |
| 2 | Proje iskeleti: GPLv3 LICENSE, klasör yapısını içeren README, yapılandırma, standart GPL başlığı, ilk otomatik test | İki bilgisayarda da `uv run pytest` başarılı; LICENSE GitHub'da görünüyor | B |
| 3 | Logo → simgeler: senin resmin **dokunulmadan**, altıgenin çevresinde kare olarak kesilip küçültülür. Windows .ico (16-256 px), Linux PNG (16-512 px), favicon | Simgeler 18 Ekim önizlemesiyle aynı | B |
| 4 | İlk pencere: simge, temel turkuaz tema, Yardım → Hakkında menüsü (emeği geçenler, e-posta, sürüm, GPLv3) | Windows 10 ve Fedora 44'te (Wayland) açılıyor; simge görev çubuğunda ve dock'ta | E |
| 5 | Her kod gönderiminde GitHub'da otomatik testler (Windows ve Linux) | GitHub'da yeşil onay işareti | A |

#### 2. kilometre taşı: uygulamanın temeli (6-10. adımlar)

| No | Adım | Neyi denetleyebileceksin | Kontrol listesi |
|---|---|---|---|
| 6 | Veri klasörleri, sürümlenmiş yapılandırma, taşınabilir mod, günlük | Dosyalar doğru yerlerde oluşturuluyor; taşınabilir modda her şey çalıştırılabilir dosyanın yanına yazılıyor | — |
| 7 | Arayüz dilleri: mekanizma, Fransızca, İngilizce, deneme Arapça (RTL), Noto yazı tipleri | Yeniden başlatmadan FR/EN geçişi; Arapça ayna görüntüsü gibi gösteriliyor | E |
| 8 | 4 yerleşik tema, varsayılan Turkuaz | İlk açılışta Turkuaz; Siyah, Koyu, Açık temalara geçiş | E |
| 9 | Özel tema düzenleyicisi: oluştur, kaydet, yeniden yükle, içe aktar, dışa aktar | Özel tema yeniden başlatmadan sonra korunuyor | E |
| 10 | Tam ana pencere: gerçek menüler ve Ayarlar kutusu; görünen her öğe çalışıyor | Göstermelik düğme veya menü yok | E |

#### 3. kilometre taşı: çeviri (11-19. adımlar)

| No | Adım | Neyi denetleyebileceksin | Kontrol listesi |
|---|---|---|---|
| 11 | Ren'Py etiketlerinin ve değişkenlerinin korunması (maskeleme, geri yükleme, denetim), yaklaşık yüz test durumuyla | Testler başarılı; komut satırı gösterimi | D |
| 12 | Çeviri önbelleği ve geçmişi (SQLite) | Aynı cümle yeniden çevrilmiyor (günlükte görünür) | D |
| 13 | Yerel motor: CTranslate2 ile Argos modelleri, model yöneticisi (katalog, indirme, SHA-256, silme, çevrim dışı paket) | Wi-Fi kapalıyken İngilizce → Fransızca çeviri | D |
| 14 | İki bilgisayarında hız testi: hız ve RAM; varsayılan ayarlar (çekirdekler, grup boyutu) | Ölçülen rakamlar; sabit RAM | D |
| 15 | *(S6 = evet ise)* NLLB-200 genişletilmiş model, lisans kabulüyle | Yerel olarak İngilizce → Kazakça çeviri | D |
| 16 | Çevrim içi motorlar: ücretsiz Yandex (parçacık) ve anahtarlı Yandex, ücretsiz Google, DeepL, LibreTranslate, Google Cloud, Microsoft; ayarlanabilir sıra; anahtarlar anahtarlıkta; "Dene" düğmesi; ücretli motorlar için maliyet tahmini | Ücretsiz Yandex ve Google'ın ve en az bir anahtarlı motorun gerçek denemesi | D |
| 17 | Otomatik yedeğe geçiş (sonraki motor, sonra yerel) ve yerel mod | Çeviri ortasında Wi-Fi kesildi: yerel olarak devam ediyor. Yerel modda bir çeviri hizmetine bağlantı yok (interneti yalnızca güncellemeler ve modeller kullanır) | D |
| 18 | Oyun başına sözlükler: düzenlenebilir tablo, CSV içe/dışa aktarma, zorunlu uygulama ve denetim raporu | Dayatılan bir terim her yerde aynı | D |
| 19 | İlk açılış sihirbazı (dil, tema, çevrim içi veya yerel, model) | Boş bir profilde görünüyor; seçimler Ayarlar'da değiştirilebilir kalıyor | E |

#### 4. kilometre taşı: Ren'Py çekirdeği (20-27. adımlar)

| No | Adım | Neyi denetleyebileceksin | Kontrol listesi |
|---|---|---|---|
| 20 | Arayüz olmadan test oyunların üzerinde deney: sürümler, arşivler, yalnızca `.rpyc` içeren oyunlar, oyunun motoruyla üretim. Rapor ve A, B, C stratejileri arasında son seçim | Rapor birlikte okunur | C |
| 21 | Bir oyunun algılanması ve çözümlenmesi, profilinin oluşturulması | İki bilgisayarda da oyunların hakkında doğru bilgiler | C |
| 22 | Her yazmadan önce yedekleme ve geri yükleme (SHA-256 bildirimi) | Değişiklik, sonra geri yükleme: parmak izleri özgün dosyayla aynı | C |
| 23 | `.rpa` arşivlerinin okunması (salt okunur) | Fedora'da bir oyunda ve Windows'ta bir oyunda başarılı çıkarma | C |
| 24 | Metinlerin çıkarılması: diyaloglar, menüler, arayüz, motor metinleri | Tutarlı sayılar ve örnekler; menüler doğru algılanıyor | C |
| 25 | `tl/<dil>` yazımı, dilin etkinleştirilmesi, yazı tipleri ve RTL; doğrudan kurulum ve kaldırma | Oyun iki bilgisayarda da çevrilmiş olarak açılıyor; geri yükleme çalışıyor | C |
| 26 | "Ayrı yama" dışa aktarımı (zip + BENİOKU) | Temiz bir kopyaya elle kurulan yama çalışıyor | C |
| 27 | Gelişmiş mod: oyunun betiklerindeki özgün metinlerin değiştirilmesi (tam yedekten sonra) | Oyun çevrildi, sonra geri yükleme özgün dosyayla aynı | C |

#### 5. kilometre taşı: çalışma modları (28-32. adımlar)

| No | Adım | Neyi denetleyebileceksin | Kontrol listesi |
|---|---|---|---|
| 28 | Oyun kitaplığı (oyun başına bir profil) | Bir oyun ekle, kaldır ve yeniden aç | C |
| 29 | 1. mod: önizlemeli yerleşik düzenleyici, sonra uygulama | Düzeltilen bir replik oyunda düzeltilmiş görünüyor | C |
| 30 | 2. mod: tamamen otomatik çeviri (ilerleme, duraklatma, devam etme, iptal, kalan süre) | Tam oyun çevrildi; arayüz asla donmadı; sabit RAM | C, D |
| 31 | 3. mod: var olan çevirilerin (başka araçlarla yapılanlar dahil) sonradan düzenlenmesi | Yeniden aç, değiştir, yeniden uygula | C |
| 32 | Yapılandırmaların, sözlüklerin ve profillerin dışa ve içe aktarılması | Windows'ta dışa aktar, sonra Fedora'da içe aktar | H |

#### 6. kilometre taşı: diller ve yasal sayfalar (33. ve 34. adımlar)

| No | Adım | Neyi denetleyebileceksin | Kontrol listesi |
|---|---|---|---|
| 33 | Arayüzün 15 dile tam çevirisi | Tüm diller geçiş yapıyor; Arapçada kesik veya ters metin yok | E |
| 34 | Uyarı, Hakkında, Lisans, Emeği Geçenler sayfaları tüm dillerde. Lisans için: çevrilmiş özet + GPLv3'ün resmî İngilizce metni (hukuken geçerli tek sürüm) | Sayfalar her dilde mevcut; emeği geçenler ve e-posta görünüyor | E |

#### 7. kilometre taşı: Windows paketleri (35-37. adımlar)

> **16 Aralık 2026'da öne alındı (senin isteğin):** 0.1.18 sürümünden beri bir deneme sürümü ("dev") var: Windows kurulum programı (36. adım, temel sürüm), `.deb` ve `.rpm` (38. ve 39. adımlar, temel sürüm); GitHub tarafından üretilir, kurulur, test edilir ve her gönderimde Releases bölümünde yayımlanır (42. adımın bir parçası). 35-42. adımlar onu tamamlamak için planda kalır: taşınabilir sürüm, AppImage, ARM, imzalar, güncelleme depoları, yerleşik güncelleme.

| No | Adım | Neyi denetleyebileceksin | Kontrol listesi |
|---|---|---|---|
| 35 | Windows çalıştırılabilir dosyası (PyInstaller, klasör biçimi) | Python'suz bir Windows 10'da (sanal makine veya Windows Korumalı Alanı) açılıyor | F |
| 36 | RuneCast-Setup.exe (Inno Setup): yönetici hakları olmadan kullanıcı için kurulum, kısayollar, verilerini koruyan kaldırma | Kur, başlat, kaldır: veriler sağlam kalıyor | F |
| 37 | RuneCast-Portable.exe | Kurulum olmadan bir USB bellekten çalışıyor, veriler yanında | F |

#### 8. kilometre taşı: Linux paketleri (38-41. adımlar)

| No | Adım | Neyi denetleyebileceksin | Kontrol listesi |
|---|---|---|---|
| 38 | Linux çalıştırılabilir dosyası ve .rpm paketi | Dosyanın Fedora 44'te dnf ile kurulması; menü girişi ve simge | F |
| 39 | .deb paketi | Mint veya Ubuntu'da apt ile kurulum (sanal makine veya distrobox) | F |
| 40 | AppImage | Fedora 44'te ve en az bir başka dağıtımda açılıyor | F |
| 41 | *(S8 = evet ise)* ARM64 paketleri | GitHub tarafından üretilir (bilgisayarlarında test edilemez) | F |

#### 9. kilometre taşı: yayın ve güncellemeler (42-48. adımlar)

| No | Adım | Neyi denetleyebileceksin | Kontrol listesi |
|---|---|---|---|
| 42 | Otomatik yayın: bir sürüm etiketi tüm dosyaları, parmak izlerini ve imzaları GitHub Releases'te üretir | Tüm dosyalarıyla yayımlanmış deneme sürümü | G |
| 43 | GPG anahtarı (sen oluşturursun, ben yol gösteririm) ve GitHub Pages'te apt ve dnf depoları | Depo Fedora'ya eklendikten sonra uyarısız `dnf install runecast`; Mint'te (sanal makine) apt ile aynısı | G |
| 44 | Sistem güncellemeleri: sahte bir 1.0.1 sürümünün yayımlanması | `dnf upgrade` ve `apt upgrade` onu alıyor | G |
| 45 | install.sh: dağıtımın, mimarinin ve eksik bağımlılıkların algılanması; biçim seçimi; deponun eklenmesi | Denenen durumlar: Fedora, Mint, bilinmeyen dağıtım, ARM | F |
| 46 | Windows yerleşik güncellemesi (Setup ve taşınabilir): arka planda indirme, imza denetimi, sessiz kurulum | Müdahale olmadan 1.0'dan deneme 1.1'e geçiş (yönetici hakları gerekirse basit bir onay) | G |
| 47 | AppImage yerleşik güncellemesi | Aynı test | G |
| 48 | Güncellemeden sonra verilerin korunması (geçişler) | Temalar, sözlükler ve profiller sağlam | G |

#### 10. kilometre taşı: son aşama (49-51. adımlar)

| No | Adım | Neyi denetleyebileceksin | Kontrol listesi |
|---|---|---|---|
| 49 | *(isteğe bağlı, paralel olarak)* Windows çalıştırılabilir dosyasını imzalamak için SignPath başvurusu | Artık "bilinmeyen yayımcı" SmartScreen uyarısı yok | H |
| 50 | Belgeler: tam README, kullanıcı kılavuzu (EN/FR/TR), katkı kılavuzu, kaynaktan kurulum | "Kaynaktan" yöntemi iki bilgisayarda da denendi | H |
| 51 | Son v1.0 kabulü: baştan sona test, RAM, temiz konsol, otomatik denetlenen GPL başlıkları, geri yükleme; v1.0.0'ın yayımlanması | H bölümünün tüm kutuları işaretli | H |

---

### 6. Sorular

#### 18 Ekim'de karara bağlananlar

| S | Konu | Yanıtın |
|---|---|---|
| S1 | Çevrim içi motorlar | Hepsi: ücretsiz Yandex (parçacıkla deneme) ve anahtarlı Yandex, ücretsiz Google ve anahtarlı motorlar. Önce Yandex |
| S2 | Oyuna doğrudan kurulum | İki yol da, kullanıcının seçimiyle; özgün metinlerin değiştirilmesi "gelişmiş" olarak işaretlenir |
| S3 | Türk dilleri | 8'i de: Türkçe, Azerbaycanca, Özbekçe, Kazakça, Türkmence, Kırgızca, Tatarca, Uygurca |
| S5 | Yerel mod | Yerel = internet üzerinden çeviri yok; güncellemeler ve modeller interneti kullanabilir |
| S9 | GitHub | Herkese açık `davidharputoglu/RuneCast` deposu, ana klasör `C:\ai\RuneCast` |
| S10 | Simge | Dokunulmamış resmin: altıgenin çevresinde kare kesim, sonra standart boyutlara küçültme |
| S11 | Veri klasörleri | Her sistemin standardına göre ayırma, ayrıca kullanıcının tek bir klasör seçebilmesi (doğrulanmış kopya, eskisi yalnızca onayla silinir) |

S5'e verdiğin yanıt üzerine **kontrol listenin (D bölümü) düzeltilmesi**: "Yerel modda: dışarı giden ağ bağlantısı yok" kutusu "Yerel modda: bir çeviri hizmetine hiçbir cümle gönderilmez" olur.

#### Daha sonra, adıma gelindiğinde tek tek sorulacaklar

| S | Soru (açıkça) | Önerim | Adım |
|---|---|---|---|
| S6 | NLLB-200 modeli (ticari olmayan lisans), Kazakça, Özbekçe ve Türkmence için yerel olarak isteğe bağlı indirme olarak sunulsun mu? | Evet, bir kabul ekranıyla | 15 |
| S12 | Testler için hangi Ren'Py oyunları kullanılsın? | 2 veya 3 oyun: bir eski, bir yeni (Doki Doki Literature Club Steam'de ücretsiz) | 20 |
| S4 | Portekiz Portekizcesi mi Brezilya Portekizcesi mi? İspanya İspanyolcası mı Latin Amerika İspanyolcası mı? | Brezilya; İspanya | 33 |
| S7 | Windows taşınabilir sürümü: bir klasöre yalnızca bir kez mi açılsın (hızlı), her açılışta mı (yavaş)? | Yalnızca bir kez | 37 |
| S8 | ARM işlemcili Linux: özel paketler mi, kaynaktan kurulum mu? | v1'de kaynaktan | 41 |

**Yanıtların (Ekim 2026 sonu):** S6 evet, lisans kabulüyle; S4 Portekiz Portekizcesi ve İspanya İspanyolcası; S7 ve S8 önerildiği gibi (yalnızca bir kez açılır; v1'de ARM kaynaktan). S12 hâlâ açık: 20. adım için test oyunları `C:\ai\RuneCast\jeux-test\` klasöründe bekleniyor.

---

### 7. Kaynaklar (18 Ekim 2026'da bakıldı)

Kaynakların (bağlantıların) listesi üç dil için ortaktır: bu belgenin sonuna bakın.

---

## Sources / Sources / Kaynaklar

Consulted on 18 October 2026 / Consultées le 18 octobre 2026 / 18 Ekim 2026'da bakıldı.

- Yandex Translate, tarifs : https://aistudio.yandex.ru/en/docs/ai-studio/pricing
- Yandex Translate, référence de l'API v2 : https://aistudio.yandex.ru/en/docs/translate/api-ref/Translation/translate
- Yandex Cloud pour les clients internationaux : https://cloud.yandex.ru/promo/for-international-companies/
- Arrêt des clés gratuites de l'ancienne API Yandex (Habr Q&A) : https://qna.habr.com/q/876847
- Meduza, frappes sur les centres de données de Yandex (15 oct. 2026) : https://meduza.io/en/feature/2026/10/15/ukrainian-strikes-on-yandex-s-data-centers-could-set-back-russia-s-ai-development-by-years-never-a-rival-to-the-u-s-or-china-in-ai-russia-may-now-fall-behind-kazakhstan-too
- Index des modèles Argos : https://raw.githubusercontent.com/argosopentech/argospm-index/main/index.json
- Argos Translate : https://github.com/argosopentech/argos-translate
- Argos Translate 1.10 (Stanza toujours présent) : https://community.libretranslate.com/t/argos-translate-1-10/1977
- NLLB-200 distillé 600M, fiche et licence : https://huggingface.co/facebook/nllb-200-distilled-600M/blob/main/README.md
- OPUS-MT anglais → langues turciques : https://huggingface.co/Helsinki-NLP/opus-mt-en-trk
- CTranslate2 (versions et paquets) : https://simple-repository.app.cern.ch/project/ctranslate2
- PySide6 (versions, glibc requise) : https://simple-repository.app.cern.ch/project/pyside6
- Fedora 44 (Python 3.14, GNOME 50, Wayland par défaut) : https://fale.io/blog/2026/04/30/fedora-44-released
- uv dans Fedora 44 : https://linuxsecurity.com/advisories/fedora/fedora-44-uv-2026-407b957a3b
- Ren'Py (dernière version stable) : https://en.wikipedia.org/wiki/Ren%27Py
- unrpyc : https://gittrend.io/repo/CensoredUsername/unrpyc
- Nouveau runtime AppImage et libfuse : https://lists.cinelerra-gg.org/pipermail/cin/2024-October/008890.html
- Limites de GitHub Pages : https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
- Dépôts apt et dnf sur GitHub Pages (retour d'expérience) : https://blog.thestateofme.com/2026/02/27/publishing-apt-and-yum-dnf-repos-on-github-pages/
- SignPath, signature de code gratuite pour l'open source : https://about.signpath.io/product/open-source
- Kazakh, transition vers l'alphabet latin : https://hronika.kz/?p=18619
- Outils existants : https://github.com/AnwarAllal23/renpy-translator-gui et https://lordofturk.itch.io/renlocalizer/devlog
- LocoAI (traduction gratuite Yandex par widget, WordPress) : https://wordpress.org/plugins/automatic-translator-addon-for-loco-translate/
- Translumo, passage de Yandex à l'API officielle (captcha) : https://github.com/ramjke/Translumo/releases
