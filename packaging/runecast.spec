# SPDX-License-Identifier: GPL-3.0-or-later
#
# RuneCast — video game and utility translation / traduction de jeux vidéo et d'utilitaires /
#            video oyunu ve yardımcı program çevirisi
# Copyright (C) 2026 HARPUTOGLU David
# Created by HARPUTOGLU David, assisted by AI / Créé par HARPUTOGLU David, aidé par l'IA /
# HARPUTOGLU David tarafından yapay zekâ yardımıyla oluşturuldu
# Contact : kasparof57@gmail.com
#
# EN : This program is free software: you can redistribute it and/or modify
#      it under the terms of the GNU General Public License as published by
#      the Free Software Foundation, either version 3 of the License, or
#      (at your option) any later version.
#      This program is distributed in the hope that it will be useful,
#      but WITHOUT ANY WARRANTY; without even the implied warranty of
#      MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
#      GNU General Public License for more details.
#      You should have received a copy of the GNU General Public License
#      along with this program (LICENSE file). If not, see <https://www.gnu.org/licenses/>.
#
# FR : Ce programme est un logiciel libre : vous pouvez le redistribuer et/ou
#      le modifier selon les termes de la Licence publique générale GNU (GNU GPL)
#      telle que publiée par la Free Software Foundation, soit la version 3 de
#      la licence, soit (à votre choix) toute version ultérieure.
#      Ce programme est distribué dans l'espoir qu'il sera utile, mais SANS
#      AUCUNE GARANTIE, sans même la garantie implicite de QUALITÉ MARCHANDE ou
#      d'ADÉQUATION À UN USAGE PARTICULIER. Voir la GNU GPL pour plus de détails.
#      Vous devriez avoir reçu une copie de la GNU GPL avec ce programme
#      (fichier LICENSE). Sinon, voir <https://www.gnu.org/licenses/>.
#
# TR : Bu program özgür bir yazılımdır: Özgür Yazılım Vakfı (Free Software
#      Foundation) tarafından yayımlanan GNU Genel Kamu Lisansı'nın (GNU GPL)
#      3. sürümü ya da (tercihinize göre) daha sonraki herhangi bir sürümünün
#      koşulları altında yeniden dağıtabilir ve/veya değiştirebilirsiniz.
#      Bu program yararlı olacağı umuduyla dağıtılmaktadır, ancak HİÇBİR
#      GARANTİSİ YOKTUR; SATILABİLİRLİK veya BELİRLİ BİR AMACA UYGUNLUK zımni
#      garantisi bile yoktur. Ayrıntılar için GNU GPL'ye bakın.
#      Bu programla birlikte GNU GPL'nin bir kopyasını (LICENSE dosyası)
#      almış olmalısınız. Almadıysanız <https://www.gnu.org/licenses/> adresine bakın.
#      (Bu Türkçe metin bilgi amaçlıdır; yalnızca İngilizce lisans metni geçerlidir.)

# EN : PyInstaller recipe: gathers Python, RuneCast and its libraries into the
#      dist/RuneCast/ folder, which works without installing anything ("folder"
#      format: fast start, see the plan). The Windows (.exe) and Linux (.deb,
#      .rpm) installers then wrap this folder.
#      Usage: uv run pyinstaller packaging/runecast.spec --noconfirm
#      Optional variables: RUNECAST_BUILD_NUMBER (test build number) and
#      RUNECAST_COMMIT (Git commit), read by about.build_info().
# FR : Recette PyInstaller : rassemble Python, RuneCast et ses bibliothèques
#      dans le dossier dist/RuneCast/, qui marche sans rien installer
#      (format « dossier » : démarrage rapide, voir le plan). Les installateurs
#      Windows (.exe) et Linux (.deb, .rpm) emballent ensuite ce dossier.
#      Utilisation : uv run pyinstaller packaging/runecast.spec --noconfirm
#      Variables facultatives : RUNECAST_BUILD_NUMBER (numéro de la version de
#      test) et RUNECAST_COMMIT (commit Git), lues par about.build_info().
# TR : PyInstaller tarifi: Python'u, RuneCast'i ve kitaplıklarını, hiçbir şey kurmadan çalışan
#      dist/RuneCast/ klasöründe toplar ("klasör" biçimi: hızlı başlangıç, bkz. plan). Windows
#      (.exe) ve Linux (.deb, .rpm) kurulum programları ardından bu klasörü sarar.
#      Kullanım: uv run pyinstaller packaging/runecast.spec --noconfirm
#      İsteğe bağlı değişkenler: RUNECAST_BUILD_NUMBER (deneme sürümü numarası) ve
#      RUNECAST_COMMIT (Git commit'i), about.build_info() tarafından okunur.

