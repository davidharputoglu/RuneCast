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

"""Resources shipped inside RuneCast / Ressources embarquées dans RuneCast /
RuneCast'in içinde gelen kaynaklar.

EN : This folder holds the files the application needs to run (icons, later
     fonts and translations). They are part of the RuneCast package, so they
     are found both when RuneCast runs from the source code and from an
     installed version. The icons in this folder are built by
     tools/make_icons.py.

FR : Ce dossier contient les fichiers dont l'application a besoin pour
     fonctionner (icônes, plus tard polices et traductions). Ils font partie
     du paquet RuneCast : on les retrouve donc aussi bien quand on lance
     RuneCast depuis le code source que depuis une version installée.
     Les icônes de ce dossier sont fabriquées par tools/make_icons.py.

TR : Bu klasör, uygulamanın çalışması için gereken dosyaları (simgeler, daha sonra yazı tipleri
     ve çeviriler) içerir. RuneCast paketinin bir parçasıdırlar; bu yüzden RuneCast hem kaynak
     koddan hem de kurulu bir sürümden çalıştığında bulunurlar. Bu klasördeki simgeler
     tools/make_icons.py tarafından üretilir.
"""

from importlib.resources import files
from pathlib import Path


def resource_path(*parts: str) -> Path:
    """Path of a resource / Chemin d'une ressource / Bir kaynağın yolu.

    EN : Example: resource_path("icons", "runecast-256.png").
    FR : Exemple : resource_path("icons", "runecast-256.png").
    TR : Örnek: resource_path("icons", "runecast-256.png").
    """
    return Path(str(files(__name__).joinpath(*parts)))
