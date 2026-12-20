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

"""Theme tests / Tests des thèmes / Tema testleri.

EN : Checks the 4 built-in themes (complete, readable per the WCAG standard),
     detection of incorrect theme files, and live theme switching from the
     View menu.
FR : Vérifie les 4 thèmes intégrés (complets, lisibles selon la norme WCAG),
     la détection des fichiers de thème incorrects, et le changement de thème
     en direct depuis le menu Affichage.
TR : 4 yerleşik temayı (eksiksiz, WCAG standardına göre okunabilir), hatalı tema dosyalarının
     algılanmasını ve Görünüm menüsünden canlı tema değişimini denetler.
"""

import gc
import json
from pathlib import Path

import pytest
from PySide6.QtGui import QPalette
from PySide6.QtWidgets import QApplication, QCheckBox

from runecast.core import themes
from runecast.core.settings import Settings
from runecast.ui import main_window
from runecast.ui.theme import THEME_PROPERTY, apply_theme

BUILTIN = themes.builtin_themes()


@pytest.fixture
def back_to_turquoise(qapp: QApplication):
    """EN : restore Turquoise after the test.
    FR : remet le thème Turquoise après le test.
    TR : testten sonra Turkuaz'ı geri getir.
    """
    yield
    apply_theme(qapp, BUILTIN[themes.DEFAULT_THEME])


def test_the_four_builtin_themes_exist() -> None:
    """EN : the 4 themes, in order.
    FR : Turquoise, Noir, Sombre et Clair, dans cet ordre.
    TR : 4 tema, sırayla.
    """
    assert list(BUILTIN) == ["turquoise", "noir", "sombre", "clair"]
    assert themes.DEFAULT_THEME == "turquoise"
    assert all(theme.builtin for theme in BUILTIN.values())
    assert not BUILTIN["clair"].dark
    assert BUILTIN["turquoise"].dark and BUILTIN["noir"].dark and BUILTIN["sombre"].dark


@pytest.mark.parametrize("theme_id", themes.BUILTIN_THEME_IDS)
def test_builtin_themes_are_readable(theme_id: str) -> None:
    """EN : text, links and selection are easily readable (contrast ≥ 4.5).

    FR : texte, liens et sélection sont bien lisibles (contraste ≥ 4,5).

    TR : metin, bağlantılar ve seçim kolayca okunuyor (karşıtlık ≥ 4,5).
    """
    colors = BUILTIN[theme_id].colors
    for foreground, background in (
        ("text", "window"),
        ("text", "base"),
        ("text", "surface"),
        ("link", "base"),
        ("link", "window"),
        ("highlighted_text", "highlight"),
        ("placeholder", "base"),
    ):
        ratio = themes.contrast_ratio(colors[foreground], colors[background])
        assert ratio >= 4.5, (theme_id, foreground, background, round(ratio, 2))


def test_contrast_ratio_reference_values() -> None:
    """EN : reference values of the standard.
    FR : valeurs de référence de la norme.
    TR : standardın başvuru değerleri.
    """
    assert themes.contrast_ratio("#000000", "#FFFFFF") == pytest.approx(21.0)
    assert themes.contrast_ratio("#777777", "#777777") == pytest.approx(1.0)


def _valid_data() -> dict:
    """EN : content of a valid theme.
    FR : contenu d'un thème correct.
    TR : geçerli bir temanın içeriği.
    """
    turquoise = BUILTIN["turquoise"]
    return {
        "format": themes.THEME_FORMAT,
        "id": "mon-theme",
        "name": "Mon thème",
        "dark": True,
        "colors": dict(turquoise.colors),
    }


def test_valid_theme_file_is_read(tmp_path: Path) -> None:
    """EN : a valid theme is read. FR : un thème correct est lu. TR : geçerli bir tema okunuyor."""
    path = tmp_path / "mon-theme.json"
    path.write_text(json.dumps(_valid_data()), encoding="utf-8")
    theme = themes.load_theme_file(path)
    assert theme.id == "mon-theme" and theme.name == "Mon thème" and not theme.builtin


