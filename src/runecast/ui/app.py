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

"""Graphical interface start-up / Démarrage de l'interface graphique / Grafik arayüzün başlatılması.

EN : Chooses the data folders, starts the log, reads the settings, prepares
     the Qt application (name, icon, Windows and Linux identifiers, fonts,
     Turquoise theme, language), opens the main window, then waits until the
     user closes it.

FR : Choisit les dossiers de données, démarre le journal, lit les réglages,
     prépare l'application Qt (nom, icône, identifiants pour Windows et Linux,
     polices, thème Turquoise, langue), ouvre la fenêtre principale, puis
     attend que l'utilisateur la ferme.

TR : Veri klasörlerini seçer, günlüğü başlatır, ayarları okur, Qt uygulamasını hazırlar (ad,
     simge, Windows ve Linux kimlikleri, yazı tipleri, Turkuaz tema, dil), ana pencereyi açar,
     sonra kullanıcı onu kapatana kadar bekler.
"""

import ctypes
import logging
import sys

from PySide6.QtCore import QCoreApplication, QLocale
from PySide6.QtWidgets import QApplication, QMessageBox

from runecast import about
from runecast.core.languages import resolve_language
from runecast.core.logs import (
    log_startup,
    log_uncaught_exceptions,
    set_detailed_log,
    setup_logging,
)
from runecast.core.paths import AppPaths, resolve_paths
from runecast.core.settings import load_settings, save_settings
from runecast.core.themes import DEFAULT_THEME, all_themes, builtin_themes, find_theme
from runecast.engines.chain import MODE_LOCAL
from runecast.engines.online import allow_online_translation
from runecast.ui.fonts import load_fonts
from runecast.ui.i18n import LanguageManager, keep_left_to_right
from runecast.ui.icons import app_icon
from runecast.ui.main_window import MainWindow
from runecast.ui.theme import apply_theme


def _set_windows_taskbar_id() -> None:
    """Right Windows taskbar icon / Icône correcte dans la barre des tâches Windows /
    Doğru Windows görev çubuğu simgesi.

    EN : Without this identifier, Windows would group RuneCast with Python and
         show the Python icon. Does nothing on Linux.
    FR : Sans cet identifiant, Windows regrouperait RuneCast avec Python et
         afficherait l'icône de Python. Ne fait rien sous Linux.
    TR : Bu kimlik olmadan Windows, RuneCast'i Python ile gruplar ve Python simgesini
         gösterirdi. Linux'ta hiçbir şey yapmaz.
    """
    if sys.platform != "win32":
        return
    try:
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
            about.WINDOWS_APP_USER_MODEL_ID
        )
    except (AttributeError, OSError):
        # EN : Very old Windows: carry on without it, this is not blocking.
        # FR : Très ancien Windows : on continue sans, ce n'est pas bloquant.
        # TR : Çok eski Windows: onsuz devam et, bu engelleyici değildir.
        pass


def is_first_launch(paths: AppPaths) -> bool:
    """EN : blank profile (no settings file): the wizard will open.
         Exception: if the chosen data folder is missing (unplugged drive),
         RuneCast uses the standard location this time. This is not a real
         first launch: no wizard.
    FR : profil vierge (aucun fichier de réglages) : l'assistant s'ouvrira.
         Exception : si le dossier de données choisi est introuvable (disque
         débranché), RuneCast utilise l'emplacement standard pour cette fois.
         Ce n'est pas un vrai premier lancement : pas d'assistant.
    TR : boş profil (ayarlar dosyası yok): sihirbaz açılır.
         İstisna: seçilen veri klasörü bulunamıyorsa (çıkarılmış disk),
         RuneCast bu seferlik standart konumu kullanır. Bu gerçek bir ilk
         açılış değildir: sihirbaz yok.
    """
    if paths.unavailable_custom_root is not None:
        return False
    return not paths.settings_file.exists()


