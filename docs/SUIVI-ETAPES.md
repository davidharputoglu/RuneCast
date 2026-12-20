# Step tracking / Suivi des étapes / Adımların takibi

<p align="center">
  <a href="#-english">🇬🇧 English</a> · <a href="#-français">🇫🇷 Français</a> · <a href="#-türkçe">🇹🇷 Türkçe</a>
</p>

---

## 🇬🇧 English

This file shows, for each step of the [plan](PLAN-V1.md), whether GitHub's automatic tests passed, and whether you tested it yourself on your two PCs.

Legend: ✅ validated · ⏳ test to do · 🔄 in progress

Since 31 October 2026, at your request, I chain the steps without waiting for your "OK" between each one, and I send them to GitHub myself. I stop when I need you (next stop: step 20, test games). To get the new steps on your PC: `cd C:\ai\RuneCast` then `git pull`.

| Step | Description | Version | GitHub tests | Your Windows 10 test | Your Fedora 44 test | Commit |
|---|---|---|---|---|---|---|
| 1 | Workstation (Git, uv, Python 3.13) and GitHub repository | — | ✅ | ✅ 18/10/2026 | ⏳ | `3dab253` |
| 2 | Project skeleton: LICENSE, README, configuration, first tests | 0.1.0.dev0 | ✅ | ✅ 18/10/2026 | ⏳ | `7d73420` |
| 3 | Icons (Windows, Linux, favicon) from the logo; move to 0.1.0 | 0.1.0 | ✅ | ✅ 18/10/2026 | ⏳ | `a6d820e` |
| 4 | First window: icon, Turquoise theme, menus, "About" | 0.1.1 | ✅ | ✅ 18/10/2026 | ⏳ | `b581711` |
| 5 | Automatic tests on GitHub (Windows, Ubuntu, Fedora 44) — end of milestone 1 | 0.1.2 | ✅ | ✅ 18/10/2026 | ⏳ | `e906322` |
| 6 | Data folders, custom folder, portable mode, settings, log | 0.1.3 | ✅ | ✅ 18/10/2026 | ⏳ | `10f6316` |
| 7 | Interface languages (FR, EN, AR right-to-left), Noto fonts | 0.1.4 | ✅ | ✅ 18/10/2026 | ⏳ | `a5bbca3` |
| 8 | 4 built-in themes (Turquoise, Black, Dark, Light) | 0.1.5 | ✅ | ✅ 18/10/2026 | ⏳ | `2535bba` |
| 9 | Custom theme editor (create, save, import, export, delete); readable check boxes | 0.1.6 | ✅ | ⏳ | ⏳ | `3428597` |
| 10 | Full main window (Settings, full screen, log, report a problem); "Settings" window | 0.1.7 | ✅ | ⏳ | ⏳ | `b97c466` |
| 11 | Protection of Ren'Py tags and variables (masking, restoration, check), about 190 test cases; `runecast --protect` demonstration | 0.1.8 | ✅ | ⏳ | ⏳ | `63e18cb` |
| 12 | Translation cache and history (SQLite); "Translation cache" page in the Settings | 0.1.9 | ✅ | ⏳ | ⏳ | `27011fd` |
| 13 | Local engine (Argos models with CTranslate2) and model manager: checked catalogue, download with resume, SHA-256 fingerprints, deletion, offline pack, "Try" | 0.1.10 | ✅ | ⏳ | ⏳ | `24ec9ff` |
| 14 | Speed and memory benchmark (`runecast --benchmark`, "Measure the speed…" button); Performance settings | 0.1.11 | ✅ | ⏳ | ⏳ | `ac425c7`, `f8d9f7e` |
| 15 | NLLB-200 extended model (Kazakh, Uzbek, Turkmen, Tatar, Uyghur locally), after accepting its license | 0.1.12 | ✅ | ⏳ | ⏳ | `7c53000`, `d1388fe` |
| 16 | Online engines (Yandex free and with key, Google free, DeepL, Google Cloud, Microsoft, LibreTranslate), adjustable order, keys in the keyring, "Test" button, indicative prices | 0.1.13 | ✅ | ⏳ | ⏳ | `766a4b3`, `ae0af92` |
| 17 | Automatic fallback (next engine, then local, by chunks) and locked 100 % local mode; "Translation" page with a test | 0.1.14 | ✅ | ⏳ | ⏳ | `84713a6` |
| 18 | Per-game glossaries: editable table, CSV import/export, forced application, control report; Tools menu | 0.1.15 | ✅ | ⏳ | ⏳ | `eb0ebcb` |
| Fix | Yandex free: new method (Yandex Browser's translation service), the widget kept second | 0.1.16 | ✅ | ⏳ | ⏳ | `b5584c7` |
| 19 | First-launch wizard: language, theme, online or local mode, advised model, summary | 0.1.17 | ✅ | ⏳ | ⏳ | `732b5cf` |
| Brought forward | "dev" test build: Windows installer, .deb and .rpm built, installed and tested by GitHub, published in Releases (brings forward part of steps 35 to 42) | 0.1.18 | ✅ | ⏳ | ⏳ | `b36a7cf`, `397a733` |
| Fix | Comments, documents and public texts in English, French, then Turkish | 0.1.19 | ✅ | ⏳ | ⏳ | `d4efb1d`, `e6fef1c`, `cf3ca80`, `086a336` |

Version numbers: the first two numbers ("0.1") are decided by David; the last one goes up at each validated step or fix. Steps 5 to 8 had been numbered 0.2.x by mistake and were corrected (see CHANGELOG.md).

The next steps will be added as they come.

Since step 5, GitHub also tests every push automatically on Fedora 44 (without a screen). The manual tests below are still useful to check the real display: window, icon in the dock, menus.

### Fedora tests to catch up

When your Fedora 44 PC is available, open the Terminal and type:

```bash
sudo dnf install git uv python3.13
mkdir -p ~/ai
cd ~/ai
git clone https://github.com/davidharputoglu/RuneCast.git
cd RuneCast
git --version
uv --version
uv run python --version
uv run pytest
uv run runecast --version
xdg-open assets/icons/png/runecast-256.png
uv run python tools/install_desktop_entry.py
uv run runecast --paths
uv run runecast
```

Before the first `uv run runecast` command, if Qt complains about "xcb-cursor", also install: `sudo dnf install xcb-util-cursor`.

If the `~/ai/RuneCast` folder already exists, replace the `mkdir`, `cd ~/ai` and `git clone` lines with:

```bash
cd ~/ai/RuneCast
git pull
```

Expected result:

- **Step 1**: `uv run python --version` shows Python 3.13.x.
- **Step 2**: `uv run runecast --version` shows "Created by HARPUTOGLU David, assisted by AI".
- **Step 3**: `xdg-open` opens the 256 px icon, identical to the Windows one.
- **Every step**: `uv run pytest` ends with "passed", without "failed".
- **Version 0.1.19**: open any file of `src/runecast` on GitHub: every comment is in English, then French, then Turkish. `README.md`, `docs/PLAN-V1.md`, `docs/SUIVI-ETAPES.md` and `CHANGELOG.md` start with links to their three languages.
- **Test build (0.1.18)**: on the project's GitHub page, Releases → "dev". Windows: download `RuneCast-…-Setup.exe` and open it (if Windows shows "Windows protected your PC": More info → Run anyway). RuneCast appears in the Start menu; Help → About shows "0.1.18 (dev N)". Fedora: download the `.rpm`, then `sudo dnf install ./runecast-…x86_64.rpm` in the download folder; RuneCast appears in the applications, with its icon. The settings you already made from the source code are reused. Later, install the next version over it: the "dev" number changes, your settings stay. Uninstall: Settings → Apps (Windows), `sudo dnf remove runecast` (Fedora).
- **Step 19**: Help → First-launch wizard… Page 1, choose "English": the wizard switches to English at once (and so does the window behind it). Go back to "Français". Page 2, click each theme: the colours change at once. Page 3, choose "100 % local". Page 4, the proposed language is French: if the English → Français model is not installed yet, "Download now" downloads it (also try "Cancel" during the download). Then choose "Қазақ тілі": NLLB-200 is advised, and its license is shown before any download. Page 5, the summary shows the mode and whether the model is installed; "Finish", then File → Settings… → Translation: the "100 % local" mode is checked. Put "Online" back if you prefer. To see the wizard open by itself as for a new user, a blank profile would be needed: no need to delete your settings, the Help menu is enough.
- **Step 18**: Tools → Glossaries… → "New…" (name: "Test"), languages English → Français. "Add a term": Tom → Thomas, then "Save". In "Check", write several sentences with Tom ("Tom opens the door.", "Where is Tom?", "I told Tom about it."), then "Translate and check": "Thomas" appears identical in each translation, and the report says "every imposed term is respected". Also try "Export to CSV…" then open the file in Excel or LibreOffice.
- **Step 17**: Settings → Translation. (1) "Online" mode: click "Sample" (128 lines), then "Translate", and **cut the Wi-Fi while the bar moves**: the "Engine" column goes from "Google" to "Local (Argos)" (English → Français must have been installed in step 13), and the summary says "Google set aside (no internet connection)". (2) "100 % local" mode, Wi-Fi on: "Translate"; every line says "Local". To check that no connection is made: on Windows, open the Resource Monitor (Windows key, type `resmon`), Network tab, and watch "python.exe" during the test; on Fedora, type `ss -tp | grep python` in a terminal during the test: no connection must appear.
- **Step 16**: Settings → Online engines. Choose "Google (free, unofficial)" then "Test": "It works: "Bonjour, comment vas-tu aujourd'hui ?"". Do the same with "Yandex (free, unofficial)" **from home**: on GitHub's servers, Yandex answered "limit reached" (see below); tell me what you get. If you have a key (DeepL Free for example), check the engine, paste the key, "Test", then "OK": the key goes into the Windows or Fedora keyring, not into a file.
- **Step 15**: Settings → Translation models → "NLLB-200 extended model" → "Download…". The license window opens: the "Accept and download" button stays greyed out until the box is checked. Check it, download (about 600 MB), then in "Try" choose English → Қазақ тілі, write "Hello, how are you today?" and click "Translate": "Сәлем, бүгін қалайсыз?" is shown (Wi-Fi off if you like).
- **Step 14**: after installing "English → Français" (step 13), type `uv run runecast --benchmark en fr`. The speed table is shown, then "Recommended" and "Memory stable: yes". The report is saved in the log folder: send it to me so that I tune the default values on your real PCs. Same thing in Settings → Translation models → Performance → "Measure the speed…".
- **Step 13**: File → Settings… → Translation models. Type "Français" in the search, choose "English → Français", click "Download and install" (about 107 MB, the progress bar moves). Then **cut the Wi-Fi**, write "Hello, how are you?" in "Try", click "Translate": the French translation is shown. Turn the Wi-Fi back on.
- **Step 12**: File → Settings… → Translation cache: the page shows "Sentences in memory: 0" (the cache fills up with the first translations, from step 13 on). The test "an identical sentence is not translated again" is done automatically by `uv run pytest`.
- **Step 11**: `uv run runecast --protect "{b}Bonjour{/b} [player] !"` shows `[0]Bonjour[1] [2] !`, the list of protected items and "Round-trip check: OK".
- **Step 10**: File → Settings… (or Ctrl+comma) opens the "Settings" window; changing the theme then "Apply" changes it at once; "Cancel" changes nothing; View → Full screen (F11); Help → Open the log folder opens the folder; Help → Report a problem… opens the GitHub page.
- **Step 9**: View → Theme → Manage themes… → Duplicate, change a colour, Save, Use this theme; after closing and restarting `uv run runecast`, the custom theme is still applied.
- **Step 8**: View → Theme → Black, Dark, Light then Turquoise: the colours change at once.
- **Step 7**: View → Interface language → English then العربية: the interface changes at once, and goes right-to-left in Arabic.
- **Step 6**: `uv run runecast --paths` shows `~/.config/runecast`, `~/.local/share/runecast`, `~/.cache/runecast` and `~/.local/state/runecast/log`; Help → RuneCast folders… shows the same folders.
- **Step 4**: `uv run runecast --version` shows the current version; `uv run runecast` opens the turquoise window with your icon in the dock; the File → Quit and Help → About menus work.

### Benchmark measures (step 14)

| Machine | Physical cores | Setting | Sentences per second (English → French) | Peak memory | Memory stable |
|---|---|---|---|---|---|
| GitHub (Ubuntu, 31/10/2026) | 2 | 1 core, fast | 44.9 | 192 MB | yes |
| GitHub | 2 | 1 core, balanced | 29.8 | 217 MB | yes |
| GitHub | 2 | 2 cores, fast | 84.1 | 311 MB | yes |
| GitHub | 2 | **2 cores, balanced (recommended)** | **53.2** | **372 MB** | yes (+0 MB over 3 rounds) |
| GitHub | 2 | 2 cores, accurate | 30.9 | 421 MB | yes |
| Your Windows 10 PC | ⏳ | | | | |
| Your Fedora 44 PC | ⏳ | | | | |

Default settings kept: "balanced" translation (width 2), automatic cores (half the logical cores, between 1 and 4), batches of 32 sentences. RuneCast's memory with one model loaded: less than 400 MB, very far from 8 GB.

### Real test of the free engines (step 16)

Done by GitHub on 31/10/2026 ("Online engines" check): two sentences, one with tags and variables, into French, Turkish, Kazakh and Arabic.

| Engine | Result |
|---|---|
| Google free | ✅ Works. Tags and variables intact: "{b}Bienvenue{/b}, [player] ! Vous avez %d pièces.", "{b}Hoş geldiniz{/b}, [player]! %d jetonunuz var.", "{b}Қош келдіңіз{/b}, [player]! Сізде %d тиын бар." |
| Yandex free, old method (LocoAI's widget) | ❌ "429: limit reached" from the first request (31/10/2026). Same problem reported in 2026 by other software. Kept as a second resort |
| Yandex free, new method (Yandex Browser's service, version 0.1.16) | ✅ Works (31/10/2026, 119 languages). Tags and variables intact: "{b}Accueil{/b}, [player]! Vous avez %d pièces de monnaie.", "{b}Hoş geldiniz{/b}, [player]! %d jetonunuz var.", "{b}Қош келдіңіз{/b}, [player]! Сізде %d монеталар бар.", "{b}Добро пожаловать{/b}, [player]! У вас %d монет." |

---

## 🇫🇷 Français

Ce fichier indique, pour chaque étape du [plan](PLAN-V1.md), si les tests automatiques de GitHub sont passés, et si tu l'as testée toi-même sur tes deux PC.

Légende : ✅ validée · ⏳ test à faire · 🔄 en cours

Depuis le 31 octobre 2026, à ta demande, j'enchaîne les étapes sans attendre ton « OK » entre chacune, et je les envoie moi-même sur GitHub. Je m'arrête quand j'ai besoin de toi (prochain arrêt : étape 20, jeux de test). Pour récupérer les nouvelles étapes sur ton PC : `cd C:\ai\RuneCast` puis `git pull`.

| Étape | Description | Version | Tests GitHub | Ton test Windows 10 | Ton test Fedora 44 | Commit |
|---|---|---|---|---|---|---|
| 1 | Poste de travail (Git, uv, Python 3.13) et dépôt GitHub | — | ✅ | ✅ 18/10/2026 | ⏳ | `3dab253` |
| 2 | Squelette du projet : LICENSE, README, configuration, premiers tests | 0.1.0.dev0 | ✅ | ✅ 18/10/2026 | ⏳ | `7d73420` |
| 3 | Icônes (Windows, Linux, favicon) à partir du logo ; passage en 0.1.0 | 0.1.0 | ✅ | ✅ 18/10/2026 | ⏳ | `a6d820e` |
| 4 | Première fenêtre : icône, thème Turquoise, menus, « À propos » | 0.1.1 | ✅ | ✅ 18/10/2026 | ⏳ | `b581711` |
| 5 | Tests automatiques sur GitHub (Windows, Ubuntu, Fedora 44) — fin du jalon 1 | 0.1.2 | ✅ | ✅ 18/10/2026 | ⏳ | `e906322` |
| 6 | Dossiers de données, dossier personnalisé, mode portable, réglages, journal | 0.1.3 | ✅ | ✅ 18/10/2026 | ⏳ | `10f6316` |
| 7 | Langues de l'interface (FR, EN, AR en RTL), polices Noto | 0.1.4 | ✅ | ✅ 18/10/2026 | ⏳ | `a5bbca3` |
| 8 | 4 thèmes intégrés (Turquoise, Noir, Sombre, Clair) | 0.1.5 | ✅ | ✅ 18/10/2026 | ⏳ | `2535bba` |
| 9 | Éditeur de thèmes personnels (créer, enregistrer, importer, exporter, supprimer) ; cases à cocher lisibles | 0.1.6 | ✅ | ⏳ | ⏳ | `3428597` |
| 10 | Fenêtre principale complète (Paramètres, plein écran, journal, signaler un problème) ; fenêtre « Paramètres » | 0.1.7 | ✅ | ⏳ | ⏳ | `b97c466` |
| 11 | Protection des balises et variables Ren'Py (masquage, restauration, contrôle), environ 190 cas de test ; démonstration `runecast --protect` | 0.1.8 | ✅ | ⏳ | ⏳ | `63e18cb` |
| 12 | Cache et historique des traductions (SQLite) ; page « Cache des traductions » dans les Paramètres | 0.1.9 | ✅ | ⏳ | ⏳ | `27011fd` |
| 13 | Moteur local (modèles Argos avec CTranslate2) et gestionnaire de modèles : catalogue vérifié, téléchargement avec reprise, empreintes SHA-256, suppression, pack hors-ligne, « Essayer » | 0.1.10 | ✅ | ⏳ | ⏳ | `24ec9ff` |
| 14 | Banc d'essai vitesse et mémoire (`runecast --benchmark`, bouton « Mesurer la vitesse… ») ; réglages Performance | 0.1.11 | ✅ | ⏳ | ⏳ | `ac425c7`, `f8d9f7e` |
| 15 | Modèle étendu NLLB-200 (kazakh, ouzbek, turkmène, tatar, ouïghour en local), après acceptation de sa licence | 0.1.12 | ✅ | ⏳ | ⏳ | `7c53000`, `d1388fe` |
| 16 | Moteurs en ligne (Yandex gratuit et à clé, Google gratuit, DeepL, Google Cloud, Microsoft, LibreTranslate), ordre réglable, clés dans le trousseau, bouton « Tester », prix indicatifs | 0.1.13 | ✅ | ⏳ | ⏳ | `766a4b3`, `ae0af92` |
| 17 | Repli automatique (moteur suivant, puis local, par paquets) et mode 100 % local verrouillé ; page « Traduction » avec essai | 0.1.14 | ✅ | ⏳ | ⏳ | `84713a6` |
| 18 | Glossaires par jeu : tableau modifiable, import/export CSV, application forcée, rapport de contrôle ; menu Outils | 0.1.15 | ✅ | ⏳ | ⏳ | `eb0ebcb` |
| Correctif | Yandex gratuit : nouvelle méthode (service de traduction du navigateur Yandex), le widget gardé en second | 0.1.16 | ✅ | ⏳ | ⏳ | `b5584c7` |
| 19 | Assistant de premier lancement : langue, thème, mode en ligne ou local, modèle conseillé, résumé | 0.1.17 | ✅ | ⏳ | ⏳ | `732b5cf` |
| Avancé | Version de test « dev » : installateur Windows, .deb et .rpm fabriqués, installés et testés par GitHub, publiés dans Releases (avance une partie des étapes 35 à 42) | 0.1.18 | ✅ | ⏳ | ⏳ | `b36a7cf`, `397a733` |
| Correctif | Commentaires, documents et textes publics en anglais, puis français, puis turc | 0.1.19 | ✅ | ⏳ | ⏳ | `d4efb1d`, `e6fef1c`, `cf3ca80`, `086a336` |

Numéros de version : les deux premiers chiffres (« 0.1 ») sont décidés par David ; le dernier augmente à chaque étape validée ou correctif. Les étapes 5 à 8 avaient été numérotées 0.2.x par erreur et ont été corrigées (voir CHANGELOG.md).

Les étapes suivantes seront ajoutées au fur et à mesure.

Depuis l'étape 5, GitHub teste aussi automatiquement chaque envoi sous Fedora 44 (sans écran). Les tests manuels ci-dessous restent utiles pour vérifier l'affichage réel : fenêtre, icône dans le dock, menus.

### Tests Fedora à rattraper

Quand ton PC Fedora 44 sera disponible, ouvre le Terminal et tape :

```bash
sudo dnf install git uv python3.13
mkdir -p ~/ai
cd ~/ai
git clone https://github.com/davidharputoglu/RuneCast.git
cd RuneCast
git --version
uv --version
uv run python --version
uv run pytest
uv run runecast --version
xdg-open assets/icons/png/runecast-256.png
uv run python tools/install_desktop_entry.py
uv run runecast --paths
uv run runecast
```

Avant la première commande `uv run runecast`, si Qt se plaint de « xcb-cursor », installe aussi : `sudo dnf install xcb-util-cursor`.

Si le dossier `~/ai/RuneCast` existe déjà, remplace les lignes `mkdir`, `cd ~/ai` et `git clone` par :

```bash
cd ~/ai/RuneCast
git pull
```

Résultat attendu :

- **Étape 1** : `uv run python --version` affiche Python 3.13.x.
- **Étape 2** : `uv run runecast --version` affiche « Créé par HARPUTOGLU David, aidé par l'IA ».
- **Étape 3** : `xdg-open` ouvre l'icône 256 px, identique à celle de Windows.
- **Toutes les étapes** : `uv run pytest` se termine par « passed », sans « failed ».
- **Version 0.1.19** : ouvre n'importe quel fichier de `src/runecast` sur GitHub : chaque commentaire est en anglais, puis en français, puis en turc. `README.md`, `docs/PLAN-V1.md`, `docs/SUIVI-ETAPES.md` et `CHANGELOG.md` commencent par des liens vers leurs trois langues.
- **Version de test (0.1.18)** : sur la page GitHub du projet, Releases → « dev ». Windows : télécharge `RuneCast-…-Setup.exe` et ouvre-le (si Windows affiche « Windows a protégé votre ordinateur » : Informations complémentaires → Exécuter quand même). RuneCast apparaît dans le menu Démarrer ; Aide → À propos affiche « 0.1.18 (dev N) ». Fedora : télécharge le `.rpm`, puis `sudo dnf install ./runecast-…x86_64.rpm` dans le dossier de téléchargement ; RuneCast apparaît dans les applications, avec son icône. Tes réglages déjà faits depuis le code source sont repris. Plus tard, installe la version suivante par-dessus : le numéro « dev » change, tes réglages restent. Désinstaller : Paramètres → Applications (Windows), `sudo dnf remove runecast` (Fedora).
- **Étape 19** : Aide → Assistant de premier lancement… Page 1, choisis « English » : l'assistant passe aussitôt en anglais (et la fenêtre derrière aussi). Reviens à « Français ». Page 2, clique sur chaque thème : les couleurs changent aussitôt. Page 3, choisis « 100 % local ». Page 4, la langue proposée est Français : si le modèle English → Français n'est pas encore installé, « Télécharger maintenant » le télécharge (essaie aussi « Annuler » pendant le téléchargement). Choisis ensuite « Қазақ тілі » : c'est NLLB-200 qui est conseillé, et sa licence s'affiche avant tout téléchargement. Page 5, le résumé indique le mode et si le modèle est installé ; « Terminer », puis Fichier → Paramètres… → Traduction : le mode « 100 % local » est bien coché. Remets « En ligne » si tu préfères. Pour voir l'assistant s'ouvrir tout seul comme chez un nouvel utilisateur, il faudrait un profil vierge : inutile de supprimer tes réglages, le menu Aide suffit.
- **Étape 18** : Outils → Glossaires… → « Nouveau… » (nom : « Essai »), langues English → Français. « Ajouter un terme » : Tom → Thomas, puis « Enregistrer ». Dans « Contrôle », écris plusieurs phrases avec Tom (« Tom opens the door. », « Where is Tom? », « I told Tom about it. »), puis « Traduire et contrôler » : « Thomas » apparaît identique dans chaque traduction, et le rapport dit « tous les termes imposés sont respectés ». Essaie aussi « Exporter en CSV… » puis ouvre le fichier dans Excel ou LibreOffice.
- **Étape 17** : Paramètres → Traduction. (1) Mode « En ligne » : clique sur « Exemple » (128 lignes), puis « Traduire », et **coupe le Wi-Fi pendant que la barre avance** : la colonne « Moteur » passe de « Google » à « Local (Argos) » (il faut avoir installé English → Français à l'étape 13), et le résumé indique « Google mis de côté (pas de connexion à internet) ». (2) Mode « 100 % local », Wi-Fi allumé : « Traduire » ; toutes les lignes indiquent « Local ». Pour vérifier qu'aucune connexion n'est faite : sous Windows, ouvre le Moniteur de ressources (touche Windows, tape `resmon`), onglet Réseau, et regarde « python.exe » pendant l'essai ; sous Fedora, tape `ss -tp | grep python` dans un terminal pendant l'essai : aucune connexion ne doit apparaître.
- **Étape 16** : Paramètres → Moteurs en ligne. Choisis « Google (gratuit, non officiel) » puis « Tester » : « Ça marche : « Bonjour, comment vas-tu aujourd'hui ? » ». Fais de même avec « Yandex (gratuit, non officiel) » **depuis chez toi** : sur les serveurs de GitHub, Yandex a répondu « limite atteinte » (voir ci-dessous) ; dis-moi ce que tu obtiens. Si tu as une clé (DeepL Free par exemple), coche le moteur, colle la clé, « Tester », puis « OK » : la clé va dans le trousseau de Windows ou de Fedora, pas dans un fichier.
- **Étape 15** : Paramètres → Modèles de traduction → « Modèle étendu NLLB-200 » → « Télécharger… ». La fenêtre de licence s'ouvre : le bouton « Accepter et télécharger » reste grisé tant que la case n'est pas cochée. Coche-la, télécharge (environ 600 Mo), puis dans « Essayer » choisis English → Қазақ тілі, écris « Hello, how are you today? » et clique sur « Traduire » : « Сәлем, бүгін қалайсыз? » s'affiche (Wi-Fi coupé si tu veux).
- **Étape 14** : après avoir installé « English → Français » (étape 13), tape `uv run runecast --benchmark en fr`. Le tableau des vitesses s'affiche, puis « Conseillé » et « Mémoire stable : oui ». Le rapport est enregistré dans le dossier du journal : envoie-le-moi pour que je règle les valeurs par défaut sur tes vrais PC. Même chose dans Paramètres → Modèles de traduction → Performance → « Mesurer la vitesse… ».
- **Étape 13** : Fichier → Paramètres… → Modèles de traduction. Tape « Français » dans la recherche, choisis « English → Français », clique sur « Télécharger et installer » (environ 107 Mo, la barre de progression avance). Ensuite, **coupe le Wi-Fi**, écris « Hello, how are you? » dans « Essayer », clique sur « Traduire » : la traduction française s'affiche. Rallume le Wi-Fi.
- **Étape 12** : Fichier → Paramètres… → Cache des traductions : la page affiche « Phrases en mémoire : 0 » (le cache se remplira avec les premières traductions, à partir de l'étape 13). Le test « une phrase identique n'est pas retraduite » est fait automatiquement par `uv run pytest`.
- **Étape 11** : `uv run runecast --protect "{b}Bonjour{/b} [player] !"` affiche `[0]Bonjour[1] [2] !`, la liste des éléments protégés et « Contrôle du retour : OK ».
- **Étape 10** : Fichier → Paramètres… (ou Ctrl+virgule) ouvre la fenêtre « Paramètres » ; changer le thème puis « Appliquer » le change aussitôt ; « Annuler » ne change rien ; Affichage → Plein écran (F11) ; Aide → Ouvrir le dossier du journal ouvre le dossier ; Aide → Signaler un problème… ouvre la page GitHub.
- **Étape 9** : Affichage → Thème → Gérer les thèmes… → Dupliquer, changer une couleur, Enregistrer, Utiliser ce thème ; après avoir fermé et relancé `uv run runecast`, le thème personnel est toujours appliqué.
- **Étape 8** : Affichage → Thème → Noir, Sombre, Clair puis Turquoise : les couleurs changent aussitôt.
- **Étape 7** : Affichage → Langue de l'interface → English puis العربية : l'interface change aussitôt, et passe de droite à gauche en arabe.
- **Étape 6** : `uv run runecast --paths` affiche `~/.config/runecast`, `~/.local/share/runecast`, `~/.cache/runecast` et `~/.local/state/runecast/log` ; Aide → Dossiers de RuneCast… montre les mêmes dossiers.
- **Étape 4** : `uv run runecast --version` affiche la version en cours ; `uv run runecast` ouvre la fenêtre turquoise avec ton icône dans le dock ; les menus Fichier → Quitter et Aide → À propos fonctionnent.

### Mesures du banc d'essai (étape 14)

| Machine | Cœurs physiques | Réglage | Phrases par seconde (anglais → français) | Mémoire au plus haut | Mémoire stable |
|---|---|---|---|---|---|
| GitHub (Ubuntu, 31/10/2026) | 2 | 1 cœur, rapide | 44,9 | 192 Mo | oui |
| GitHub | 2 | 1 cœur, équilibrée | 29,8 | 217 Mo | oui |
| GitHub | 2 | 2 cœurs, rapide | 84,1 | 311 Mo | oui |
| GitHub | 2 | **2 cœurs, équilibrée (conseillé)** | **53,2** | **372 Mo** | oui (+0 Mo en 3 tours) |
| GitHub | 2 | 2 cœurs, précise | 30,9 | 421 Mo | oui |
| Ton PC Windows 10 | ⏳ | | | | |
| Ton PC Fedora 44 | ⏳ | | | | |

Réglages par défaut retenus : traduction « équilibrée » (largeur 2), cœurs automatiques (la moitié des cœurs logiques, entre 1 et 4), lots de 32 phrases. Mémoire de RuneCast avec un modèle chargé : moins de 400 Mo, très loin des 8 Go.

### Essai réel des moteurs gratuits (étape 16)

Fait par GitHub le 31/10/2026 (test « Moteurs en ligne ») : deux phrases, dont une avec balises et variables, vers le français, le turc, le kazakh et l'arabe.

| Moteur | Résultat |
|---|---|
| Google gratuit | ✅ Fonctionne. Balises et variables intactes : « {b}Bienvenue{/b}, [player] ! Vous avez %d pièces. », « {b}Hoş geldiniz{/b}, [player]! %d jetonunuz var. », « {b}Қош келдіңіз{/b}, [player]! Сізде %d тиын бар. » |
| Yandex gratuit, ancienne méthode (widget de LocoAI) | ❌ « 429 : limite atteinte » dès la première demande (31/10/2026). Même problème signalé en 2026 par d'autres logiciels. Gardée en second recours |
| Yandex gratuit, nouvelle méthode (service du navigateur Yandex, version 0.1.16) | ✅ Fonctionne (31/10/2026, 119 langues). Balises et variables intactes : « {b}Accueil{/b}, [player]! Vous avez %d pièces de monnaie. », « {b}Hoş geldiniz{/b}, [player]! %d jetonunuz var. », « {b}Қош келдіңіз{/b}, [player]! Сізде %d монеталар бар. », « {b}Добро пожаловать{/b}, [player]! У вас %d монет. » |

---

## 🇹🇷 Türkçe

Bu dosya, [planın](PLAN-V1.md) her adımı için GitHub'ın otomatik testlerinin geçip geçmediğini ve onu iki bilgisayarında kendin test edip etmediğini gösterir.

Açıklama: ✅ onaylandı · ⏳ yapılacak test · 🔄 sürüyor

31 Ekim 2026'dan beri, senin isteğinle, adımları aralarında "OK" demeni beklemeden art arda yapıyorum ve GitHub'a kendim gönderiyorum. Sana ihtiyacım olduğunda duruyorum (bir sonraki durak: 20. adım, test oyunları). Yeni adımları bilgisayarına almak için: `cd C:\ai\RuneCast`, sonra `git pull`.

| Adım | Açıklama | Sürüm | GitHub testleri | Windows 10 testin | Fedora 44 testin | Commit |
|---|---|---|---|---|---|---|
| 1 | Çalışma ortamı (Git, uv, Python 3.13) ve GitHub deposu | — | ✅ | ✅ 18/10/2026 | ⏳ | `3dab253` |
| 2 | Proje iskeleti: LICENSE, README, yapılandırma, ilk testler | 0.1.0.dev0 | ✅ | ✅ 18/10/2026 | ⏳ | `7d73420` |
| 3 | Logodan simgeler (Windows, Linux, favicon); 0.1.0'a geçiş | 0.1.0 | ✅ | ✅ 18/10/2026 | ⏳ | `a6d820e` |
| 4 | İlk pencere: simge, Turkuaz tema, menüler, "Hakkında" | 0.1.1 | ✅ | ✅ 18/10/2026 | ⏳ | `b581711` |
| 5 | GitHub'da otomatik testler (Windows, Ubuntu, Fedora 44) — 1. kilometre taşının sonu | 0.1.2 | ✅ | ✅ 18/10/2026 | ⏳ | `e906322` |
| 6 | Veri klasörleri, özel klasör, taşınabilir mod, ayarlar, günlük | 0.1.3 | ✅ | ✅ 18/10/2026 | ⏳ | `10f6316` |
| 7 | Arayüz dilleri (FR, EN, sağdan sola AR), Noto yazı tipleri | 0.1.4 | ✅ | ✅ 18/10/2026 | ⏳ | `a5bbca3` |
| 8 | 4 yerleşik tema (Turkuaz, Siyah, Koyu, Açık) | 0.1.5 | ✅ | ✅ 18/10/2026 | ⏳ | `2535bba` |
| 9 | Özel tema düzenleyicisi (oluştur, kaydet, içe aktar, dışa aktar, sil); okunabilir onay kutuları | 0.1.6 | ✅ | ⏳ | ⏳ | `3428597` |
| 10 | Tam ana pencere (Ayarlar, tam ekran, günlük, sorun bildir); "Ayarlar" penceresi | 0.1.7 | ✅ | ⏳ | ⏳ | `b97c466` |
| 11 | Ren'Py etiketlerinin ve değişkenlerinin korunması (maskeleme, geri yükleme, denetim), yaklaşık 190 test durumu; `runecast --protect` gösterimi | 0.1.8 | ✅ | ⏳ | ⏳ | `63e18cb` |
| 12 | Çeviri önbelleği ve geçmişi (SQLite); Ayarlar'da "Çeviri önbelleği" sayfası | 0.1.9 | ✅ | ⏳ | ⏳ | `27011fd` |
| 13 | Yerel motor (CTranslate2 ile Argos modelleri) ve model yöneticisi: denetlenmiş katalog, kaldığı yerden devam eden indirme, SHA-256 parmak izleri, silme, çevrim dışı paket, "Dene" | 0.1.10 | ✅ | ⏳ | ⏳ | `24ec9ff` |
| 14 | Hız ve bellek testi (`runecast --benchmark`, "Hızı ölç…" düğmesi); Performans ayarları | 0.1.11 | ✅ | ⏳ | ⏳ | `ac425c7`, `f8d9f7e` |
| 15 | Lisansı kabul edildikten sonra NLLB-200 genişletilmiş model (yerel olarak Kazakça, Özbekçe, Türkmence, Tatarca, Uygurca) | 0.1.12 | ✅ | ⏳ | ⏳ | `7c53000`, `d1388fe` |
| 16 | Çevrim içi motorlar (ücretsiz ve anahtarlı Yandex, ücretsiz Google, DeepL, Google Cloud, Microsoft, LibreTranslate), ayarlanabilir sıra, anahtarlar anahtarlıkta, "Dene" düğmesi, yaklaşık fiyatlar | 0.1.13 | ✅ | ⏳ | ⏳ | `766a4b3`, `ae0af92` |
| 17 | Otomatik yedeğe geçiş (sonraki motor, sonra yerel, parça parça) ve kilitli %100 yerel mod; denemeli "Çeviri" sayfası | 0.1.14 | ✅ | ⏳ | ⏳ | `84713a6` |
| 18 | Oyun başına sözlükler: düzenlenebilir tablo, CSV içe/dışa aktarma, zorunlu uygulama, denetim raporu; Araçlar menüsü | 0.1.15 | ✅ | ⏳ | ⏳ | `eb0ebcb` |
| Düzeltme | Ücretsiz Yandex: yeni yöntem (Yandex Browser'ın çeviri hizmeti), parçacık ikinci olarak korundu | 0.1.16 | ✅ | ⏳ | ⏳ | `b5584c7` |
| 19 | İlk açılış sihirbazı: dil, tema, çevrim içi veya yerel mod, önerilen model, özet | 0.1.17 | ✅ | ⏳ | ⏳ | `732b5cf` |
| Öne alındı | "dev" deneme sürümü: GitHub tarafından üretilen, kurulan ve test edilen, Releases'te yayımlanan Windows kurulum programı, .deb ve .rpm (35-42. adımların bir bölümünü öne alır) | 0.1.18 | ✅ | ⏳ | ⏳ | `b36a7cf`, `397a733` |
| Düzeltme | Yorumlar, belgeler ve herkese açık metinler İngilizce, Fransızca, sonra Türkçe | 0.1.19 | ✅ | ⏳ | ⏳ | `d4efb1d`, `e6fef1c`, `cf3ca80`, `086a336` |

Sürüm numaraları: ilk iki sayıya ("0.1") David karar verir; sonuncusu her onaylanan adımda veya düzeltmede artar. 5-8. adımlar yanlışlıkla 0.2.x olarak numaralandırılmıştı ve düzeltildi (bkz. CHANGELOG.md).

Sonraki adımlar geldikçe eklenecek.

5. adımdan beri GitHub her gönderimi Fedora 44'te de (ekransız) otomatik olarak test ediyor. Aşağıdaki elle yapılan testler gerçek görüntüyü denetlemek için hâlâ yararlıdır: pencere, dock'taki simge, menüler.

### Yetişilecek Fedora testleri

Fedora 44 bilgisayarın hazır olduğunda Terminal'i aç ve şunu yaz:

```bash
sudo dnf install git uv python3.13
mkdir -p ~/ai
cd ~/ai
git clone https://github.com/davidharputoglu/RuneCast.git
cd RuneCast
git --version
uv --version
uv run python --version
uv run pytest
uv run runecast --version
xdg-open assets/icons/png/runecast-256.png
uv run python tools/install_desktop_entry.py
uv run runecast --paths
uv run runecast
```

İlk `uv run runecast` komutundan önce Qt "xcb-cursor" diye şikâyet ederse şunu da kur: `sudo dnf install xcb-util-cursor`.

`~/ai/RuneCast` klasörü zaten varsa `mkdir`, `cd ~/ai` ve `git clone` satırlarının yerine şunu yaz:

```bash
cd ~/ai/RuneCast
git pull
```

Beklenen sonuç:

- **1. adım**: `uv run python --version` Python 3.13.x gösterir.
- **2. adım**: `uv run runecast --version` "Créé par HARPUTOGLU David, aidé par l'IA" yazısını gösterir.
- **3. adım**: `xdg-open`, Windows'takiyle aynı 256 piksellik simgeyi açar.
- **Tüm adımlar**: `uv run pytest`, "failed" olmadan "passed" ile biter.
- **0.1.19 sürümü**: GitHub'da `src/runecast` içindeki herhangi bir dosyayı aç: her yorum önce İngilizce, sonra Fransızca, sonra Türkçedir. `README.md`, `docs/PLAN-V1.md`, `docs/SUIVI-ETAPES.md` ve `CHANGELOG.md` üç dillerine giden bağlantılarla başlar.
- **Deneme sürümü (0.1.18)**: projenin GitHub sayfasında Releases → "dev". Windows: `RuneCast-…-Setup.exe` dosyasını indir ve aç (Windows "Windows bilgisayarınızı korudu" derse: Ek bilgi → Yine de çalıştır). RuneCast Başlat menüsünde görünür; Yardım → Hakkında "0.1.18 (dev N)" gösterir. Fedora: `.rpm` dosyasını indir, sonra indirme klasöründe `sudo dnf install ./runecast-…x86_64.rpm`; RuneCast uygulamalarda simgesiyle görünür. Kaynak koddan önceden yaptığın ayarlar yeniden kullanılır. Daha sonra bir sonraki sürümü üzerine kur: "dev" numarası değişir, ayarların kalır. Kaldırma: Ayarlar → Uygulamalar (Windows), `sudo dnf remove runecast` (Fedora).
- **19. adım**: Yardım → İlk açılış sihirbazı… 1. sayfada "English"i seç: sihirbaz hemen İngilizceye geçer (arkasındaki pencere de). "Français"e geri dön. 2. sayfada her temaya tıkla: renkler hemen değişir. 3. sayfada "%100 yerel"i seç. 4. sayfada önerilen dil Fransızcadır: English → Français modeli henüz kurulu değilse "Şimdi indir" onu indirir (indirme sırasında "İptal"i de dene). Sonra "Қазақ тілі"ni seç: NLLB-200 önerilir ve lisansı her türlü indirmeden önce gösterilir. 5. sayfada özet modu ve modelin kurulu olup olmadığını gösterir; "Bitir", sonra Dosya → Ayarlar… → Çeviri: "%100 yerel" modu işaretlidir. İstersen "Çevrim içi"ye geri al. Sihirbazın yeni bir kullanıcıdaki gibi kendiliğinden açıldığını görmek için boş bir profil gerekir: ayarlarını silmene gerek yok, Yardım menüsü yeterli.
- **18. adım**: Araçlar → Sözlükler… → "Yeni…" (ad: "Deneme"), diller English → Français. "Terim ekle": Tom → Thomas, sonra "Kaydet". "Denetim" bölümünde Tom'lu birkaç cümle yaz ("Tom opens the door.", "Where is Tom?", "I told Tom about it."), sonra "Çevir ve denetle": "Thomas" her çeviride aynı görünür ve rapor "dayatılan tüm terimlere uyuldu" der. "CSV olarak dışa aktar…" seçeneğini de dene, sonra dosyayı Excel'de veya LibreOffice'te aç.
- **17. adım**: Ayarlar → Çeviri. (1) "Çevrim içi" mod: "Örnek"e (128 satır), sonra "Çevir"e tıkla ve **çubuk ilerlerken Wi-Fi'yi kes**: "Motor" sütunu "Google"dan "Yerel (Argos)"a geçer (13. adımda English → Français kurulmuş olmalı) ve özet "Google kenara alındı (internet bağlantısı yok)" der. (2) "%100 yerel" mod, Wi-Fi açık: "Çevir"; tüm satırlar "Yerel" der. Hiçbir bağlantı yapılmadığını denetlemek için: Windows'ta Kaynak İzleyicisi'ni aç (Windows tuşu, `resmon` yaz), Ağ sekmesi ve deneme sırasında "python.exe"yi izle; Fedora'da deneme sırasında bir terminalde `ss -tp | grep python` yaz: hiçbir bağlantı görünmemelidir.
- **16. adım**: Ayarlar → Çevrim içi motorlar. "Google (ücretsiz, resmî değil)"i seç, sonra "Dene": "Çalışıyor: "Bonjour, comment vas-tu aujourd'hui ?"". Aynısını **evinden** "Yandex (ücretsiz, resmî değil)" ile yap: GitHub sunucularında Yandex "sınıra ulaşıldı" yanıtı verdi (aşağıya bakın); ne aldığını bana söyle. Bir anahtarın varsa (örneğin DeepL Free), motoru işaretle, anahtarı yapıştır, "Dene", sonra "Tamam": anahtar bir dosyaya değil, Windows'un veya Fedora'nın anahtarlığına gider.
- **15. adım**: Ayarlar → Çeviri modelleri → "NLLB-200 genişletilmiş model" → "İndir…". Lisans penceresi açılır: kutu işaretlenene kadar "Kabul et ve indir" düğmesi soluk kalır. İşaretle, indir (yaklaşık 600 MB), sonra "Dene" bölümünde English → Қазақ тілі seç, "Hello, how are you today?" yaz ve "Çevir"e tıkla: "Сәлем, бүгін қалайсыз?" görünür (istersen Wi-Fi kapalıyken).
- **14. adım**: "English → Français" kurulduktan sonra (13. adım) `uv run runecast --benchmark en fr` yaz. Hız tablosu, ardından "Önerilen" ve "Bellek sabit: evet" görünür. Rapor günlük klasörüne kaydedilir: varsayılan değerleri gerçek bilgisayarlarına göre ayarlamam için bana gönder. Aynısı Ayarlar → Çeviri modelleri → Performans → "Hızı ölç…" ile de yapılabilir.
- **13. adım**: Dosya → Ayarlar… → Çeviri modelleri. Aramaya "Français" yaz, "English → Français"i seç, "İndir ve kur"a tıkla (yaklaşık 107 MB, ilerleme çubuğu ilerler). Sonra **Wi-Fi'yi kes**, "Dene" bölümüne "Hello, how are you?" yaz, "Çevir"e tıkla: Fransızca çeviri görünür. Wi-Fi'yi yeniden aç.
- **12. adım**: Dosya → Ayarlar… → Çeviri önbelleği: sayfa "Bellekteki cümleler: 0" gösterir (önbellek 13. adımdan itibaren ilk çevirilerle dolar). "Aynı cümle yeniden çevrilmez" testi `uv run pytest` tarafından otomatik yapılır.
- **11. adım**: `uv run runecast --protect "{b}Bonjour{/b} [player] !"`, `[0]Bonjour[1] [2] !` ifadesini, korunan öğelerin listesini ve "Contrôle du retour / Round-trip check: OK" gösterir.
- **10. adım**: Dosya → Ayarlar… (veya Ctrl+virgül) "Ayarlar" penceresini açar; temayı değiştirip "Uygula" demek onu hemen değiştirir; "İptal" hiçbir şeyi değiştirmez; Görünüm → Tam ekran (F11); Yardım → Günlük klasörünü aç klasörü açar; Yardım → Sorun bildir… GitHub sayfasını açar.
- **9. adım**: Görünüm → Tema → Temaları yönet… → Çoğalt, bir rengi değiştir, Kaydet, Bu temayı kullan; `uv run runecast` kapatılıp yeniden başlatıldıktan sonra özel tema hâlâ uygulanır.
- **8. adım**: Görünüm → Tema → Siyah, Koyu, Açık, sonra Turkuaz: renkler hemen değişir.
- **7. adım**: Görünüm → Arayüz dili → English, sonra العربية: arayüz hemen değişir ve Arapçada sağdan sola geçer.
- **6. adım**: `uv run runecast --paths`, `~/.config/runecast`, `~/.local/share/runecast`, `~/.cache/runecast` ve `~/.local/state/runecast/log` gösterir; Yardım → RuneCast klasörleri… aynı klasörleri gösterir.
- **4. adım**: `uv run runecast --version` geçerli sürümü gösterir; `uv run runecast`, dock'ta senin simgenle turkuaz pencereyi açar; Dosya → Çık ve Yardım → Hakkında menüleri çalışır.

### Hız testi ölçümleri (14. adım)

| Makine | Fiziksel çekirdek | Ayar | Saniyede cümle (İngilizce → Fransızca) | En yüksek bellek | Bellek sabit |
|---|---|---|---|---|---|
| GitHub (Ubuntu, 31/10/2026) | 2 | 1 çekirdek, hızlı | 44,9 | 192 MB | evet |
| GitHub | 2 | 1 çekirdek, dengeli | 29,8 | 217 MB | evet |
| GitHub | 2 | 2 çekirdek, hızlı | 84,1 | 311 MB | evet |
| GitHub | 2 | **2 çekirdek, dengeli (önerilen)** | **53,2** | **372 MB** | evet (3 turda +0 MB) |
| GitHub | 2 | 2 çekirdek, doğru | 30,9 | 421 MB | evet |
| Windows 10 bilgisayarın | ⏳ | | | | |
| Fedora 44 bilgisayarın | ⏳ | | | | |

Seçilen varsayılan ayarlar: "dengeli" çeviri (genişlik 2), otomatik çekirdekler (mantıksal çekirdeklerin yarısı, 1 ile 4 arasında), 32 cümlelik gruplar. Bir model yüklüyken RuneCast'in belleği: 400 MB'den az, 8 GB'tan çok uzak.

### Ücretsiz motorların gerçek denemesi (16. adım)

GitHub tarafından 31/10/2026'da yapıldı ("Online engines" denetimi): biri etiketli ve değişkenli iki cümle, Fransızcaya, Türkçeye, Kazakçaya ve Arapçaya.

| Motor | Sonuç |
|---|---|
| Ücretsiz Google | ✅ Çalışıyor. Etiketler ve değişkenler sağlam: "{b}Bienvenue{/b}, [player] ! Vous avez %d pièces.", "{b}Hoş geldiniz{/b}, [player]! %d jetonunuz var.", "{b}Қош келдіңіз{/b}, [player]! Сізде %d тиын бар." |
| Ücretsiz Yandex, eski yöntem (LocoAI'nin parçacığı) | ❌ İlk istekten itibaren "429: sınıra ulaşıldı" (31/10/2026). Aynı sorun 2026'da başka yazılımlarca da bildirildi. İkinci çare olarak korundu |
| Ücretsiz Yandex, yeni yöntem (Yandex Browser'ın hizmeti, 0.1.16 sürümü) | ✅ Çalışıyor (31/10/2026, 119 dil). Etiketler ve değişkenler sağlam: "{b}Accueil{/b}, [player]! Vous avez %d pièces de monnaie.", "{b}Hoş geldiniz{/b}, [player]! %d jetonunuz var.", "{b}Қош келдіңіз{/b}, [player]! Сізде %d монеталар бар.", "{b}Добро пожаловать{/b}, [player]! У вас %d монет." |
