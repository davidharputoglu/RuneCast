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

"""Interface language switching / Changement de langue de l'interface /
Arayüz dilinin değiştirilmesi.

EN : Loads the RuneCast translations and Qt's own ones ("Yes", "Cancel"
     buttons, folder selection windows…), sets the writing direction
     (right-to-left for Arabic) and notifies every window, which translates
     itself immediately, without restarting.

FR : Charge les traductions de RuneCast et celles de Qt (boutons « Oui »,
     « Annuler », fenêtres de choix de dossier…), règle le sens d'écriture
     (de droite à gauche pour l'arabe) et prévient toutes les fenêtres, qui se
     traduisent aussitôt, sans redémarrer.

TR : RuneCast çevirilerini ve Qt'nin kendi çevirilerini ("Evet", "İptal" düğmeleri, klasör seçme
     pencereleri…) yükler, yazı yönünü ayarlar (Arapça için sağdan sola) ve her pencereye haber
     verir; pencereler yeniden başlatmadan hemen kendilerini çevirir.
"""

import logging

from PySide6.QtCore import QCoreApplication, QEvent, QLibraryInfo, QLocale, Qt, QTranslator
from PySide6.QtWidgets import QApplication

from runecast.core.languages import LANGUAGES, SOURCE_LANGUAGE
from runecast.resources import resource_path

logger = logging.getLogger(__name__)


def keep_left_to_right(text: object) -> str:
    """Keep paths readable / Garde un chemin ou une adresse lisible dans une phrase arabe /
    Yolları okunabilir tut.

    EN : In a right-to-left sentence (Arabic, Uyghur), a path such as
         "C:\\Games\\RuneCast" or an e-mail address would be displayed out of
         order. The Unicode "left-to-right isolate" characters (U+2066 … U+2069)
         display it correctly, in every language.
    FR : Dans une phrase écrite de droite à gauche (arabe, ouïghour), un chemin
         comme « C:\\Jeux\\RuneCast » ou une adresse e-mail serait affiché dans
         le désordre. Les caractères Unicode « isolement gauche-à-droite »
         (U+2066 … U+2069) l'affichent correctement, dans toutes les langues.
    TR : Sağdan sola yazılan bir cümlede (Arapça, Uygurca) "C:\\Oyunlar\\RuneCast" gibi bir yol
         veya bir e-posta adresi karışık sırayla görüntülenirdi. Unicode "soldan sağa yalıtım"
         karakterleri (U+2066 … U+2069) onu her dilde doğru gösterir.
    """
    return f"\u2066{text}\u2069"


def translation_file(code: str) -> str:
    """EN : RuneCast compiled translation file for a language.

    FR : fichier de traduction compilé de RuneCast pour une langue.

    TR : bir dil için RuneCast'in derlenmiş çeviri dosyası.
    """
    return str(resource_path("translations", f"runecast_{code}.qm"))


