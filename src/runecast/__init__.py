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

"""video game and utility translation / RuneCast : traduction de jeux vidéo et d'utilitaires /
video oyunu ve yardımcı program çevirisi.

EN : RuneCast main package. For now it holds the version number, the "About"
     information, the resources (icons) and the user interface ("ui" folder).
     The other parts (core, translation engines, game formats) will be added
     step by step, as planned in docs/PLAN-V1.md.

FR : Paquet principal de RuneCast. Il contient pour l'instant le numéro de
     version, les informations « À propos », les ressources (icônes) et
     l'interface (dossier « ui »). Les autres parties (cœur, moteurs de
     traduction, formats de jeux) seront ajoutées étape par étape, comme
     prévu dans docs/PLAN-V1.md.

TR : RuneCast ana paketi. Şimdilik sürüm numarasını, "Hakkında" bilgilerini, kaynakları
     (simgeler) ve kullanıcı arayüzünü ("ui" klasörü) içerir. Diğer bölümler (çekirdek, çeviri
     motorları, oyun biçimleri) docs/PLAN-V1.md'de planlandığı gibi adım adım eklenecek.
"""

# EN : Single source of truth for the project version. pyproject.toml reads it
#      from here so it is written in one place only. Numbering rule (see
#      CHANGELOG.md): the first two numbers (currently "0.1") are decided by
#      the author, HARPUTOGLU David, and by him only; the last number goes up
#      with each validated step or fix (0.1.0 → 0.1.1 → 0.1.2…).
# FR : Numéro de version unique du projet. Il est aussi lu par pyproject.toml,
#      pour n'être écrit qu'à un seul endroit. Règle de numérotation (voir
#      CHANGELOG.md) : les deux premiers chiffres (aujourd'hui « 0.1 ») sont
#      décidés par l'auteur, HARPUTOGLU David, et seulement par lui ; le
#      dernier chiffre augmente à chaque étape validée ou correctif
#      (0.1.0 → 0.1.1 → 0.1.2…).
# TR : Proje sürümünün tek doğru kaynağı. pyproject.toml onu buradan okur; böylece tek bir yerde
#      yazılır. Numaralandırma kuralı (bkz. CHANGELOG.md): ilk iki sayıya (şu an "0.1") yalnızca
#      yazar HARPUTOGLU David karar verir; son sayı her onaylanan adımda veya düzeltmede artar
#      (0.1.0 → 0.1.1 → 0.1.2…).
__version__ = "0.1.18"
