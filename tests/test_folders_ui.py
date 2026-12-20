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

"""Folder tests in the interface / Tests des dossiers dans l'interface / Arayüzdeki klasör testleri.

EN : Checks that the window is remembered, the "RuneCast folders" window and
     the data location change, end to end. The questions asked to the user are
     simulated (automatic answers).
FR : Vérifie la mémorisation de la fenêtre, la fenêtre « Dossiers de RuneCast »
     et le changement d'emplacement des données, de bout en bout. Les questions
     posées à l'utilisateur sont simulées (réponses automatiques).
TR : Pencerenin hatırlandığını, "RuneCast klasörleri" penceresini ve veri konumunun
     değiştirilmesini baştan sona denetler. Kullanıcıya sorulan sorular taklit edilir (otomatik
     yanıtlar).
"""

from pathlib import Path

import pytest
from PySide6.QtWidgets import QFileDialog, QMessageBox

from runecast import __main__ as cli
from runecast.core import paths
from runecast.core.logs import stop_file_logging
from runecast.core.settings import Settings, load_settings
from runecast.ui import folders_dialog, main_window

YES = QMessageBox.StandardButton.Yes
NO = QMessageBox.StandardButton.No


@pytest.fixture(autouse=True)
def close_log_files():
    """EN : close the log after each test (Windows refuses to delete an open file).
    FR : ferme le journal après chaque test (Windows refuse d'effacer un
         fichier ouvert).
    TR : her testten sonra günlüğü kapat (Windows açık bir dosyayı silmeyi reddeder).
    """
    yield
    stop_file_logging()


def _answer(monkeypatch: pytest.MonkeyPatch, *answers: QMessageBox.StandardButton) -> list:
    """EN : simulate the user's answers, in order.

    FR : simule les réponses de l'utilisateur, dans l'ordre.

    TR : kullanıcının yanıtlarını sırayla taklit et.
    """
    asked: list[str] = []
    queue = list(answers)

    def question(*args, **kwargs):
        asked.append(args[1])
        return queue.pop(0)

    monkeypatch.setattr(QMessageBox, "question", question)
    for name in ("warning", "critical", "information"):
        monkeypatch.setattr(QMessageBox, name, lambda *a, **k: asked.append(a[1]))
    return asked


def _fill(app_paths: paths.AppPaths) -> None:
    """EN : a few RuneCast files. FR : quelques fichiers RuneCast. TR : birkaç RuneCast dosyası."""
    app_paths.create()
    app_paths.settings_file.write_text('{"theme": "sombre"}', encoding="utf-8")
    (app_paths.data_dir / "historique.db").write_text("historique", encoding="utf-8")


def test_window_size_and_position_are_remembered(qtbot, custom_paths) -> None:
    """EN : window reopens at same size.
    FR : la fenêtre se rouvre à la même taille.
    TR : pencere aynı boyutta yeniden açılıyor.
    """
    window = main_window.MainWindow(custom_paths, Settings())
    qtbot.addWidget(window)
    # EN : a size that fits the tests' virtual screen (800 × 600).
    # FR : taille qui tient dans l'écran virtuel des tests (800 × 600).
    # TR : testlerin sanal ekranına (800 × 600) sığan bir boyut.
    window.resize(800, 520)
    window.show()
    window.close()
    saved = load_settings(custom_paths.settings_file)
    assert saved.window_geometry

    reopened = main_window.MainWindow(custom_paths, saved)
    qtbot.addWidget(reopened)
    assert (reopened.width(), reopened.height()) == (800, 520)


def test_folders_window_shows_the_folders(qtbot, custom_paths) -> None:
    """EN : shows the 4 folders.
    FR : la fenêtre « Dossiers » montre les 4 dossiers.
    TR : 4 klasörü gösteriyor.
    """
    dialog = folders_dialog.FoldersDialog(custom_paths)
    qtbot.addWidget(dialog)
    for name, folder in custom_paths.folders().items():
        assert dialog.path_labels[name].text() == str(folder)
    assert str(custom_paths.root) in dialog.mode_label.text()


def test_portable_mode_hides_location_buttons(qtbot, tmp_path) -> None:
    """EN : in portable mode, the location cannot be changed.

    FR : en mode portable, on ne peut pas changer d'emplacement.

    TR : taşınabilir modda konum değiştirilemez.
    """
    portable = paths.single_folder_paths(tmp_path / "portable", paths.MODE_PORTABLE)
    dialog = folders_dialog.FoldersDialog(portable)
    qtbot.addWidget(dialog)
    assert not dialog.change_button.isVisibleTo(dialog)
    assert not dialog.reset_button.isVisibleTo(dialog)


