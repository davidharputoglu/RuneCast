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

"""Bundled fonts / Polices embarquées / Paketle gelen yazı tipleri.

EN : RuneCast ships its own fonts, Noto Sans and Noto Sans Arabic (free SIL
     Open Font License, OFL-*.txt files). They contain every letter of the
     interface languages: extended Latin, Cyrillic and Arabic (including
     Uyghur letters). The interface therefore looks the same on Windows and
     Linux, and no letter shows up as an empty box.

FR : RuneCast embarque ses propres polices, Noto Sans et Noto Sans Arabic
     (licence libre SIL Open Font License, fichiers OFL-*.txt). Elles
     contiennent toutes les lettres des langues de l'interface : latin
     étendu (ə, ğ, ı, ş, ň…), cyrillique (қ, ң, ү, ө…) et arabe (y compris
     les lettres ouïghoures). Ainsi, l'interface est identique sous Windows et
     sous Linux, et aucune lettre ne s'affiche en carré vide.

TR : RuneCast kendi yazı tipleriyle gelir: Noto Sans ve Noto Sans Arabic (ücretsiz SIL Open Font
     License, OFL-*.txt dosyaları). Arayüz dillerinin tüm harflerini içerirler: genişletilmiş
     Latin, Kiril ve Arap (Uygur harfleri dahil). Böylece arayüz Windows'ta ve Linux'ta aynı
     görünür ve hiçbir harf boş bir kutu olarak çıkmaz.
"""

import logging

from PySide6.QtGui import QFont, QFontDatabase
from PySide6.QtWidgets import QApplication

from runecast.resources import resource_path

logger = logging.getLogger(__name__)

# EN : Bundled font files.
# FR : Fichiers de polices embarqués.
# TR : Paketle gelen yazı tipi dosyaları.
FONT_FILES = (
    "NotoSans-Regular.ttf",
    "NotoSans-Bold.ttf",
    "NotoSansArabic-Regular.ttf",
    "NotoSansArabic-Bold.ttf",
)

# EN : Order of preference: Noto Sans for Latin and Cyrillic, then Noto Sans
#      Arabic for Arabic (Qt moves to the next one automatically).
# FR : Ordre de préférence : Noto Sans pour le latin et le cyrillique, puis
#      Noto Sans Arabic pour l'arabe (Qt passe à la suivante automatiquement).
# TR : Tercih sırası: Latin ve Kiril için Noto Sans, sonra Arapça için Noto Sans Arabic (Qt
#      otomatik olarak bir sonrakine geçer).
FONT_FAMILIES = ["Noto Sans", "Noto Sans Arabic"]


def load_fonts(app: QApplication) -> list[str]:
    """Load the fonts and apply them / Charge les polices et les applique /
    Yazı tiplerini yükle ve uygula.

    EN : Returns the names of the loaded families. The size stays the system
         one, to respect the user's accessibility settings.
    FR : Renvoie les noms des familles chargées. La taille reste celle du
         système, pour respecter les réglages d'accessibilité de l'utilisateur.
    TR : Yüklenen ailelerin adlarını döndürür. Kullanıcının erişilebilirlik ayarlarına uymak
         için boyut sistemin boyutu olarak kalır.
    """
    loaded: set[str] = set()
    for name in FONT_FILES:
        font_id = QFontDatabase.addApplicationFont(str(resource_path("fonts", name)))
        if font_id == -1:
            logger.error("Police non chargée / Font not loaded: %s", name)
            continue
        loaded.update(QFontDatabase.applicationFontFamilies(font_id))
    font = QFont(app.font())
    font.setFamilies(FONT_FAMILIES)
    app.setFont(font)
    return sorted(loaded)
