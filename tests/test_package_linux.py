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

"""Tests of the Linux package build / Tests de la fabrication des paquets Linux /
Linux paket üretiminin testleri.

EN : Checks the package version numbers and the choice of dependencies,
     without building a real package (GitHub does that).
FR : Vérifie les numéros de version des paquets et le choix des dépendances,
     sans fabriquer de vrai paquet (c'est GitHub qui le fait).
TR : Gerçek bir paket üretmeden (bunu GitHub yapar) paket sürüm numaralarını ve bağımlılık
     seçimini denetler.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import package_linux  # noqa: E402
from runecast import about  # noqa: E402

DPKG_OUTPUT = """lib32z1: /usr/lib32/libz.so.1
zlib1g:amd64: /lib/x86_64-linux-gnu/libz.so.1
zlib1g:amd64: /lib/x86_64-linux-gnu/libz.so.1.2.11
"""


def test_64_bit_owner_is_chosen() -> None:
    """EN : never the 32-bit copy.
    FR : la copie 32 bits n'est jamais choisie.
    TR : asla 32 bit kopya değil.
    """
    assert package_linux.owner_of(DPKG_OUTPUT, "libz.so.1") == "zlib1g"


def test_unknown_library_has_no_owner() -> None:
    """EN : missing library: no package.
    FR : bibliothèque absente : aucun paquet.
    TR : eksik kitaplık: paket yok.
    """
    assert package_linux.owner_of(DPKG_OUTPUT, "libabsent.so.3") is None
    assert package_linux.owner_of("lib32z1: /usr/lib32/libz.so.1\n", "libz.so.1") is None


def test_rpm_requirements_use_library_names() -> None:
    """EN : by soname.
    FR : le .rpm demande les bibliothèques par leur nom.
    TR : kitaplık adına göre.
    """
    assert package_linux.rpm_requirements(["libGL.so.1"]) == ["libGL.so.1()(64bit)"]


def test_test_builds_come_in_order() -> None:
    """EN : each test build comes after the previous one.

    FR : chaque version de test passe devant la précédente.

    TR : her deneme sürümü bir öncekinden sonra geliyor.
    """
    versions = package_linux.package_versions("12")
    assert versions["deb"]["version"] == f"{about.APP_VERSION}~dev12"
    assert versions["rpm"] == {"version": about.APP_VERSION, "release": "0.dev12"}
    assert package_linux.package_versions("")["deb"]["version"] == about.APP_VERSION