import json
import os
import sys
import tempfile
from datetime import UTC, datetime
from pathlib import Path

from PyInstaller.utils.hooks import collect_data_files, copy_metadata

ROOT = Path(SPECPATH).parent  # noqa: F821 (fourni par PyInstaller / given by PyInstaller)
sys.path.insert(0, str(ROOT / "src"))

from runecast import about  # noqa: E402

WINDOWS = sys.platform == "win32"

# EN : 1. Build information, added to the RuneCast resources.
# FR : 1. Informations de fabrication, ajoutées aux ressources de RuneCast.
# TR : 1. Üretim bilgileri, RuneCast kaynaklarına eklenir.
build_folder = Path(tempfile.mkdtemp(prefix="runecast-build-"))
build_file = build_folder / about.BUILD_INFO_FILE
number = os.environ.get("RUNECAST_BUILD_NUMBER", "")
build_file.write_text(
    json.dumps(
        {
            "channel": "dev" if number else "local",
            "number": number,
            "commit": os.environ.get("RUNECAST_COMMIT", "")[:7],
            "date": datetime.now(UTC).strftime("%Y-%m-%d"),
        }
    ),
    encoding="utf-8",
)

# EN : 2. Files to bring along: RuneCast resources (icons, fonts, translations,
#      model catalogs), keyring metadata (to find the system keyring) and the
#      license text.
# FR : 2. Fichiers à emporter : ressources de RuneCast (icônes, polices,
#      traductions, catalogues de modèles), fiche de keyring (pour trouver le
#      trousseau du système) et texte de la licence.
# TR : 2. Birlikte götürülecek dosyalar: RuneCast kaynakları (simgeler, yazı tipleri, çeviriler,
#      model katalogları), keyring bilgileri (sistemin anahtarlığını bulmak için) ve lisans
#      metni.
datas = collect_data_files("runecast", excludes=["**/__pycache__/**"])
datas += copy_metadata("keyring")
datas += [
    (str(build_file), "runecast/resources"),
    (str(ROOT / "LICENSE"), "."),
]

