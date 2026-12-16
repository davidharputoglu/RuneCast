<p align="center">
  <img src="assets/branding/runecast-logo-source.png" alt="RuneCast logo" width="420">
</p>

<h1 align="center">RuneCast</h1>

<p align="center">
  <a href="https://github.com/davidharputoglu/RuneCast/actions/workflows/tests.yml"><img src="https://github.com/davidharputoglu/RuneCast/actions/workflows/tests.yml/badge.svg" alt="Tests"></a>
  <a href="https://github.com/davidharputoglu/RuneCast/actions/workflows/dev-build.yml"><img src="https://github.com/davidharputoglu/RuneCast/actions/workflows/dev-build.yml/badge.svg" alt="Test build"></a>
</p>

<p align="center">
  <b>Video game and utility translation for Windows and Linux</b><br>
  <i>Traduction de jeux vidéo et d'utilitaires pour Windows et Linux</i><br>
  <i>Windows ve Linux için video oyunu ve yardımcı program çevirisi</i>
</p>

<p align="center">
  Created by HARPUTOGLU David, assisted by AI · Créé par HARPUTOGLU David, aidé par l'IA · HARPUTOGLU David tarafından yapay zekâ yardımıyla oluşturuldu<br>
  Contact: kasparof57@gmail.com · Free software under GPLv3 or later
</p>

<p align="center">
  <a href="#-english">🇬🇧 English</a> · <a href="#-français">🇫🇷 Français</a> · <a href="#-türkçe">🇹🇷 Türkçe</a>
</p>

---

## 🇬🇧 English

### What is RuneCast?

RuneCast is free software that translates video games and utilities, local as well as online, so that everyone can read and understand them in their own language.

Work progresses version by version. The first version (1.0) targets **Ren'Py** games (visual novels). Utilities and other games come next (see "After version 1.0" below).

### Download a test build

