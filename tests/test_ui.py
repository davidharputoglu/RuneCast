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

"""Tests for the first window / Tests de la première fenêtre / İlk pencerenin testleri.

EN : Checks the main window (title, icon, real menus), the "About" window
     (mandatory mentions) and the Turquoise theme.
FR : Vérifie la fenêtre principale (titre, icône, menus réels), la fenêtre
     « À propos » (mentions obligatoires) et le thème Turquoise.
TR : Ana pencereyi (başlık, simge, gerçek menüler), "Hakkında" penceresini (zorunlu bilgiler) ve
     Turkuaz temayı denetler.
"""

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QPalette
from PySide6.QtWidgets import QApplication, QLabel, QMenu

from runecast import __main__ as cli
from runecast import about
from runecast.core.settings import Settings
from runecast.core.themes import builtin_themes
from runecast.resources import resource_path
from runecast.ui import about_dialog, app, icons, main_window, theme


def _new_window(qtbot, app_paths) -> main_window.MainWindow:
    """EN : main window with temporary folders.

    FR : fenêtre principale avec des dossiers temporaires.

    TR : geçici klasörlerle ana pencere.
    """
    window = main_window.MainWindow(app_paths, Settings())
    qtbot.addWidget(window)
    return window


def _is_connected(action: QAction) -> bool:
    """EN : is the action wired to a real function?

    FR : l'action est-elle reliée à une vraie fonction ?

    TR : eylem gerçek bir işleve bağlı mı?
    """
    meta = action.metaObject()
    signal = meta.method(meta.indexOfSignal("triggered(bool)"))
    return action.isSignalConnected(signal)


def test_runtime_icons_are_bundled() -> None:
    """EN : icons are bundled.
    FR : les icônes sont bien dans le paquet.
    TR : simgeler paketle geliyor.
    """
    for size in icons.ICON_SIZES:
        assert resource_path("icons", f"runecast-{size}.png").is_file()


def test_app_icon_has_every_size(qapp: QApplication) -> None:
    """EN : icon has every size.
    FR : l'icône contient toutes les tailles.
    TR : simgede her boyut var.
    """
    icon = icons.app_icon()
    assert not icon.isNull()
    available = {size.width() for size in icon.availableSizes()}
    assert set(icons.ICON_SIZES) <= available


def test_main_window_title_and_icon(qtbot, custom_paths) -> None:
    """EN : title and icon. FR : titre avec la version, et icône présente. TR : başlık ve simge."""
    window = _new_window(qtbot, custom_paths)
    assert window.windowTitle() == f"RuneCast {about.APP_VERSION}"
    assert not window.windowIcon().isNull()


def test_welcome_screen_text_is_readable(qtbot, custom_paths) -> None:
    """EN : no HTML code shown by mistake (e.g. "&#x27;" instead of "'").

    FR : aucun code HTML visible par erreur (ex. « &#x27; » au lieu de « ' »).

    TR : yanlışlıkla gösterilen HTML kodu yok (örn. "'" yerine "&#x27;").
    """
    window = _new_window(qtbot, custom_paths)
    for label in window.centralWidget().findChildren(QLabel):
        if label.textFormat() == Qt.TextFormat.PlainText:
            assert "&#" not in label.text() and "&amp;" not in label.text()
    texts = " ".join(label.text() for label in window.centralWidget().findChildren(QLabel))
    assert "L'ouverture des jeux" in texts


def test_menus_have_no_dummy_entry(qtbot, custom_paths) -> None:
    """EN : every menu entry is enabled and wired to a function.

    FR : chaque entrée de menu est active et reliée à une fonction.

    TR : her menü girişi etkin ve bir işleve bağlı.
    """
    window = _new_window(qtbot, custom_paths)
    menus = window.findChildren(QMenu)
    assert {menu.objectName() for menu in menus} >= {
        "fileMenu",
        "viewMenu",
        "languageMenu",
        "themeMenu",
        "helpMenu",
    }
    for menu in menus:
        for action in menu.actions():
            # EN : separators and submenus (e.g. "Language") are not commands.
            # FR : séparateurs et sous-menus (ex. « Langue ») ne sont pas des commandes.
            # TR : ayırıcılar ve alt menüler (örn. "Dil") komut değildir.
            if action.isSeparator() or action.menu() is not None:
                continue
            assert action.isEnabled(), action.text()
            assert _is_connected(action), action.text()


def test_quit_closes_the_window(qtbot, custom_paths) -> None:
    """EN : "Quit" closes the window.
    FR : « Quitter » ferme la fenêtre.
    TR : "Çık" pencereyi kapatıyor.
    """
    window = _new_window(qtbot, custom_paths)
    window.show()
    window.quit_action.trigger()
    assert not window.isVisible()


def test_about_menu_opens_the_about_window(qtbot, monkeypatch, custom_paths) -> None:
    """EN : the "About" menu opens the right window.

    FR : le menu « À propos » ouvre la bonne fenêtre.

    TR : "Hakkında" menüsü doğru pencereyi açıyor.
    """
    opened = []
    monkeypatch.setattr(about_dialog.AboutDialog, "exec", lambda self: opened.append(self) or 0)
    window = _new_window(qtbot, custom_paths)
    window.about_action.trigger()
    assert len(opened) == 1
    assert isinstance(opened[0], about_dialog.AboutDialog)


def test_about_window_shows_every_mandatory_mention(qtbot) -> None:
    """EN : the "About" window shows every mandatory mention.

    FR : la fenêtre « À propos » affiche toutes les mentions obligatoires.

    TR : "Hakkında" penceresi her zorunlu bilgiyi gösteriyor.
    """
    dialog = about_dialog.AboutDialog()
    qtbot.addWidget(dialog)
    text = dialog.plain_text()
    for expected in (
        about.APP_NAME,
        about.APP_VERSION,
        about.CREDIT_LINE_FR,
        about.CREDIT_LINE_EN,
        about.CONTACT_EMAIL,
        about.LICENSE_SPDX,
        about.REPOSITORY_URL,
    ):
        assert expected in text


def test_turquoise_theme_is_applied(qapp: QApplication) -> None:
    """EN : Turquoise theme is applied.
    FR : le thème Turquoise est appliqué.
    TR : Turkuaz tema uygulanmış.
    """
    app.create_application()
    turquoise = builtin_themes()["turquoise"]
    assert qapp.property(theme.THEME_PROPERTY) == "turquoise"
    assert turquoise.colors["accent"] in qapp.styleSheet()
    window_color = qapp.palette().color(QPalette.ColorRole.Window).name()
    assert window_color.lower() == turquoise.colors["window"].lower()
    assert qapp.desktopFileName() == about.APP_ID


def test_command_line_without_option_opens_the_window(monkeypatch) -> None:
    """EN : "runecast" without an option starts the interface.

    FR : « runecast » sans option lance l'interface.

    TR : seçeneksiz "runecast" arayüzü başlatıyor.
    """
    calls = []
    monkeypatch.setattr(app, "run", lambda **options: calls.append(options) or 0)
    assert cli.main([]) == 0
    assert calls == [{"portable": False}]
    assert cli.main(["--portable"]) == 0
    assert calls[-1] == {"portable": True}
