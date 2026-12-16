# SPDX-License-Identifier: GPL-3.0-or-later
#
# RuneCast — traduction de jeux vidéo et d'utilitaires / video game and utility translation
# Copyright (C) 2026 HARPUTOGLU David
# Créé par HARPUTOGLU David, aidé par l'IA / Created by HARPUTOGLU David, assisted by AI
# Contact : kasparof57@gmail.com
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

"""Fabrication des paquets .deb et .rpm / Building the .deb and .rpm packages.

FR : Emballe le dossier fabriqué par PyInstaller (dist/RuneCast) dans un
     paquet .deb (Ubuntu, Mint, Debian, Kali) et un paquet .rpm (Fedora,
     Mageia, openSUSE), avec l'outil nfpm (voir le plan, partie 4.4).
       - RuneCast s'installe dans /opt/runecast, la commande « runecast »
         dans /usr/bin, l'entrée du menu et les icônes aux endroits standard.
       - Les bibliothèques du système dont RuneCast a besoin (X11, OpenGL,
         fontconfig…) sont trouvées automatiquement en lisant les fichiers
         fabriqués, puis déclarées comme dépendances : apt ou dnf les
         installent eux-mêmes.
       - Chaque version de test porte un numéro croissant : réinstaller la
         suivante par-dessus remplace l'ancienne (tes réglages restent dans
         ton dossier personnel).
EN : Wraps the folder built by PyInstaller (dist/RuneCast) into a .deb package
     (Ubuntu, Mint, Debian, Kali) and a .rpm package (Fedora, Mageia,
     openSUSE), with the nfpm tool (see the plan, part 4.4).
       - RuneCast goes into /opt/runecast, the "runecast" command into
         /usr/bin, the menu entry and icons into the standard places.
       - The system libraries RuneCast needs (X11, OpenGL, fontconfig…) are
         found automatically by reading the built files, then declared as
         dependencies: apt or dnf install them by themselves.
       - Each test build has an increasing number: installing the next one
         over it replaces the old one (your settings stay in your home folder).

Utilisation / Usage (sous Linux, après PyInstaller / on Linux, after PyInstaller) :
    uv run python tools/package_linux.py --build-number 12
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from install_desktop_entry import desktop_file_content  # noqa: E402
from runecast import about  # noqa: E402

# FR : Nom du paquet (en minuscules, l'habitude sous Linux).
# EN : Package name (lowercase, the Linux convention).
PACKAGE = "runecast"
INSTALL_DIR = f"/opt/{PACKAGE}"
ICON_SIZES = (16, 22, 24, 32, 48, 64, 128, 256, 512)
ELF_MAGIC = b"\x7fELF"
NEEDED = re.compile(r"\(NEEDED\)\s+Shared library: \[(.+?)\]")
SONAME = re.compile(r"\(SONAME\)\s+Library soname: \[(.+?)\]")


# FR : Description du paquet : la 1re ligne est le résumé affiché par apt et
#      dnf ; puis anglais, français et turc (dans cet ordre, à ta demande).
# EN : Package description: the 1st line is the summary shown by apt and dnf;
#      then English, French and Turkish (in this order, as you asked).
PACKAGE_SUMMARY = "Video game and utility translation"
PACKAGE_DESCRIPTION = f"""{PACKAGE_SUMMARY}
RuneCast translates video games and utilities, local as well as online
(Ren'Py games first). {about.CREDIT_LINE_EN}.

RuneCast traduit les jeux vidéo et les utilitaires, en local comme en ligne
(jeux Ren'Py d'abord). {about.CREDIT_LINE_FR}.

RuneCast, video oyunlarını ve yardımcı programları yerel olarak veya çevrim
içi çevirir (önce Ren'Py oyunları). {about.CREDIT_LINE_TR}."""


def elf_files(folder: Path) -> list[Path]:
    """FR : programmes et bibliothèques du dossier. EN : programs and libraries."""
    found = []
    for path in sorted(folder.rglob("*")):
        if path.is_file() and not path.is_symlink():
            with path.open("rb") as handle:
                if handle.read(4) == ELF_MAGIC:
                    found.append(path)
    return found


def dynamic_section(path: Path) -> str:
    """FR : liste des bibliothèques demandées (outil readelf). EN : via readelf."""
    result = subprocess.run(
        ["readelf", "-d", str(path)], capture_output=True, text=True, check=False
    )
    return result.stdout


def system_libraries(folder: Path) -> list[str]:
    """Bibliothèques à fournir par le système / Libraries the system must provide.

    FR : Toutes celles que les fichiers demandent, moins celles qui sont déjà
         dans le dossier.
    EN : All the ones the files ask for, minus those already in the folder.
    """
    needed: set[str] = set()
    provided = {path.name for path in folder.rglob("*")}
    for path in elf_files(folder):
        section = dynamic_section(path)
        needed.update(NEEDED.findall(section))
        provided.update(SONAME.findall(section))
    return sorted(needed - provided)


# FR : Dossiers des bibliothèques 64 bits sous Debian et Ubuntu. Les machines
#      de fabrication ont aussi des copies 32 bits (lib32, i386) : il ne faut
#      pas les demander.
# EN : 64-bit library folders on Debian and Ubuntu. Build machines also have
#      32-bit copies (lib32, i386): they must not be required.
DEBIAN_64_BIT_FOLDERS = ("/x86_64-linux-gnu/", "/lib64/")


def owner_of(dpkg_output: str, library: str) -> str | None:
    """Paquet 64 bits qui contient « library » / 64-bit package holding "library".

    FR : « dpkg_output » est la réponse de « dpkg -S », une ligne par fichier
         trouvé : « paquet:architecture: /chemin ».
    EN : "dpkg_output" is the answer of "dpkg -S", one line per file found:
         "package:architecture: /path".
    """
    for line in dpkg_output.splitlines():
        package, _, path = line.partition(": ")
        if path.rsplit("/", 1)[-1] == library and any(
            folder in path for folder in DEBIAN_64_BIT_FOLDERS
        ):
            return package.split(":")[0]
    return None


def debian_packages(libraries: list[str]) -> list[str]:
    """Paquets Debian qui fournissent ces bibliothèques / Debian packages providing them.

    FR : Demande à dpkg, sur la machine de fabrication, quel paquet contient
         chaque bibliothèque. Elles doivent donc y être installées.
    EN : Asks dpkg, on the build machine, which package holds each library.
         They must therefore be installed there.
    """
    packages: set[str] = set()
    missing = []
    for library in libraries:
        result = subprocess.run(
            ["dpkg", "-S", library], capture_output=True, text=True, check=False
        )
        owner = owner_of(result.stdout, library)
        if owner:
            packages.add(owner)
        else:
            missing.append(library)
    if missing:
        raise SystemExit(
            "Bibliothèques absentes de la machine de fabrication / Libraries missing on the "
            "build machine: " + ", ".join(missing)
        )
    return sorted(packages)


def rpm_requirements(libraries: list[str]) -> list[str]:
    """FR : dépendances .rpm, par nom de bibliothèque (le plan, partie 4.5).

    EN : .rpm dependencies, by library name (the plan, part 4.5).
    """
    return [f"{library}()(64bit)" for library in libraries]


def package_versions(build_number: str) -> dict[str, dict[str, str]]:
    """Numéros de version des paquets / Package version numbers.

    FR : La version 0.1.18, 12e version de test, devient « 0.1.18~dev12 »
         pour le .deb et « 0.1.18-0.dev12 » pour le .rpm : chaque nouvelle
         version de test passe devant la précédente, et la vraie version
         0.1.18 passera devant toutes ses versions de test.
    EN : Version 0.1.18, 12th test build, becomes "0.1.18~dev12" for the .deb
         and "0.1.18-0.dev12" for the .rpm: each new test build comes after the
         previous one, and the real 0.1.18 release will come after all of them.
    """
    if not build_number:
        return {
            "deb": {"version": about.APP_VERSION, "release": "1"},
            "rpm": {"version": about.APP_VERSION, "release": "1"},
        }
    return {
        "deb": {"version": f"{about.APP_VERSION}~dev{build_number}", "release": "1"},
        "rpm": {"version": about.APP_VERSION, "release": f"0.dev{build_number}"},
    }


def nfpm_config(
    dist: Path, work: Path, packager: str, version: dict[str, str], depends: list[str]
) -> dict:
    """Description du paquet pour nfpm / Package description for nfpm."""
    desktop = work / f"{about.APP_ID}.desktop"
    desktop.write_text(desktop_file_content(PACKAGE), encoding="utf-8")
    contents = [
        {"src": f"{dist}/", "dst": f"{INSTALL_DIR}/", "type": "tree"},
        {"src": f"{INSTALL_DIR}/{PACKAGE}", "dst": f"/usr/bin/{PACKAGE}", "type": "symlink"},
        {"src": str(desktop), "dst": f"/usr/share/applications/{desktop.name}"},
        {"src": str(ROOT / "LICENSE"), "dst": f"/usr/share/licenses/{PACKAGE}/LICENSE"},
    ]
    for size in ICON_SIZES:
        contents.append(
            {
                "src": str(ROOT / "assets" / "icons" / "png" / f"runecast-{size}.png"),
                "dst": f"/usr/share/icons/hicolor/{size}x{size}/apps/{about.APP_ID}.png",
            }
        )
    return {
        "name": PACKAGE,
        "arch": "amd64",
        "platform": "linux",
        "version": version["version"],
        "version_schema": "none",
        "release": version["release"],
        "section": "utils",
        "priority": "optional",
        "maintainer": f"{about.AUTHOR} <{about.CONTACT_EMAIL}>",
        "vendor": about.AUTHOR,
        "homepage": about.REPOSITORY_URL,
        "license": about.LICENSE_SPDX,
        "description": PACKAGE_DESCRIPTION,
        "depends": depends,
        "contents": contents,
        # FR : compression xz : fichiers plus petits à télécharger, lisibles
        #      par toutes les distributions prises en charge.
        # EN : xz compression: smaller files to download, readable by every
        #      supported distribution.
        "deb": {"compression": "xz"},
        "rpm": {"summary": PACKAGE_SUMMARY, "group": "Applications/Text", "compression": "xz"},
    }


def build(dist: Path, output: Path, build_number: str, nfpm: str) -> list[Path]:
    """Fabrique le .deb et le .rpm / Build the .deb and the .rpm."""
    if not (dist / PACKAGE).is_file():
        raise SystemExit(f"Lance d'abord PyInstaller / Run PyInstaller first: {dist / PACKAGE}")
    libraries = system_libraries(dist)
    print("Bibliothèques du système / System libraries:", ", ".join(libraries))
    depends = {"deb": debian_packages(libraries), "rpm": rpm_requirements(libraries)}
    versions = package_versions(build_number)
    output.mkdir(parents=True, exist_ok=True)
    written = []
    with tempfile.TemporaryDirectory(prefix="runecast-nfpm-") as folder:
        work = Path(folder)
        for packager in ("deb", "rpm"):
            config = work / f"nfpm-{packager}.json"
            config.write_text(
                json.dumps(
                    nfpm_config(dist, work, packager, versions[packager], depends[packager]),
                    indent=2,
                ),
                encoding="utf-8",
            )
            target = output / f"{PACKAGE}.{packager}"
            subprocess.run(
                [
                    nfpm,
                    "package",
                    "--config",
                    str(config),
                    "--packager",
                    packager,
                    "--target",
                    str(target),
                ],
                check=True,
            )
            written.append(target)
            print(f"  OK  {target} ({target.stat().st_size / 1e6:.0f} Mo / MB)")
    return written


def main(argv: list[str] | None = None) -> int:
    """Point d'entrée du script / Script entry point."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dist", type=Path, default=ROOT / "dist" / "RuneCast")
    parser.add_argument("--output", type=Path, default=ROOT / "dist" / "packages")
    parser.add_argument("--build-number", default="", help="numéro de la version de test")
    parser.add_argument("--nfpm", default=shutil.which("nfpm") or "nfpm")
    args = parser.parse_args(argv)
    if not sys.platform.startswith("linux"):
        print("Ce script ne sert que sous Linux. / This script is for Linux only.")
        return 1
    build(args.dist.resolve(), args.output.resolve(), args.build_number, args.nfpm)
    return 0


if __name__ == "__main__":
    sys.exit(main())
