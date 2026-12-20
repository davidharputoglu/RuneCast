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

"""Application icon / Icône de l'application / Uygulama simgesi.

EN : Builds the RuneCast Qt icon from the bundled PNG files, one image per
     size. Qt then picks the most suitable one depending on the place (title
     bar, taskbar, dock) and on the screen resolution.

FR : Construit l'icône Qt de RuneCast à partir des PNG embarqués, une image
     par taille. Qt choisit ensuite la plus adaptée selon l'endroit (barre de
     titre, barre des tâches, dock) et la résolution de l'écran.

TR : Paketle gelen PNG dosyalarından, boyut başına bir resimle RuneCast Qt simgesini oluşturur.
     Qt daha sonra yere (başlık çubuğu, görev çubuğu, dock) ve ekran çözünürlüğüne göre en uygun
     olanı seçer.
"""

from PySide6.QtGui import QIcon

from runecast.resources import resource_path

# EN : Sizes bundled with the application (see tools/make_icons.py).
# FR : Tailles embarquées dans l'application (voir tools/make_icons.py).
# TR : Uygulamayla gelen boyutlar (bkz. tools/make_icons.py).
ICON_SIZES = (16, 24, 32, 48, 64, 128, 256)


def icon_file(size: int) -> str:
    """Path of the PNG for a given size / Chemin du PNG d'une taille donnée /
    Belirli bir boyut için PNG'nin yolu.
    """
    return str(resource_path("icons", f"runecast-{size}.png"))


def app_icon() -> QIcon:
    """Return the full RuneCast icon / Renvoie l'icône complète de RuneCast /
    Tam RuneCast simgesini döndür.
    """
    icon = QIcon()
    for size in ICON_SIZES:
        icon.addFile(icon_file(size))
    return icon