def create_application(argv: list[str] | None = None) -> QApplication:
    """Create and configure the Qt app / Crée et configure l'application Qt /
    Qt uygulamasını oluştur ve yapılandır.
    """
    _set_windows_taskbar_id()

    # EN : Qt accepts a single application per program: reuse the existing one
    #      (happens during automatic tests).
    # FR : Qt n'accepte qu'une seule application par programme : on réutilise
    #      celle qui existe déjà (cas des tests automatiques).
    # TR : Qt program başına tek bir uygulama kabul eder: var olanı yeniden kullan (otomatik
    #      testler sırasında olur).
    app = QApplication.instance() or QApplication(argv if argv is not None else sys.argv)
    app.setApplicationName(about.APP_NAME)
    app.setApplicationDisplayName(about.APP_NAME)
    app.setApplicationVersion(about.APP_VERSION)
    app.setOrganizationName(about.AUTHOR)
    # EN : On Linux (Wayland), links the window to the RuneCast .desktop file,
    #      which lets the dock display the right icon.
    # FR : Sous Linux (Wayland), relie la fenêtre au fichier .desktop de
    #      RuneCast, ce qui permet au dock d'afficher la bonne icône.
    # TR : Linux'ta (Wayland) pencereyi RuneCast .desktop dosyasına bağlar; bu da dock'un doğru
    #      simgeyi göstermesini sağlar.
    app.setDesktopFileName(about.APP_ID)
    app.setWindowIcon(app_icon())
    load_fonts(app)
    # EN : default theme; the one chosen by the user is applied afterwards.
    # FR : thème par défaut ; celui choisi par l'utilisateur est appliqué ensuite.
    # TR : varsayılan tema; kullanıcının seçtiği tema ardından uygulanır.
    apply_theme(app, builtin_themes()[DEFAULT_THEME])
    return app


def run(argv: list[str] | None = None, portable: bool = False) -> int:
    """Start RuneCast with its window / Lance RuneCast avec sa fenêtre /
    RuneCast'i penceresiyle başlat.

    EN : "portable=True" matches the "--portable" option. Returns Qt's exit
         code (0 = all good).
    FR : « portable=True » correspond à l'option « --portable ». Renvoie le
         code de sortie de Qt (0 = tout va bien).
    TR : "portable=True", "--portable" seçeneğine karşılık gelir. Qt'nin çıkış kodunu döndürür
         (0 = her şey yolunda).
    """
    # EN : 1. Folders, log and settings.
    # FR : 1. Dossiers, journal et réglages.
    # TR : 1. Klasörler, günlük ve ayarlar.
    paths = resolve_paths(force_portable=portable)
    paths.create()
    setup_logging(paths.log_dir)
    log_uncaught_exceptions()
    log_startup(paths)
    first_launch = is_first_launch(paths)
    settings = load_settings(paths.settings_file)
    set_detailed_log(settings.detailed_log)
    # EN : local mode: no connection to a translation service (step 17).
    # FR : mode local : aucune connexion vers un service de traduction (étape 17).
    # TR : yerel mod: bir çeviri hizmetine hiçbir bağlantı yok (17. adım).
    allow_online_translation(settings.translation_mode != MODE_LOCAL)
    # EN : save right away so the file exists from the first launch.
    # FR : on enregistre tout de suite : le fichier existe dès le 1er lancement.
    # TR : dosya ilk açılıştan itibaren var olsun diye hemen kaydet.
    save_settings(settings, paths.settings_file)

    # EN : 2. Interface. FR : 2. Interface. TR : 2. Arayüz.
    app = create_application(argv)
    apply_theme(app, find_theme(settings.theme, all_themes(paths.config_dir)))
    languages = LanguageManager(app)
    languages.apply(resolve_language(settings.interface_language, QLocale.system().name()))
    window = MainWindow(paths, settings, languages)
    window.show()
    if first_launch:
        window.show_first_run_wizard()
    if paths.unavailable_custom_root is not None:
        # EN : the chosen folder is missing (e.g. unplugged drive): warn the user.
        # FR : le dossier choisi est introuvable (ex. disque débranché) : on prévient.
        # TR : seçilen klasör bulunamıyor (örn. çıkarılmış disk): kullanıcıyı uyar.
        QMessageBox.warning(
            window,
            QCoreApplication.translate("App", "Dossier introuvable"),
            QCoreApplication.translate(
                "App",
                "Le dossier choisi pour les données est introuvable :\n{folder}\n\n"
                "RuneCast utilise l'emplacement standard pour cette fois. "
                "Rebranche le disque puis relance RuneCast.",
            ).format(folder=keep_left_to_right(paths.unavailable_custom_root)),
        )
    exit_code = app.exec()
    logging.getLogger("runecast").info("Fermeture / Exit (code %s)", exit_code)
    return exit_code
