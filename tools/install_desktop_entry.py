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

"""Add RuneCast to the Linux menu (development) / Ajoute RuneCast au menu de Linux (développement) /
RuneCast'i Linux menüsüne ekle (geliştirme).

EN : On Linux with Wayland (Fedora 44), the dock only shows an application's
     icon if it has a ".desktop" file. When RuneCast runs from the source code,
     that file does not exist yet: this script creates it for your user account
     only (no administrator password), together with the icons. RuneCast then
     also appears in the application list.
     The real .rpm and .deb packages (steps 38 and 39) will install this file
     themselves; this script is only used during development.

FR : Sous Linux avec Wayland (Fedora 44), le dock n'affiche l'icône d'une
     application que si elle possède un fichier « .desktop ». Quand on lance
     RuneCast depuis le code source, ce fichier n'existe pas encore : ce
     script le crée pour ton compte utilisateur uniquement (aucun mot de passe
     administrateur), avec les icônes. RuneCast apparaît alors aussi dans la
     liste des applications.
     Les vrais paquets .rpm et .deb (étapes 38 et 39) installeront eux-mêmes
     ce fichier ; ce script ne sert que pendant le développement.

TR : Wayland'li Linux'ta (Fedora 44), dock bir uygulamanın simgesini ancak bir ".desktop"
     dosyası varsa gösterir. RuneCast kaynak koddan çalıştığında bu dosya henüz yoktur: bu betik
     onu yalnızca senin kullanıcı hesabın için (yönetici parolası olmadan), simgelerle birlikte
     oluşturur. RuneCast ardından uygulama listesinde de görünür. Gerçek .rpm ve .deb paketleri
     (38. ve 39. adımlar) bu dosyayı kendileri kuracak; bu betik yalnızca geliştirme sırasında
     kullanılır.

Usage / Utilisation / Kullanım :
    uv run python tools/install_desktop_entry.py           (install / installer / kur)
    uv run python tools/install_desktop_entry.py --remove  (remove / retirer / kaldır)
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

# EN : The script runs from the project folder: make the RuneCast code
#      importable to read its identifier and icons.
# FR : Le script est lancé depuis le dossier du projet : on rend le code de
#      RuneCast importable pour lire son identifiant et ses icônes.
# TR : Betik proje klasöründen çalışır: kimliğini ve simgelerini okumak için RuneCast kodunu içe
#      aktarılabilir yap.
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from runecast import about  # noqa: E402
from runecast.resources import resource_path  # noqa: E402

# EN : Standard Linux folders for a user's files.
# FR : Dossiers standard de Linux pour les fichiers d'un utilisateur.
# TR : Bir kullanıcının dosyaları için standart Linux klasörleri.
DATA_HOME = Path.home() / ".local" / "share"
DESKTOP_FILE = DATA_HOME / "applications" / f"{about.APP_ID}.desktop"
ICON_THEME_DIR = DATA_HOME / "icons" / "hicolor"
ICON_SIZES = (16, 24, 32, 48, 64, 128, 256)


def desktop_file_content(command: str) -> str:
    """Content of the .desktop file / Contenu du fichier .desktop / .desktop dosyasının içeriği.

    EN : "command" is the command that starts RuneCast: the project's Python
         (.venv folder) during development, "runecast" in the .deb and .rpm
         packages (tools/package_linux.py).
    FR : « command » est la commande qui lance RuneCast : le Python du projet
         (dossier .venv) pendant le développement, « runecast » dans les
         paquets .deb et .rpm (tools/package_linux.py).
    TR : "command", RuneCast'i başlatan komuttur: geliştirme sırasında projenin Python'u (.venv
         klasörü), .deb ve .rpm paketlerinde "runecast" (tools/package_linux.py).
    """
    return (
        "[Desktop Entry]\n"
        "Type=Application\n"
        f"Name={about.APP_NAME}\n"
        "Comment=Video game and utility translation\n"
        "Comment[fr]=Traduction de jeux vidéo et d'utilitaires\n"
        "Comment[tr]=Video oyunu ve yardımcı program çevirisi\n"
        f"Exec={command}\n"
        f"Icon={about.APP_ID}\n"
        "Terminal=false\n"
        "Categories=Utility;\n"
        f"StartupWMClass={about.APP_NAME}\n"
    )


def icon_destination(size: int) -> Path:
    """EN : installed icon location.
    FR : emplacement d'une icône installée.
    TR : kurulu simgenin konumu.
    """
    return ICON_THEME_DIR / f"{size}x{size}" / "apps" / f"{about.APP_ID}.png"


def refresh_caches() -> None:
    """EN : tell the desktop about the changes (if the tools exist).

    FR : prévient le bureau des changements (si les outils existent).

    TR : masaüstüne değişiklikleri bildir (araçlar varsa).
    """
    for command in (
        ["update-desktop-database", str(DESKTOP_FILE.parent)],
        ["gtk-update-icon-cache", "--quiet", "--ignore-theme-index", str(ICON_THEME_DIR)],
    ):
        if shutil.which(command[0]):
            subprocess.run(command, check=False)


def install() -> None:
    """Install .desktop and icons / Installe le fichier .desktop et les icônes /
    .desktop dosyasını ve simgeleri kur.
    """
    DESKTOP_FILE.parent.mkdir(parents=True, exist_ok=True)
    DESKTOP_FILE.write_text(
        desktop_file_content(f'"{sys.executable}" -m runecast'), encoding="utf-8"
    )
    print(f"  OK  {DESKTOP_FILE}")
    for size in ICON_SIZES:
        target = icon_destination(size)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(resource_path("icons", f"runecast-{size}.png"), target)
        print(f"  OK  {target}")
    refresh_caches()


def remove() -> None:
    """Remove only our files / Retire uniquement les fichiers créés par install() /
    Yalnızca bizim dosyalarımızı kaldır.
    """
    for path in (DESKTOP_FILE, *(icon_destination(size) for size in ICON_SIZES)):
        if path.exists():
            path.unlink()
            print(f"  retiré / removed  {path}")
    refresh_caches()


def main(argv: list[str] | None = None) -> int:
    """Script entry point / Point d'entrée du script / Betiğin giriş noktası."""
    if not sys.platform.startswith("linux"):
        print("Ce script ne sert que sous Linux. / This script is for Linux only.")
        return 1
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--remove", action="store_true", help="retirer / remove")
    args = parser.parse_args(argv)
    if args.remove:
        remove()
    else:
        install()
    print("Terminé / Done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