def test_move_data_copies_verifies_then_deletes_on_request(
    qtbot, monkeypatch, standard_like_paths, custom_paths
) -> None:
    """EN : full location change, with deletion accepted.

    FR : changement d'emplacement complet, avec suppression acceptée.

    TR : silmenin kabul edildiği tam konum değişikliği.
    """
    _fill(standard_like_paths)
    window = main_window.MainWindow(standard_like_paths, Settings())
    qtbot.addWidget(window)
    dialog = folders_dialog.FoldersDialog(standard_like_paths, window)
    qtbot.addWidget(dialog)
    dialog.paths_changed.connect(window.use_paths)
    monkeypatch.setattr(QFileDialog, "getExistingDirectory", lambda *a, **k: str(custom_paths.root))
    # EN : copy? yes; delete? yes
    # FR : copier ? oui ; supprimer ? oui
    # TR : kopyala? evet; sil? evet
    asked = _answer(monkeypatch, YES, YES)

    dialog.choose_folder()

    assert len(asked) == 2
    assert window.paths.mode == paths.MODE_CUSTOM
    assert window.paths.root == custom_paths.root
    assert window.settings.theme == "sombre"
    assert (custom_paths.data_dir / "historique.db").read_text(encoding="utf-8") == "historique"
    assert paths.read_custom_root() == custom_paths.root
    assert not standard_like_paths.settings_file.exists()


def test_old_files_are_kept_when_user_says_no(
    qtbot, monkeypatch, standard_like_paths, custom_paths
) -> None:
    """EN : if the user declines the deletion, the old files stay.

    FR : si l'utilisateur refuse la suppression, les anciens fichiers restent.

    TR : kullanıcı silmeyi reddederse eski dosyalar kalıyor.
    """
    _fill(standard_like_paths)
    dialog = folders_dialog.FoldersDialog(standard_like_paths)
    qtbot.addWidget(dialog)
    _answer(monkeypatch, YES, NO)
    assert dialog.move_data(custom_paths)
    assert standard_like_paths.settings_file.is_file()
    assert custom_paths.settings_file.is_file()


def test_non_empty_folder_is_refused_with_a_message(
    qtbot, monkeypatch, standard_like_paths, custom_paths
) -> None:
    """EN : refused, nothing moves.
    FR : dossier non vide : message, et rien ne bouge.
    TR : reddedildi, hiçbir şey taşınmıyor.
    """
    _fill(standard_like_paths)
    custom_paths.root.mkdir(parents=True)
    (custom_paths.root / "autre-chose.txt").write_text("x", encoding="utf-8")
    dialog = folders_dialog.FoldersDialog(standard_like_paths)
    qtbot.addWidget(dialog)
    asked = _answer(monkeypatch)
    assert not dialog.move_data(custom_paths)
    assert asked == ["Dossier impossible"]
    assert dialog.paths == standard_like_paths


def test_existing_runecast_folder_can_be_reused(
    qtbot, monkeypatch, standard_like_paths, custom_paths
) -> None:
    """EN : an existing RuneCast folder is reused without copying or deleting.

    FR : un dossier RuneCast existant est réutilisé sans copie ni suppression.

    TR : var olan bir RuneCast klasörü kopyalamadan veya silmeden yeniden kullanılıyor.
    """
    _fill(standard_like_paths)
    _fill(custom_paths)
    dialog = folders_dialog.FoldersDialog(standard_like_paths)
    qtbot.addWidget(dialog)
    asked = _answer(monkeypatch, YES)
    assert dialog.move_data(custom_paths)
    assert asked == ["Données déjà présentes"]
    assert standard_like_paths.settings_file.is_file()
    assert dialog.paths.root == custom_paths.root


def test_back_to_standard_location(qtbot, monkeypatch, standard_like_paths, custom_paths) -> None:
    """EN : back to the standard location.
    FR : retour à l'emplacement standard.
    TR : standart konuma dönüş.
    """
    _fill(custom_paths)
    paths.write_custom_root(custom_paths.root)
    dialog = folders_dialog.FoldersDialog(custom_paths)
    qtbot.addWidget(dialog)
    _answer(monkeypatch, YES, YES)
    assert dialog.move_data(standard_like_paths)
    assert paths.read_custom_root() is None
    assert standard_like_paths.settings_file.is_file()
    assert not custom_paths.settings_file.exists()


def test_command_line_paths_option(capsys) -> None:
    """EN : --paths prints the folders.
    FR : « runecast --paths » affiche les dossiers.
    TR : --paths klasörleri yazdırıyor.
    """
    assert cli.main(["--paths", "--portable"]) == 0
    printed = capsys.readouterr().out
    assert "Mode : portable" in printed
    assert str(Path(paths.application_folder() / paths.DEV_PORTABLE_FOLDER)) in printed
