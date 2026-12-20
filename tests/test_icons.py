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

"""Icon tests / Tests des icônes / Simge testleri.

EN : These tests check that every icon exists, has the right size, and
     really matches the original logo (they are rebuilt in a temporary folder
     and the pixels are compared).
FR : Ces tests vérifient que toutes les icônes existent, qu'elles ont la
     bonne taille, et qu'elles correspondent bien au logo d'origine (on les
     refabrique dans un dossier temporaire et on compare les pixels).
TR : Bu testler her simgenin var olduğunu, doğru boyutta olduğunu ve gerçekten özgün logoya
     uyduğunu denetler (geçici bir klasörde yeniden üretilir ve pikseller karşılaştırılır).
"""

import importlib.util
from pathlib import Path
from types import ModuleType

import pytest
from PIL import Image, ImageChops

# EN : Project main folder. FR : Dossier principal du projet. TR : Projenin ana klasörü.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ICONS_DIR = PROJECT_ROOT / "assets" / "icons"


def _load_make_icons() -> ModuleType:
    """EN : load tools/make_icons.py (it is not a Python package).

    FR : charge tools/make_icons.py (ce n'est pas un paquet Python).

    TR : tools/make_icons.py dosyasını yükle (bir Python paketi değildir).
    """
    path = PROJECT_ROOT / "tools" / "make_icons.py"
    spec = importlib.util.spec_from_file_location("make_icons", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


make_icons = _load_make_icons()


@pytest.mark.parametrize("size", make_icons.LINUX_SIZES)
def test_linux_png_exists_with_the_right_size(size: int) -> None:
    """EN : right PNG size.
    FR : chaque PNG Linux existe et a la bonne taille.
    TR : doğru PNG boyutu.
    """
    with Image.open(ICONS_DIR / "png" / f"runecast-{size}.png") as image:
        assert image.size == (size, size)


def test_windows_ico_contains_every_size() -> None:
    """EN : all .ico sizes.
    FR : le .ico Windows contient toutes les tailles.
    TR : tüm .ico boyutları.
    """
    with Image.open(ICONS_DIR / "runecast.ico") as icon:
        sizes = icon.info["sizes"]
    for size in make_icons.WINDOWS_ICO_SIZES:
        assert (size, size) in sizes


def test_favicon_contains_every_size() -> None:
    """EN : favicon sizes. FR : le favicon contient 16, 32 et 48 px. TR : favicon boyutları."""
    with Image.open(ICONS_DIR / "favicon.ico") as icon:
        sizes = icon.info["sizes"]
    for size in make_icons.FAVICON_SIZES:
        assert (size, size) in sizes


def test_square_logo_is_square_and_large_enough() -> None:
    """EN : the square logo is square and large enough for 512 px.

    FR : le logo carré est carré et assez grand pour 512 px.

    TR : kare logo kare ve 512 piksel için yeterince büyük.
    """
    with Image.open(PROJECT_ROOT / "assets" / "branding" / "runecast-logo-square.png") as logo:
        width, height = logo.size
    assert width == height
    assert width >= max(make_icons.LINUX_SIZES)


def test_square_crop_stays_inside_the_image() -> None:
    """EN : the square never leaves the image, even near an edge.

    FR : le carré ne sort jamais de l'image, même près d'un bord.

    TR : kare, bir kenara yakın olsa bile resmin dışına asla çıkmıyor.
    """
    box = make_icons.square_crop_box((0, 0, 100, 50), (300, 200), 0.12)
    left, top, right, bottom = box
    assert right - left == bottom - top
    assert left >= 0 and top >= 0 and right <= 300 and bottom <= 200


def test_logo_is_found_on_a_dark_background() -> None:
    """EN : on a dark image, the turquoise square is found.

    FR : sur une image sombre, le carré turquoise est bien retrouvé.

    TR : koyu bir resimde turkuaz kare bulunuyor.
    """
    image = Image.new("RGB", (200, 100), (20, 30, 35))
    image.paste((60, 220, 210), (50, 20, 90, 70))
    assert make_icons.find_logo_box(image) == (50, 20, 90, 70)


def test_committed_icons_match_the_original_logo(tmp_path: Path) -> None:
    """EN : the icons in the repository really come from the untouched original logo.

    FR : les icônes du dépôt sont bien issues du logo d'origine, sans retouche.

    TR : depodaki simgeler gerçekten dokunulmamış özgün logodan geliyor.
    """
    make_icons.build_all(root=tmp_path)
    for size in (16, 48, 256, 512):
        name = Path("assets") / "icons" / "png" / f"runecast-{size}.png"
        with Image.open(PROJECT_ROOT / name) as committed, Image.open(tmp_path / name) as rebuilt:
            difference = ImageChops.difference(committed.convert("RGB"), rebuilt.convert("RGB"))
            # EN : a gap of 2 out of 255 is tolerated (rounding between systems).
            # FR : on tolère un écart de 2 sur 255 (arrondis selon le système).
            # TR : 255 üzerinden 2'lik bir fark kabul edilir (sistemler arası yuvarlama).
            assert max(high for _low, high in difference.getextrema()) <= 2