class LanguageManager:
    """Manages the interface language / Gère la langue de l'interface / Arayüz dilini yönetir."""

    def __init__(self, app: QApplication) -> None:
        self.app = app
        self.current = SOURCE_LANGUAGE
        self._translators: list[QTranslator] = []

    def apply(self, code: str) -> None:
        """Switch the interface to "code" / Passe l'interface dans la langue « code » /
        Arayüzü "code" diline geçir.
        """
        language = LANGUAGES[code]

        # EN : 1. Remove the previous translations.
        # FR : 1. On retire les traductions précédentes.
        # TR : 1. Önceki çevirileri kaldır.
        for translator in self._translators:
            self.app.removeTranslator(translator)
        self._translators.clear()

        # EN : 2. Qt's own translations (standard buttons, etc.).
        # FR : 2. Traductions de Qt lui-même (boutons standard, etc.).
        # TR : 2. Qt'nin kendi çevirileri (standart düğmeler vb.).
        qt_folder = QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath)
        self._load(f"qtbase_{code}", qt_folder)

        # EN : 3. RuneCast translations (except French, the code's language).
        # FR : 3. Traductions de RuneCast (sauf en français, la langue du code).
        # TR : 3. RuneCast çevirileri (kodun dili olan Fransızca hariç).
        if code != SOURCE_LANGUAGE:
            self._load_file(translation_file(code))

        # EN : 4. Writing direction and number and date format.
        # FR : 4. Sens d'écriture et format des nombres et dates.
        # TR : 4. Yazı yönü ile sayı ve tarih biçimi.
        direction = (
            Qt.LayoutDirection.RightToLeft
            if language.right_to_left
            else Qt.LayoutDirection.LeftToRight
        )
        self.app.setLayoutDirection(direction)
        QLocale.setDefault(QLocale(code))

        # EN : 5. Qt notifies windows with a "language changed" message; deliver
        #      it right away so that the display follows immediately.
        # FR : 5. Qt prévient les fenêtres par un message « la langue a changé » ;
        #      on le délivre tout de suite pour que l'affichage suive aussitôt.
        # TR : 5. Qt pencerelere "dil değişti" iletisiyle haber verir; görüntü hemen uysun diye
        #      onu hemen ilet.
        QCoreApplication.sendPostedEvents(None, QEvent.Type.LanguageChange)
        self.current = code
        logger.info("Langue de l'interface / Interface language: %s", code)

    def _load(self, name: str, folder: str) -> None:
        """EN : load a Qt translation.
        FR : charge une traduction de Qt si elle existe.
        TR : bir Qt çevirisi yükle.
        """
        translator = QTranslator(self.app)
        if translator.load(name, folder):
            self.app.installTranslator(translator)
            self._translators.append(translator)

    def _load_file(self, path: str) -> None:
        """EN : load a RuneCast file.
        FR : charge un fichier de traduction de RuneCast.
        TR : bir RuneCast dosyası yükle.
        """
        translator = QTranslator(self.app)
        if translator.load(path):
            self.app.installTranslator(translator)
            self._translators.append(translator)
        else:
            logger.error("Traduction introuvable / Translation not found: %s", path)


def format_size(size: int) -> str:
    """Readable size in the chosen language / Taille lisible dans la langue choisie /
    Seçilen dilde okunabilir boyut.

    EN : "11,8 Mo" in French, "11.8 MB" in English, "١١٫٨ م.ب" in Arabic.
    FR : « 11,8 Mo » en français, « 11.8 MB » en anglais, « ١١٫٨ م.ب » en arabe.
    TR : Fransızcada "11,8 Mo", İngilizcede "11.8 MB", Arapçada "١١٫٨ م.ب".
    """
    return QLocale().formattedDataSize(size, 1, QLocale.DataSizeFormat.DataSizeTraditionalFormat)


# EN : Names written by hand when Qt's does not fit (Qt says "American
#      English" and "español de España"), or to tell apart the two
#      Portugueses and the two Chineses.
# FR : Noms écrits à la main quand celui de Qt ne convient pas (Qt dit
#      « American English » et « español de España »), ou pour distinguer
#      les deux portugais et les deux chinois.
# TR : Qt'ninki uymadığında (Qt "American English" ve "español de España" der) veya iki
#      Portekizceyi ve iki Çinceyi ayırt etmek için elle yazılan adlar.
_LANGUAGE_NAMES = {
    "en": "English",
    "es": "Español",
    "pt": "Português (Portugal)",
    "pt-BR": "Português (Brasil)",
    "zh": "简体中文",
    "zh-Hant": "繁體中文",
}


def language_name(code: str, fallback: str = "") -> str:
    """A language's own name / Nom d'une langue, écrit dans cette langue / Bir dilin kendi adı.

    EN : "fr" → "Français", "ar" → "العربية", "kk" → "Қазақ тілі". Everyone
         thus recognises their language, whatever the interface language.
         "fallback" is used when Qt does not know the language.
    FR : « fr » → « Français », « ar » → « العربية », « kk » → « Қазақ тілі ».
         Chacun reconnaît ainsi sa langue, quelle que soit la langue de
         l'interface. « fallback » sert si Qt ne connaît pas la langue.
    TR : "fr" → "Français", "ar" → "العربية", "kk" → "Қазақ тілі". Böylece herkes, arayüz dili
         ne olursa olsun kendi dilini tanır. "fallback", Qt dili tanımadığında kullanılır.
    """
    if code in _LANGUAGE_NAMES:
        return _LANGUAGE_NAMES[code]
    locale = QLocale(code.replace("-", "_"))
    name = locale.nativeLanguageName() if locale.language() != QLocale.Language.C else ""
    name = name or fallback or code
    return name[:1].upper() + name[1:]