a = Analysis(  # noqa: F821
    [str(ROOT / "packaging" / "runecast_launcher.py")],
    pathex=[str(ROOT / "src")],
    datas=datas,
    # EN : loaded by keyring depending on the system; PyInstaller cannot see them.
    # FR : chargés par keyring selon le système ; PyInstaller ne les voit pas.
    # TR : sisteme göre keyring tarafından yüklenir; PyInstaller onları göremez.
    hiddenimports=[
        "keyring.backends.Windows",
        "keyring.backends.SecretService",
        "keyring.backends.kwallet",
        "keyring.backends.chainer",
        "keyring.backends.fail",
        "keyring.backends.null",
    ],
    # EN : not used by RuneCast: left out to save space.
    # FR : inutiles à RuneCast : on les laisse de côté pour alléger.
    # TR : RuneCast tarafından kullanılmaz: yer kazanmak için dışarıda bırakılır.
    excludes=["tkinter", "pytest", "pytestqt", "PIL", "ruff", "setuptools", "pkg_resources"],
    noarchive=False,
)
# EN : 3. On Linux, only the libraries shipped with Python and the Python
#      packages (Qt, CTranslate2…) are brought along. The system ones (X11,
#      OpenGL, fontconfig, D-Bus…) come from the distribution: the .deb and
#      .rpm declare them as dependencies (tools/package_linux.py). Copying the
#      build machine's ones would cause problems on newer distributions (fonts,
#      graphics drivers). Qt modules useless to a desktop application
#      (desktop-less screen, VNC, GTK theme) are left out too: they would
#      require extra libraries.
# FR : 3. Sous Linux, on n'emporte que les bibliothèques livrées avec Python
#      et les paquets Python (Qt, CTranslate2…). Celles du système (X11,
#      OpenGL, fontconfig, D-Bus…) sont fournies par la distribution : le
#      .deb et le .rpm les déclarent comme dépendances (tools/package_linux.py).
#      Copier celles de la machine de fabrication poserait des problèmes sur
#      les distributions plus récentes (polices, pilotes graphiques).
#      On laisse aussi de côté des modules de Qt inutiles à une application de
#      bureau (écran sans bureau, VNC, thème GTK) : ils réclameraient des
#      bibliothèques supplémentaires.
# TR : 3. Linux'ta yalnızca Python'la ve Python paketleriyle (Qt, CTranslate2…) gelen
#      kitaplıklar götürülür. Sistem kitaplıkları (X11, OpenGL, fontconfig, D-Bus…) dağıtımdan
#      gelir: .deb ve .rpm onları bağımlılık olarak bildirir (tools/package_linux.py). Derleme
#      makinesininkileri kopyalamak daha yeni dağıtımlarda sorun çıkarırdı (yazı tipleri, grafik
#      sürücüleri). Bir masaüstü uygulaması için gereksiz Qt modülleri (masaüstüsüz ekran, VNC,
#      GTK teması) de dışarıda bırakılır: ek kitaplıklar gerektirirlerdi.
SYSTEM_LIBRARY_FOLDERS = ("/lib/", "/lib64/", "/usr/lib/", "/usr/lib64/", "/usr/local/lib/")
# EN : Python itself (and its modules) is always brought along, wherever it is.
# FR : Python lui-même (et ses modules) est toujours emporté, où qu'il soit.
# TR : Python'un kendisi (ve modülleri) nerede olursa olsun her zaman götürülür.
PYTHON_LIBRARY = str(Path(sys.base_prefix) / "lib" / f"python{sys.version_info[0]}.{sys.version_info[1]}")
UNWANTED_QT_FILES = (
    "platformthemes/libqgtk3",
    "platforms/libqeglfs",
    "platforms/libqlinuxfb",
    "platforms/libqvnc",
    "platforms/libqvkkhrdisplay",
    "platforms/libqminimalegl",
    "egldeviceintegrations/",
    "plugins/generic/",
    "libQt6EglFSDeviceIntegration",
    "libQt6EglFsKmsSupport",
)


def wanted(entry) -> bool:
    """FR : garde ce fichier dans la version Linux ? EN : keep this file on Linux?

    FR : Vaut aussi pour les raccourcis (liens) que PyInstaller range parmi
         les données.
    EN : Also applies to the shortcuts (links) PyInstaller stores among data.
    """
    destination, source = entry[0].replace("\\", "/"), entry[1]
    python_own = Path(source).name.startswith("libpython") or source.startswith(PYTHON_LIBRARY)
    if entry[2] != "SYMLINK" and source.startswith(SYSTEM_LIBRARY_FOLDERS) and not python_own:
        return False
    return not any(part in destination for part in UNWANTED_QT_FILES)


if sys.platform.startswith("linux"):
    a.binaries = [entry for entry in a.binaries if wanted(entry)]
    a.datas = [entry for entry in a.datas if wanted(entry)]

pyz = PYZ(a.pure)  # noqa: F821

exe = EXE(  # noqa: F821
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    # EN : "RuneCast.exe" on Windows, "runecast" on Linux (convention).
    # FR : « RuneCast.exe » sous Windows, « runecast » sous Linux (habitude).
    # TR : Windows'ta "RuneCast.exe", Linux'ta "runecast" (gelenek).
    name="RuneCast" if WINDOWS else "runecast",
    # EN : no black console window on Windows.
    # FR : pas de fenêtre noire de console sous Windows.
    # TR : Windows'ta siyah konsol penceresi yok.
    console=not WINDOWS,
    icon=str(ROOT / "assets" / "icons" / "runecast.ico"),
    upx=False,
)
coll = COLLECT(  # noqa: F821
    exe,
    a.binaries,
    a.datas,
    upx=False,
    name="RuneCast",
)
