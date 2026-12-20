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

"""RuneCast main window / Fenêtre principale de RuneCast / RuneCast ana penceresi.

EN : Main window: title, icon, "File" (Settings, Quit), "View" (language,
     theme, full screen) and "Help" (folders, log, report a problem, About)
     menus, and a welcome screen. It reopens with the same size and position
     as when it was last closed (adjustable), and switches language or theme
     immediately when asked.
     Rule from the specification: no dummy element. Every menu shown therefore
     really does something (an automatic test checks it); the other menus
     will come with their features.

FR : Fenêtre principale : titre, icône, menus « Fichier » (Paramètres,
     Quitter), « Affichage » (langue, thème, plein écran) et « Aide »
     (dossiers, journal, signaler un problème, À propos), et un écran
     d'accueil. Elle se rouvre à la même taille et à la même place qu'à la
     dernière fermeture (réglable), et change aussitôt de langue ou de thème
     quand on le demande. Règle du cahier des charges : aucun élément
     factice. Chaque menu présent fait donc vraiment quelque chose (un test
     automatique le vérifie) ; les autres menus arriveront avec leurs
     fonctions.

TR : Ana pencere: başlık, simge, "Dosya" (Ayarlar, Çık), "Görünüm" (dil, tema, tam ekran) ve
     "Yardım" (klasörler, günlük, sorun bildir, Hakkında) menüleri ve bir karşılama ekranı. Son
     kapatıldığındaki boyut ve konumla yeniden açılır (ayarlanabilir) ve istendiğinde dili veya
     temayı hemen değiştirir. Şartname kuralı: göstermelik öğe yok. Bu nedenle gösterilen her
     menü gerçekten bir şey yapar (bir otomatik test bunu denetler); diğer menüler
     özellikleriyle birlikte gelecek.
"""

import logging
from html import escape

from PySide6.QtCore import QByteArray, QEvent, QLocale, Qt, QUrl
from PySide6.QtGui import QAction, QActionGroup, QCloseEvent, QDesktopServices, QKeySequence
from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QMenu,
    QMessageBox,
    QVBoxLayout,
    QWidget,
)

from runecast import about
from runecast.core.languages import LANGUAGES, SYSTEM_LANGUAGE, resolve_language
from runecast.core.logs import set_detailed_log
from runecast.core.paths import AppPaths
from runecast.core.settings import Settings, load_settings, save_settings
from runecast.core.themes import DEFAULT_THEME, Theme, all_themes, find_theme
from runecast.engines.chain import MODE_LOCAL, build_chain
from runecast.engines.online import allow_online_translation
from runecast.ui.about_dialog import AboutDialog
from runecast.ui.first_run import FirstRunWizard
from runecast.ui.folders_dialog import FoldersDialog, open_folder
from runecast.ui.glossary_dialog import GlossaryDialog
from runecast.ui.i18n import LanguageManager, keep_left_to_right
from runecast.ui.icons import app_icon
from runecast.ui.settings_dialog import SettingsDialog
from runecast.ui.theme import apply_theme
from runecast.ui.theme_editor import ThemeEditorDialog

logger = logging.getLogger(__name__)

# EN : Window size when opened, and minimum size (in pixels).
# FR : Taille de la fenêtre à l'ouverture, et taille minimale (en pixels).
# TR : Açılıştaki pencere boyutu ve en küçük boyut (piksel).
DEFAULT_SIZE = (1000, 650)
MINIMUM_SIZE = (800, 500)


