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

"""Common model of the Settings pages / Modèle commun des pages de Paramètres /
Ayarlar sayfalarının ortak modeli.

EN : Every page of the "Settings" window follows this model. It is kept
     apart so that each large page can have its own file.
FR : Chaque page de la fenêtre « Paramètres » suit ce modèle. Il est rangé
     à part pour que chaque grande page puisse avoir son propre fichier.
TR : "Ayarlar" penceresinin her sayfası bu modeli izler. Büyük her sayfanın kendi dosyası
     olabilsin diye ayrı tutulur.
"""

from PySide6.QtWidgets import QWidget

from runecast.core.settings import Settings


class SettingsPage(QWidget):
    """Common model of the pages / Modèle commun des pages / Sayfaların ortak modeli.

    EN : A page has a title, reads the settings (load) and writes its values
         into them (store). Its texts are (re)set by retranslate(). shutdown()
         is called when the window closes (to stop a running job).
    FR : Une page a un titre, lit les réglages (load) et y écrit ses valeurs
         (store). Ses textes sont (re)posés par retranslate(). shutdown() est
         appelé à la fermeture de la fenêtre (pour arrêter un travail en cours).
    TR : Bir sayfanın bir başlığı vardır, ayarları okur (load) ve değerlerini onlara yazar
         (store). Metinleri retranslate() tarafından (yeniden) ayarlanır. Pencere kapanırken
         shutdown() çağrılır (süren bir işi durdurmak için).
    """

    def title(self) -> str:
        raise NotImplementedError

    def load(self, settings: Settings) -> None:
        raise NotImplementedError

    def store(self, settings: Settings) -> None:
        raise NotImplementedError

    def retranslate(self) -> None:
        """EN : texts of the page. FR : textes de la page. TR : sayfanın metinleri."""

    def shutdown(self) -> None:
        """EN : the window is closing. FR : fermeture de la fenêtre. TR : pencere kapanıyor."""