@pytest.mark.parametrize(
    "broken",
    [
        {"format": 99},
        {"id": "Pas Valide"},
        {"name": ""},
        {"dark": "oui"},
        {"colors": "rouge"},
    ],
)
def test_wrong_theme_is_refused(broken: dict) -> None:
    """EN : refused with a reason.
    FR : un thème incorrect est refusé avec une explication.
    TR : bir nedenle reddediliyor.
    """
    data = _valid_data() | broken
    with pytest.raises(themes.ThemeError):
        themes.theme_from_dict(data)


def test_theme_with_bad_colour_is_refused() -> None:
    """EN : a badly written colour is refused.
    FR : une couleur mal écrite est refusée.
    TR : kötü yazılmış bir renk reddediliyor.
    """
    data = _valid_data()
    data["colors"]["text"] = "blanc"
    with pytest.raises(themes.ThemeError, match="text"):
        themes.theme_from_dict(data)


def test_unknown_theme_falls_back_to_turquoise() -> None:
    """EN : unknown theme: Turquoise.
    FR : thème inconnu : Turquoise.
    TR : bilinmeyen tema: Turkuaz.
    """
    assert themes.find_theme("n-existe-pas", BUILTIN).id == "turquoise"


@pytest.mark.parametrize("theme_id", themes.BUILTIN_THEME_IDS)
def test_menu_switches_theme_live_and_saves_it(
    qtbot, custom_paths, qapp, back_to_turquoise, theme_id: str
) -> None:
    """EN : the View → Theme menu switches the theme immediately and saves it.

    FR : le menu Affichage → Thème change le thème aussitôt et l'enregistre.

    TR : Görünüm → Tema menüsü temayı hemen değiştiriyor ve kaydediyor.
    """
    window = main_window.MainWindow(custom_paths, Settings())
    qtbot.addWidget(window)
    window.theme_actions[theme_id].trigger()

    expected = BUILTIN[theme_id].colors["window"].lower()
    assert qapp.palette().color(QPalette.ColorRole.Window).name() == expected
    assert qapp.property(THEME_PROPERTY) == theme_id
    saved = json.loads(custom_paths.settings_file.read_text(encoding="utf-8"))
    assert saved["theme"] == theme_id
    assert window.theme_actions[theme_id].isChecked()


def test_theme_menu_names_are_translated(qtbot, custom_paths) -> None:
    """EN : theme names are displayed (in French by default).

    FR : les noms des thèmes s'affichent (en français par défaut).

    TR : tema adları gösteriliyor (varsayılan olarak Fransızca).
    """
    window = main_window.MainWindow(custom_paths, Settings())
    qtbot.addWidget(window)
    names = [window.theme_actions[t].text() for t in themes.BUILTIN_THEME_IDS]
    assert names == ["Turquoise", "Noir", "Sombre", "Clair"]
    assert window.theme_actions["turquoise"].isChecked()


@pytest.mark.parametrize("theme_id", themes.BUILTIN_THEME_IDS)
def test_check_boxes_are_visible(qtbot, qapp, back_to_turquoise, theme_id: str) -> None:
    """EN : the outline of an empty check box is clearly visible on every theme
         (with Fusion alone, it disappeared on the Black theme).
    FR : le contour d'une case à cocher vide se voit bien sur chaque thème
         (avec Fusion seul, il disparaissait sur le thème Noir).
    TR : boş bir onay kutusunun kenar çizgisi her temada açıkça görünüyor (yalnızca Fusion ile
         Siyah temada kayboluyordu).
    """
    theme = BUILTIN[theme_id]
    apply_theme(qapp, theme)
    # EN : the style must stay alive even after a memory clean-up.
    # FR : le style doit rester en vie même après un nettoyage de la mémoire.
    # TR : stil bir bellek temizliğinden sonra bile canlı kalmalı.
    gc.collect()
    # EN : no text: box only
    # FR : sans texte : on ne mesure que la case
    # TR : metin yok: yalnızca kutu
    box = QCheckBox()
    qtbot.addWidget(box)
    box.show()
    image = box.grab().toImage()
    background = theme.colors["window"]
    best = max(
        themes.contrast_ratio(image.pixelColor(x, y).name(), background)
        for x in range(image.width())
        for y in range(image.height())
    )
    assert best >= 3.0, (theme_id, round(best, 2))