class MainWindow(QMainWindow):
    """Main window / Fenêtre principale / Ana pencere."""

    def __init__(
        self,
        paths: AppPaths,
        settings: Settings,
        languages: LanguageManager | None = None,
    ) -> None:
        super().__init__()
        # EN : RuneCast folders, settings and languages.
        # FR : dossiers, réglages et langues de RuneCast.
        # TR : RuneCast klasörleri, ayarları ve dilleri.
        self.paths = paths
        self.settings = settings
        self.languages = languages or LanguageManager(QApplication.instance())
        # EN : available themes: the 4 built-in ones then the custom themes.
        # FR : thèmes disponibles : les 4 intégrés puis les thèmes personnels.
        # TR : mevcut temalar: 4 yerleşik tema, sonra özel temalar.
        self.themes: dict[str, Theme] = all_themes(paths.config_dir)
        self.setObjectName("mainWindow")
        self.setWindowTitle(f"{about.APP_NAME} {about.APP_VERSION_LABEL}")
        self.setWindowIcon(app_icon())
        self.resize(*DEFAULT_SIZE)
        self.setMinimumSize(*MINIMUM_SIZE)

        self._create_actions()
        self._create_menus()
        self.setCentralWidget(self._create_welcome_screen())
        self.retranslate()
        self._restore_geometry()

    # ------------------------------------------------------------------
    # EN : Building (no text: texts are set by retranslate)
    # FR : Construction (sans texte : les textes sont posés par retranslate)
    # TR : Oluşturma (metin yok: metinleri retranslate koyar)
    # ------------------------------------------------------------------
    def _create_actions(self) -> None:
        # EN : Quit the application (Ctrl+Q on Windows and Linux alike).
        # FR : Quitter l'application (Ctrl+Q sur Windows comme sur Linux).
        # TR : Uygulamadan çık (Windows'ta ve Linux'ta aynı şekilde Ctrl+Q).
        self.quit_action = QAction(self)
        self.quit_action.setShortcut(QKeySequence("Ctrl+Q"))
        self.quit_action.triggered.connect(self.close)

        # EN : Open the "Settings" window (Ctrl+comma).
        # FR : Ouvrir la fenêtre « Paramètres » (Ctrl+virgule).
        # TR : "Ayarlar" penceresini aç (Ctrl+virgül).
        self.settings_action = QAction(self)
        self.settings_action.setShortcut(QKeySequence("Ctrl+,"))
        self.settings_action.triggered.connect(self.show_settings)

        # EN : Full screen (F11 key), and back to normal.
        # FR : Plein écran (touche F11), et retour à la normale.
        # TR : Tam ekran (F11 tuşu) ve normale dönüş.
        self.full_screen_action = QAction(self)
        self.full_screen_action.setCheckable(True)
        self.full_screen_action.setShortcut(QKeySequence("F11"))
        self.full_screen_action.toggled.connect(self.set_full_screen)

        # EN : Open the log folder (to attach when reporting a problem).
        # FR : Ouvrir le dossier du journal (à joindre pour signaler un problème).
        # TR : Günlük klasörünü aç (sorun bildirirken eklemek için).
        self.open_log_action = QAction(self)
        self.open_log_action.triggered.connect(self.open_log_folder)

        # EN : Report a problem: opens the project's GitHub page.
        # FR : Signaler un problème : ouvre la page GitHub du projet.
        # TR : Sorun bildir: projenin GitHub sayfasını açar.
        self.report_problem_action = QAction(self)
        self.report_problem_action.triggered.connect(self.report_problem)

        # EN : Run the first-launch wizard again (step 19).
        # FR : Relancer l'assistant de premier lancement (étape 19).
        # TR : İlk açılış sihirbazını yeniden çalıştır (19. adım).
        self.first_run_action = QAction(self)
        self.first_run_action.triggered.connect(self.show_first_run_wizard)

        # EN : Open the "Glossaries" window (step 18).
        # FR : Ouvrir la fenêtre « Glossaires » (étape 18).
        # TR : "Sözlükler" penceresini aç (18. adım).
        self.glossaries_action = QAction(self)
        self.glossaries_action.triggered.connect(self.show_glossaries)

        # EN : Open the "RuneCast folders" window.
        # FR : Ouvrir la fenêtre « Dossiers de RuneCast ».
        # TR : "RuneCast klasörleri" penceresini aç.
        self.folders_action = QAction(self)
        self.folders_action.triggered.connect(self.show_folders)

        # EN : Open the "About RuneCast" window.
        # FR : Ouvrir la fenêtre « À propos de RuneCast ».
        # TR : "RuneCast Hakkında" penceresini aç.
        self.about_action = QAction(self)
        self.about_action.triggered.connect(self.show_about)

        # EN : Official Qt window: tells the user that RuneCast uses Qt (LGPL
        #      license), as the Qt license asks.
        # FR : Fenêtre officielle de Qt : informe l'utilisateur que RuneCast
        #      utilise Qt (licence LGPL), comme la licence de Qt le demande.
        # TR : Resmî Qt penceresi: Qt lisansının istediği gibi, kullanıcıya RuneCast'in Qt (LGPL
        #      lisansı) kullandığını söyler.
        self.about_qt_action = QAction(self)
        self.about_qt_action.triggered.connect(QApplication.aboutQt)

        # EN : Language choice: "system language", then one entry per available
        #      language, written in its own language. Only one can be checked.
        # FR : Choix de la langue : « langue du système », puis une entrée par
        #      langue disponible, écrite dans sa propre langue. Une seule peut
        #      être cochée à la fois.
        # TR : Dil seçimi: "sistem dili", sonra mevcut her dil için kendi dilinde yazılmış bir
        #      giriş. Yalnızca biri işaretlenebilir.
        self.language_group = QActionGroup(self)
        self.language_group.setExclusive(True)
        self.language_actions: dict[str, QAction] = {}
        for code in [SYSTEM_LANGUAGE, *LANGUAGES]:
            action = QAction(self)
            action.setCheckable(True)
            action.setData(code)
            action.triggered.connect(lambda _checked=False, c=code: self.change_language(c))
            self.language_group.addAction(action)
            self.language_actions[code] = action
        current = self.settings.interface_language
        self.language_actions.get(current, self.language_actions[SYSTEM_LANGUAGE]).setChecked(True)

        # EN : Theme choice: one entry per theme, only one checked. Entries are
        #      (re)created by _rebuild_theme_menu, because the list changes
        #      when a custom theme is created, imported or deleted.
        # FR : Choix du thème : une entrée par thème, une seule cochée. Les
        #      entrées sont (re)créées par _rebuild_theme_menu, car la liste
        #      change quand on crée, importe ou supprime un thème personnel.
        # TR : Tema seçimi: tema başına bir giriş, yalnızca biri işaretli. Girişler
        #      _rebuild_theme_menu tarafından (yeniden) oluşturulur, çünkü bir özel tema
        #      oluşturulduğunda, içe aktarıldığında veya silindiğinde liste değişir.
        self.theme_group = QActionGroup(self)
        self.theme_group.setExclusive(True)
        self.theme_actions: dict[str, QAction] = {}

        # EN : Open the custom theme editor.
        # FR : Ouvrir l'éditeur de thèmes personnels.
        # TR : Özel tema düzenleyicisini aç.
        self.manage_themes_action = QAction(self)
        self.manage_themes_action.triggered.connect(self.show_theme_editor)

    def _create_menus(self) -> None:
        self.file_menu = self.menuBar().addMenu("")
        self.file_menu.setObjectName("fileMenu")
        self.file_menu.addAction(self.settings_action)
        self.file_menu.addSeparator()
        self.file_menu.addAction(self.quit_action)

        self.view_menu = self.menuBar().addMenu("")
        self.view_menu.setObjectName("viewMenu")
        self.language_menu = QMenu(self)
        self.language_menu.setObjectName("languageMenu")
        system_action = self.language_actions[SYSTEM_LANGUAGE]
        self.language_menu.addAction(system_action)
        self.language_menu.addSeparator()
        for code in LANGUAGES:
            self.language_menu.addAction(self.language_actions[code])
        self.view_menu.addMenu(self.language_menu)
        self.theme_menu = QMenu(self)
        self.theme_menu.setObjectName("themeMenu")
        self._rebuild_theme_menu()
        self.view_menu.addMenu(self.theme_menu)
        self.view_menu.addSeparator()
        self.view_menu.addAction(self.full_screen_action)

        self.tools_menu = self.menuBar().addMenu("")
        self.tools_menu.setObjectName("toolsMenu")
        self.tools_menu.addAction(self.glossaries_action)

        self.help_menu = self.menuBar().addMenu("")
        self.help_menu.setObjectName("helpMenu")
        self.help_menu.addAction(self.first_run_action)
        self.help_menu.addAction(self.folders_action)
        self.help_menu.addAction(self.open_log_action)
        self.help_menu.addAction(self.report_problem_action)
        self.help_menu.addSeparator()
        self.help_menu.addAction(self.about_action)
        self.help_menu.addAction(self.about_qt_action)

    def _rebuild_theme_menu(self) -> None:
        """(Re)build the Theme menu / (Re)construit le menu Thème / Tema menüsünü (yeniden) oluştur.

        EN : Built-in themes, then custom themes, then "Manage themes…".
        FR : Thèmes intégrés, puis thèmes personnels, puis « Gérer les thèmes… ».
        TR : Yerleşik temalar, sonra özel temalar, sonra "Temaları yönet…".
        """
        for action in self.theme_actions.values():
            self.theme_group.removeAction(action)
            action.deleteLater()
        self.theme_actions = {}
        self.theme_menu.clear()
        builtin = [theme for theme in self.themes.values() if theme.builtin]
        custom = [theme for theme in self.themes.values() if not theme.builtin]
        for group in (builtin, custom):
            if group and self.theme_actions:
                self.theme_menu.addSeparator()
            for theme in group:
                action = QAction(self)
                action.setCheckable(True)
                action.setData(theme.id)
                action.triggered.connect(lambda _checked=False, t=theme.id: self.change_theme(t))
                self.theme_group.addAction(action)
                self.theme_menu.addAction(action)
                self.theme_actions[theme.id] = action
        self.theme_menu.addSeparator()
        self.theme_menu.addAction(self.manage_themes_action)
        self.theme_actions[find_theme(self.settings.theme, self.themes).id].setChecked(True)
        self._retranslate_theme_menu()

    def _create_welcome_screen(self) -> QWidget:
        logo = QLabel()
        logo.setPixmap(app_icon().pixmap(128, 128))
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.welcome_title = QLabel()
        self.welcome_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # EN : Plain texts (no formatting): displayed as they are.
        # FR : Textes simples (sans mise en forme) : affichés tels quels.
        # TR : Düz metinler (biçimlendirme yok): olduğu gibi gösterilir.
        self.welcome_version = QLabel()
        self.welcome_version.setTextFormat(Qt.TextFormat.PlainText)
        self.welcome_version.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.welcome_message = QLabel()
        self.welcome_message.setTextFormat(Qt.TextFormat.PlainText)
        self.welcome_message.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.welcome_message.setWordWrap(True)

        screen = QWidget()
        screen.setObjectName("welcomeScreen")
        layout = QVBoxLayout(screen)
        layout.addStretch()
        for widget in (logo, self.welcome_title, self.welcome_version, self.welcome_message):
            layout.addWidget(widget)
        layout.addStretch()
        return screen

    # ------------------------------------------------------------------
    # EN : Displayed texts (in the chosen language)
    # FR : Textes affichés (dans la langue choisie)
    # TR : Görüntülenen metinler (seçilen dilde)
    # ------------------------------------------------------------------
    def retranslate(self) -> None:
        """EN : (re)set every text in the current language.

        FR : (re)pose tous les textes dans la langue actuelle.

        TR : tüm metinleri geçerli dilde (yeniden) ayarla.
        """
        self.file_menu.setTitle(self.tr("&Fichier"))
        self.view_menu.setTitle(self.tr("&Affichage"))
        self.tools_menu.setTitle(self.tr("&Outils"))
        self.help_menu.setTitle(self.tr("&Aide"))
        self.glossaries_action.setText(self.tr("&Glossaires…"))
        self.first_run_action.setText(self.tr("Assistant de premier &lancement…"))
        self.language_menu.setTitle(self.tr("&Langue de l'interface"))
        self.theme_menu.setTitle(self.tr("&Thème"))
        self._retranslate_theme_menu()
        self.quit_action.setText(self.tr("&Quitter"))
        self.settings_action.setText(self.tr("&Paramètres…"))
        self.full_screen_action.setText(self.tr("&Plein écran"))
        self.open_log_action.setText(self.tr("Ouvrir le dossier du &journal"))
        self.report_problem_action.setText(self.tr("&Signaler un problème…"))
        self.folders_action.setText(self.tr("&Dossiers de RuneCast…"))
        self.about_action.setText(self.tr("À &propos de RuneCast…"))
        self.about_qt_action.setText(self.tr("À propos de &Qt…"))
        self.language_actions[SYSTEM_LANGUAGE].setText(self.tr("Langue du système"))
        for code, language in LANGUAGES.items():
            # EN : each language keeps its own name ("English", "العربية"…).
            # FR : chaque langue garde son propre nom (« English », « العربية »…).
            # TR : her dil kendi adını korur ("English", "العربية"…).
            self.language_actions[code].setText(language.native_name)

        # EN : the text is translated separately, then formatted (title).
        # FR : le texte est traduit à part, puis mis en forme (titre).
        # TR : metin ayrı olarak çevrilir, sonra biçimlendirilir (başlık).
        title = self.tr("Bienvenue dans RuneCast")
        self.welcome_title.setText(f"<h1>{escape(title)}</h1>")
        self.welcome_version.setText(
            self.tr("Version {version}").format(version=about.APP_VERSION_LABEL)
        )
        self.welcome_message.setText(
            self.tr(
                "La fenêtre principale est prête. L'ouverture des jeux et "
                "la traduction arriveront dans les prochaines étapes."
            )
        )

    def _retranslate_theme_menu(self) -> None:
        """EN : texts of the Theme menu.
        FR : textes du menu Thème.
        TR : Tema menüsünün metinleri.
        """
        for theme_id, action in self.theme_actions.items():
            action.setText(self.theme_name(self.themes[theme_id]))
        self.manage_themes_action.setText(self.tr("&Gérer les thèmes…"))

    def changeEvent(self, event: QEvent) -> None:  # noqa: N802 (name required by Qt / nom imposé par Qt / Qt'nin zorunlu kıldığı ad)
        """EN : Qt signals language changes here.
        FR : Qt prévient ici quand la langue change.
        TR : Qt dil değişikliklerini buraya bildirir.
        """
        if event.type() == QEvent.Type.LanguageChange:
            self.retranslate()
        super().changeEvent(event)

    def theme_name(self, theme: Theme) -> str:
        """EN : display name of a theme, translated for built-in themes.

        FR : nom affiché d'un thème, traduit pour les thèmes intégrés.

        TR : bir temanın görünen adı, yerleşik temalar için çevrilmiş.
        """
        builtin_names = {
            "turquoise": self.tr("Turquoise"),
            "noir": self.tr("Noir"),
            "sombre": self.tr("Sombre"),
            "clair": self.tr("Clair"),
        }
        if theme.builtin and theme.id in builtin_names:
            return builtin_names[theme.id]
        return theme.name

    def save(self) -> None:
        """EN : save the settings (an error is logged, without blocking).

        FR : enregistre les réglages (une erreur est notée, sans bloquer).

        TR : ayarları kaydet (bir hata engellemeden günlüğe yazılır).
        """
        try:
            save_settings(self.settings, self.paths.settings_file)
        except OSError:
            logger.exception("Impossible d'enregistrer les réglages / Cannot save settings")

    def change_theme(self, theme_id: str) -> None:
        """Change the theme / Change le thème / Temayı değiştir.

        EN : The new theme applies immediately and the choice is saved.
        FR : Le nouveau thème s'applique tout de suite et le choix est enregistré.
        TR : Yeni tema hemen uygulanır ve seçim kaydedilir.
        """
        theme = find_theme(theme_id, self.themes)
        self.settings.theme = theme.id
        apply_theme(QApplication.instance(), theme)
        self.theme_actions[theme.id].setChecked(True)
        self.save()

    def reload_themes(self) -> None:
        """Re-read the themes / Relit les thèmes / Temaları yeniden oku.

        EN : Called when a custom theme was created, changed, imported or
             deleted. If the active theme was changed, its new colours apply
             at once; if it was deleted, the Turquoise theme comes back.
        FR : Appelé quand un thème personnel a été créé, modifié, importé ou
             supprimé. Si le thème actif a été modifié, ses nouvelles couleurs
             s'appliquent aussitôt ; s'il a été supprimé, on revient au thème
             Turquoise.
        TR : Bir özel tema oluşturulduğunda, değiştirildiğinde, içe aktarıldığında veya
             silindiğinde çağrılır. Etkin tema değiştirildiyse yeni renkleri hemen uygulanır;
             silindiyse Turkuaz tema geri gelir.
        """
        self.themes = all_themes(self.paths.config_dir)
        if self.settings.theme in self.themes:
            apply_theme(QApplication.instance(), self.themes[self.settings.theme])
        else:
            self.change_theme(DEFAULT_THEME)
        self._rebuild_theme_menu()

    def change_language(self, code: str) -> None:
        """Change the interface language / Change la langue de l'interface / Arayüz dilini değiştir.

        EN : empty "code" = follow the system language. The choice is saved
             right away.
        FR : « code » vide = suivre la langue du système. Le choix est
             enregistré aussitôt.
        TR : boş "code" = sistemin dilini izle. Seçim hemen kaydedilir.
        """
        self.settings.interface_language = code
        self.language_actions.get(code, self.language_actions[SYSTEM_LANGUAGE]).setChecked(True)
        self.languages.apply(resolve_language(code, QLocale.system().name()))
        self.save()

    def apply_settings(self, new: Settings) -> None:
        """Apply the Settings window / Applique les réglages de la fenêtre « Paramètres » /
        Ayarlar penceresini uygula.

        EN : Only what changed is applied, then everything is saved.
        FR : Seul ce qui a changé est appliqué, puis tout est enregistré.
        TR : Yalnızca değişen uygulanır, sonra her şey kaydedilir.
        """
        self.settings.remember_window = new.remember_window
        self.settings.local_threads = new.local_threads
        self.settings.local_beam_size = new.local_beam_size
        self.settings.nllb_license_accepted = new.nllb_license_accepted
        self.settings.engine_order = new.engine_order
        self.settings.engines_enabled = new.engines_enabled
        self.settings.engine_options = new.engine_options
        if new.translation_mode != self.settings.translation_mode:
            self.settings.translation_mode = new.translation_mode
            allow_online_translation(new.translation_mode != MODE_LOCAL)
        if new.detailed_log != self.settings.detailed_log:
            self.settings.detailed_log = new.detailed_log
            set_detailed_log(new.detailed_log)
            logger.info("Journal détaillé / Detailed log: %s", new.detailed_log)
        if new.theme != self.settings.theme:
            self.change_theme(new.theme)
        if new.interface_language != self.settings.interface_language:
            self.change_language(new.interface_language)
        self.save()

    def set_full_screen(self, full_screen: bool) -> None:
        """EN : full screen on or off.
        FR : passe en plein écran ou revient à la normale.
        TR : tam ekran açık veya kapalı.
        """
        if full_screen:
            self.showFullScreen()
        else:
            self.showNormal()

    def open_log_folder(self) -> None:
        """EN : open the log folder. FR : ouvre le dossier du journal. TR : günlük klasörünü aç."""
        if not open_folder(self.paths.log_dir):
            self._cannot_open(str(self.paths.log_dir))

    def report_problem(self) -> None:
        """EN : open the project's "Issues" page on GitHub, in the browser.

        FR : ouvre la page « Issues » du projet sur GitHub, dans le navigateur.

        TR : projenin GitHub'daki "Issues" sayfasını tarayıcıda aç.
        """
        if not QDesktopServices.openUrl(QUrl(about.ISSUES_URL)):
            self._cannot_open(about.ISSUES_URL)

    def _cannot_open(self, target: str) -> None:
        """EN : the system could not open a folder or an address.

        FR : le système n'a pas pu ouvrir un dossier ou une adresse.

        TR : sistem bir klasörü veya adresi açamadı.
        """
        QMessageBox.warning(
            self,
            self.tr("Ouverture impossible"),
            self.tr("Le système n'a pas pu ouvrir :\n{target}").format(
                target=keep_left_to_right(target)
            ),
        )

    # ------------------------------------------------------------------
    # EN : Secondary windows / FR : Fenêtres secondaires / TR : İkincil pencereler
    # ------------------------------------------------------------------
    def show_about(self) -> None:
        """Open the "About" window / Ouvre la fenêtre « À propos » / "Hakkında" penceresini aç."""
        AboutDialog(self).exec()

    def show_folders(self, parent: QWidget | None = None) -> None:
        """Open the "Folders" window / Ouvre la fenêtre « Dossiers » /
        "Klasörler" penceresini aç.
        """
        dialog = FoldersDialog(self.paths, parent or self)
        dialog.paths_changed.connect(self.use_paths)
        dialog.exec()

    def show_first_run_wizard(self) -> None:
        """First-launch wizard / Assistant de premier lancement / İlk açılış sihirbazı.

        EN : Language and theme apply during the wizard; the translation mode
             is saved at the end (closing early keeps the choices already made).
        FR : Langue et thème s'appliquent pendant l'assistant ; le mode de
             traduction est enregistré à la fin (même si on ferme avant la
             dernière page, les choix déjà faits restent).
        TR : Dil ve tema sihirbaz sırasında uygulanır; çeviri modu sonunda kaydedilir (erken
             kapatmak, zaten yapılmış seçimleri korur).
        """
        wizard = FirstRunWizard(self.paths, self.settings, self.themes, self.theme_name, self)
        wizard.language_chosen.connect(self.change_language)
        wizard.theme_chosen.connect(self.change_theme)
        wizard.nllb_license_accepted.connect(self._record_nllb_license)
        if wizard.exec() == FirstRunWizard.DialogCode.Accepted:
            self.settings.translation_mode = wizard.mode()
            allow_online_translation(wizard.mode() != MODE_LOCAL)
            logger.info("Assistant terminé / Wizard finished: mode %s", wizard.mode())
        self.save()

    def show_glossaries(self) -> None:
        """Open the "Glossaries" window / Ouvre la fenêtre « Glossaires » /
        "Sözlükler" penceresini aç.
        """
        GlossaryDialog(
            self.paths.config_dir, lambda: build_chain(self.settings, self.paths), self
        ).exec()

    def show_settings(self) -> None:
        """Open the "Settings" window / Ouvre la fenêtre « Paramètres » /
        "Ayarlar" penceresini aç.
        """
        self.create_settings_dialog().exec()

    def create_settings_dialog(self) -> SettingsDialog:
        """EN : prepare the "Settings" window, connected to this window.

        FR : prépare la fenêtre « Paramètres », reliée à cette fenêtre.

        TR : bu pencereye bağlı "Ayarlar" penceresini hazırla.
        """
        dialog = SettingsDialog(self.settings, self.themes, self.paths, self.theme_name, self)
        dialog.applied.connect(self.apply_settings)
        dialog.general_page.manage_themes_button.clicked.connect(
            lambda: self._manage_themes_from(dialog)
        )
        dialog.folders_page.manage_folders_button.clicked.connect(
            lambda: self._manage_folders_from(dialog)
        )
        dialog.folders_page.open_log_button.clicked.connect(self.open_log_folder)
        dialog.models_page.nllb_license_accepted.connect(self._record_nllb_license)
        return dialog

    def _record_nllb_license(self, date: str) -> None:
        """EN : record the NLLB license acceptance at once (and in the log).

        FR : note tout de suite l'acceptation de la licence NLLB (et dans le journal).

        TR : NLLB lisansının kabulünü hemen kaydet (günlüğe de).
        """
        self.settings.nllb_license_accepted = date
        logger.info("Licence NLLB-200 acceptée / NLLB-200 license accepted: %s", date)
        self.save()

    def _manage_themes_from(self, dialog: SettingsDialog) -> None:
        """EN : from the Settings.
        FR : « Gérer les thèmes… » depuis les Paramètres.
        TR : Ayarlar'dan.
        """
        self.show_theme_editor(parent=dialog)
        dialog.general_page.set_themes(self.themes, self.settings.theme)

    def _manage_folders_from(self, dialog: SettingsDialog) -> None:
        """EN : from the Settings.
        FR : « Gérer les dossiers… » depuis les Paramètres.
        TR : Ayarlar'dan.
        """
        self.show_folders(parent=dialog)
        dialog.folders_page.show_paths(self.paths)
        dialog.cache_page.show_paths(self.paths)
        dialog.models_page.show_paths(self.paths)
        dialog.engines_page.show_paths(self.paths)
        dialog.translation_page.show_paths(self.paths)
        dialog.load(self.settings)

    def show_theme_editor(self, parent: QWidget | None = None) -> None:
        """Open the theme editor / Ouvre l'éditeur de thèmes / Tema düzenleyicisini aç."""
        dialog = ThemeEditorDialog(self.paths.config_dir, self.settings.theme, parent or self)
        dialog.themes_changed.connect(self.reload_themes)
        dialog.theme_chosen.connect(self._use_chosen_theme)
        dialog.exec()

    def _use_chosen_theme(self, theme_id: str) -> None:
        """EN : "Use this theme" in the editor.
        FR : « Utiliser ce thème » dans l'éditeur.
        TR : düzenleyicideki "Bu temayı kullan".
        """
        self.change_theme(theme_id)

    def use_paths(self, paths: AppPaths) -> None:
        """EN : the data moved to another folder: follow the new folder.
             Settings are re-read from the new location so that data already
             there is never overwritten.
        FR : les données ont changé de dossier : on suit le nouveau dossier.
             Les réglages sont relus depuis le nouvel emplacement, pour ne
             jamais écraser des données déjà présentes là-bas.
        TR : veriler başka bir klasöre taşındı: yeni klasörü izle.
             Ayarlar yeni konumdan yeniden okunur; böylece orada zaten var
             olan veriler asla üzerine yazılmaz.
        """
        self.paths = paths
        if paths.settings_file.is_file():
            self.settings = load_settings(paths.settings_file)
        # EN : custom themes are stored with the settings.
        # FR : les thèmes personnels sont rangés avec les réglages.
        # TR : özel temalar ayarlarla birlikte saklanır.
        self.reload_themes()

    # ------------------------------------------------------------------
    # EN : Remembered size and position
    # FR : Taille et position mémorisées
    # TR : Hatırlanan boyut ve konum
    # ------------------------------------------------------------------
    def _restore_geometry(self) -> None:
        """EN : put the window back to its last size and position.

        FR : remet la fenêtre à sa dernière taille et place.

        TR : pencereyi son boyutuna ve konumuna geri getir.
        """
        if not self.settings.remember_window or not self.settings.window_geometry:
            return
        geometry = QByteArray.fromBase64(self.settings.window_geometry.encode("ascii"))
        if not self.restoreGeometry(geometry):
            logger.warning("Position de fenêtre illisible / Unreadable window position")
        self.full_screen_action.setChecked(self.isFullScreen())

    def closeEvent(self, event: QCloseEvent) -> None:  # noqa: N802 (name required by Qt / nom imposé par Qt / Qt'nin zorunlu kıldığı ad)
        """EN : on close, remember the size and position, then save.

        FR : à la fermeture, mémorise la taille et la place, puis enregistre.

        TR : kapanırken boyutu ve konumu hatırla, sonra kaydet.
        """
        if self.settings.remember_window:
            self.settings.window_geometry = bytes(self.saveGeometry().toBase64()).decode("ascii")
        else:
            self.settings.window_geometry = ""
        self.save()
        super().closeEvent(event)