👉 **[Test build page (Releases → "dev")](https://github.com/davidharputoglu/RuneCast/releases/tag/dev)**

- **Windows 10 or 11 (64-bit):** `RuneCast-…-Setup.exe`. No administrator rights needed.
- **Ubuntu, Linux Mint, Debian, Kali:** `runecast-…-amd64.deb`, then `sudo apt install ./runecast-…-amd64.deb`
- **Fedora:** `runecast-…x86_64.rpm`, then `sudo dnf install ./runecast-…x86_64.rpm`

GitHub builds these files automatically after every change, installs them on clean systems and starts RuneCast before publishing them. To update, install the new file over the old one: your settings are kept. The exact steps are on the test build page.

### Project status

🚧 **Under development.** The test build lets you try the window, settings, themes, languages, translation engines, models and glossaries; translating a game is not available yet. Development follows a 51-step plan (in French). Each step is checked by automatic tests on Windows, Ubuntu and Fedora 44, then tested by hand on Windows 10 and Fedora 44:

- [Development plan](docs/PLAN-V1.md)
- [Step tracking](docs/SUIVI-ETAPES.md)

### What version 1.0 will do

- Translate Ren'Py games: dialogue, menus, in-game interface, descriptions.
- **Online** translation (Yandex first, Google, DeepL and others) or **100 % on the PC**, without internet.
- Per-game glossaries, automatic protection of tags and variables, translation cache.
- Automatic backup of the original game files and one-click restore.
- Interface in 15 languages, including 8 Turkic languages and Arabic (right-to-left), with customizable themes.
- Runs on modest PCs: 8 GB of RAM, no dedicated graphics card.

### After version 1.0

These steps are not planned in detail yet. Their order and content will be decided later.

- **Utilities**: translate ordinary software (menus, buttons, messages) and tools around games (launchers, mod tools, editors), local as well as online.
- **Other games**: other engines than Ren'Py, added as modules (plugins).
- **On-screen translation**: reading the text shown by the game (OCR) and translating it in a window on top.
- **Online games.**

### Folder layout

```
RuneCast/
├── .github/workflows/     Automatic tests and test builds (GitHub)
├── assets/                Logo and icons
├── docs/                  Development plan, step tracking, specification
├── packaging/             Recipes for the Windows installer and the Linux packages
├── src/runecast/          Source code of the application
├── tests/                 Automatic tests
├── tools/                 Helper scripts (icons, translations, packages)
├── translations/          Interface translation files
├── LICENSE                Official text of the GPLv3 license
├── pyproject.toml         Python project manifest
└── README.md              This file
```

### For developers

You need [Git](https://git-scm.com/) and [uv](https://docs.astral.sh/uv/). uv downloads Python 3.13 by itself.

```bash
git clone https://github.com/davidharputoglu/RuneCast.git
cd RuneCast
uv run pytest            # runs the automatic tests
uv run runecast          # starts RuneCast
```

Every source file starts with the GPLv3 license header, and a test makes sure nobody forgets it.

### License

RuneCast is distributed under the **GNU General Public License version 3, or (at your option) any later version** (see [LICENSE](LICENSE)).
You are responsible for respecting the terms of use of the games and software you translate.

---

## 🇫🇷 Français

### Qu'est-ce que RuneCast ?

RuneCast est un logiciel libre qui traduit les jeux vidéo et les utilitaires, en local comme en ligne, pour que chacun puisse les lire et les comprendre dans sa langue.

Le travail avance par versions. La première version (1.0) vise les jeux **Ren'Py** (romans visuels). Les utilitaires et les autres jeux viennent ensuite (voir « Et après la version 1.0 » ci-dessous).

### Télécharger une version de test

👉 **[Page de la version de test (Releases → « dev »)](https://github.com/davidharputoglu/RuneCast/releases/tag/dev)**

- **Windows 10 ou 11 (64 bits) :** `RuneCast-…-Setup.exe`. Aucun droit administrateur n'est nécessaire.
- **Ubuntu, Linux Mint, Debian, Kali :** `runecast-…-amd64.deb`, puis `sudo apt install ./runecast-…-amd64.deb`
- **Fedora :** `runecast-…x86_64.rpm`, puis `sudo dnf install ./runecast-…x86_64.rpm`

GitHub fabrique ces fichiers automatiquement après chaque changement, les installe sur des systèmes neufs et démarre RuneCast avant de les publier. Pour mettre à jour, installe le nouveau fichier par-dessus l'ancien : tes réglages sont conservés. Les étapes exactes sont sur la page de la version de test.

### État du projet

🚧 **En cours de développement.** La version de test permet d'essayer la fenêtre, les réglages, les thèmes, les langues, les moteurs de traduction, les modèles et les glossaires ; la traduction d'un jeu n'est pas encore disponible. Le développement suit un plan en 51 étapes. Chaque étape est vérifiée par des tests automatiques sur Windows, Ubuntu et Fedora 44, puis testée à la main sur Windows 10 et Fedora 44 :

- [Plan de développement](docs/PLAN-V1.md)
- [Suivi des étapes](docs/SUIVI-ETAPES.md)

### Ce que fera la version 1.0

- Traduction des jeux Ren'Py : dialogues, menus, interface du jeu, descriptions.
- Traduction **en ligne** (Yandex en premier, Google, DeepL et d'autres) ou **100 % sur le PC**, sans internet.
- Glossaires par jeu, protection automatique des balises et des variables, cache des traductions.
- Sauvegarde automatique des fichiers originaux du jeu et restauration en un clic.
- Interface en 15 langues, dont 8 langues turciques et l'arabe (de droite à gauche), avec des thèmes personnalisables.
- Fonctionne sur un PC modeste : 8 Go de RAM, sans carte graphique dédiée.

### Et après la version 1.0

Ces étapes ne sont pas encore planifiées en détail. L'ordre et le contenu seront décidés plus tard.

- **Utilitaires** : traduire les logiciels ordinaires (menus, boutons, messages) et les outils autour des jeux (lanceurs, outils de mods, éditeurs), en local comme en ligne.
- **Autres jeux** : d'autres moteurs que Ren'Py, ajoutés sous forme de modules (plugins).
- **Traduction à l'écran** : lecture du texte affiché par le jeu (OCR) et traduction dans une fenêtre par-dessus.
- **Jeux en ligne.**

### Organisation des dossiers

```
RuneCast/
├── .github/workflows/     Tests automatiques et versions de test (GitHub)
├── assets/                Logo et icônes
├── docs/                  Plan de développement, suivi des étapes, cahier des charges
├── packaging/             Recettes de l'installateur Windows et des paquets Linux
├── src/runecast/          Code source de l'application
├── tests/                 Tests automatiques
├── tools/                 Scripts d'aide (icônes, traductions, paquets)
├── translations/          Fichiers de traduction de l'interface
├── LICENSE                Texte officiel de la licence GPLv3
├── pyproject.toml         Fiche d'identité du projet Python
└── README.md              Ce fichier
```

### Pour les développeurs

Il faut [Git](https://git-scm.com/) et [uv](https://docs.astral.sh/uv/). uv télécharge lui-même Python 3.13.

```bash
git clone https://github.com/davidharputoglu/RuneCast.git
cd RuneCast
uv run pytest            # lance les tests automatiques
uv run runecast          # démarre RuneCast
```

Chaque fichier de code commence par l'en-tête de licence GPLv3, et un test vérifie automatiquement que personne ne l'oublie.

### Licence

RuneCast est distribué sous la **GNU General Public License version 3, ou (à votre choix) toute version ultérieure** (voir [LICENSE](LICENSE)).
Vous êtes responsable du respect des conditions d'utilisation des jeux et des logiciels que vous traduisez.

---

## 🇹🇷 Türkçe

### RuneCast nedir?

RuneCast, video oyunlarını ve yardımcı programları yerel olarak veya çevrim içi çeviren özgür bir yazılımdır; böylece herkes onları kendi dilinde okuyup anlayabilir.

Çalışma sürüm sürüm ilerler. İlk sürüm (1.0) **Ren'Py** oyunlarını (görsel romanlar) hedefler. Yardımcı programlar ve diğer oyunlar daha sonra gelir (aşağıdaki "1.0 sürümünden sonra" bölümüne bakın).

### Deneme sürümünü indir

👉 **[Deneme sürümü sayfası (Releases → "dev")](https://github.com/davidharputoglu/RuneCast/releases/tag/dev)**

- **Windows 10 veya 11 (64 bit):** `RuneCast-…-Setup.exe`. Yönetici hakları gerekmez.
- **Ubuntu, Linux Mint, Debian, Kali:** `runecast-…-amd64.deb`, ardından `sudo apt install ./runecast-…-amd64.deb`
- **Fedora:** `runecast-…x86_64.rpm`, ardından `sudo dnf install ./runecast-…x86_64.rpm`

GitHub bu dosyaları her değişiklikten sonra otomatik olarak üretir, temiz sistemlere kurar ve yayımlamadan önce RuneCast'i başlatır. Güncellemek için yeni dosyayı eskisinin üzerine kur: ayarların korunur. Adımların tamamı deneme sürümü sayfasındadır.

### Projenin durumu

🚧 **Geliştirme aşamasında.** Deneme sürümüyle pencereyi, ayarları, temaları, dilleri, çeviri motorlarını, modelleri ve sözlükleri deneyebilirsin; bir oyunu çevirmek henüz mümkün değildir. Geliştirme 51 adımlık bir plana (Fransızca) göre ilerler. Her adım Windows, Ubuntu ve Fedora 44 üzerinde otomatik testlerle denetlenir, ardından Windows 10 ve Fedora 44 üzerinde elle test edilir:

- [Geliştirme planı](docs/PLAN-V1.md)
- [Adımların takibi](docs/SUIVI-ETAPES.md)

### 1.0 sürümü neler yapacak

- Ren'Py oyunlarının çevirisi: diyaloglar, menüler, oyun arayüzü, açıklamalar.
- **Çevrim içi** çeviri (önce Yandex, ardından Google, DeepL ve diğerleri) veya internetsiz, **%100 bilgisayarda** çeviri.
- Oyun başına sözlükler, etiketlerin ve değişkenlerin otomatik korunması, çeviri önbelleği.
- Oyunun özgün dosyalarının otomatik yedeklenmesi ve tek tıkla geri yükleme.
- 8 Türk dili ve Arapça (sağdan sola) dahil 15 dilde arayüz, özelleştirilebilir temalar.
- Mütevazı bilgisayarlarda çalışır: 8 GB RAM, ayrı ekran kartı gerekmez.

### 1.0 sürümünden sonra

Bu adımlar henüz ayrıntılı olarak planlanmadı. Sıraları ve içerikleri daha sonra belirlenecek.

- **Yardımcı programlar**: sıradan yazılımların (menüler, düğmeler, iletiler) ve oyun çevresindeki araçların (başlatıcılar, mod araçları, düzenleyiciler) yerel olarak veya çevrim içi çevirisi.
- **Diğer oyunlar**: modül (eklenti) olarak eklenen, Ren'Py dışındaki oyun motorları.
- **Ekranda çeviri**: oyunun ekranda gösterdiği metnin okunması (OCR) ve üstte bir pencerede çevrilmesi.
- **Çevrim içi oyunlar.**

### Klasör düzeni

```
RuneCast/
├── .github/workflows/     Otomatik testler ve deneme sürümleri (GitHub)
├── assets/                Logo ve simgeler
├── docs/                  Geliştirme planı, adımların takibi, şartname
├── packaging/             Windows kurulum programı ve Linux paketleri tarifleri
├── src/runecast/          Uygulamanın kaynak kodu
├── tests/                 Otomatik testler
├── tools/                 Yardımcı betikler (simgeler, çeviriler, paketler)
├── translations/          Arayüz çeviri dosyaları
├── LICENSE                GPLv3 lisansının resmî metni
├── pyproject.toml         Python projesinin kimlik kartı
└── README.md              Bu dosya
```

### Geliştiriciler için

[Git](https://git-scm.com/) ve [uv](https://docs.astral.sh/uv/) gerekir. uv, Python 3.13'ü kendisi indirir.

```bash
git clone https://github.com/davidharputoglu/RuneCast.git
cd RuneCast
uv run pytest            # otomatik testleri çalıştırır
uv run runecast          # RuneCast'i başlatır
```

Her kaynak dosyası GPLv3 lisans başlığıyla başlar ve bir test, kimsenin bunu unutmadığını otomatik olarak denetler.

### Lisans

RuneCast, **GNU Genel Kamu Lisansı sürüm 3 veya (tercihinize göre) daha sonraki herhangi bir sürüm** altında dağıtılır (bkz. [LICENSE](LICENSE)).
Çevirdiğiniz oyunların ve yazılımların kullanım koşullarına uymak sizin sorumluluğunuzdadır.
