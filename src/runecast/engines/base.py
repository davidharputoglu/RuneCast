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

"""Common contract of translation engines / Contrat commun des moteurs de traduction /
Çeviri motorlarının ortak sözleşmesi.

EN : An engine can tell whether it can translate from one language to
     another (supports) and translate a list of sentences (translate). It
     also says whether it goes through the internet (online): in local mode,
     RuneCast never uses an online engine (step 17).
FR : Un moteur sait dire s'il peut traduire d'une langue vers une autre
     (supports) et traduire une liste de phrases (translate). Il indique
     aussi s'il passe par internet (online) : en mode local, RuneCast
     n'utilise jamais un moteur en ligne (étape 17).
TR : Bir motor, bir dilden diğerine çeviri yapıp yapamayacağını söyleyebilir (supports) ve bir
     cümle listesini çevirebilir (translate). İnternetten geçip geçmediğini de söyler (online):
     yerel modda RuneCast asla çevrim içi bir motor kullanmaz (17. adım).
"""

from abc import ABC, abstractmethod
from collections.abc import Sequence

from runecast.core.protect import STYLE_BRACKETS


class TranslationError(Exception):
    """EN : the translation failed. FR : la traduction a échoué. TR : çeviri başarısız oldu."""


class EngineUnavailable(TranslationError):
    """EN : engine unavailable (missing model, no internet, key refused…).

    FR : moteur indisponible (modèle absent, pas d'internet, clé refusée…).

    TR : motor kullanılamıyor (eksik model, internet yok, anahtar reddedildi…).
    """


class Engine(ABC):
    """A translation engine / Un moteur de traduction / Bir çeviri motoru."""

    # EN : short identifier. FR : identifiant court (« local », « yandex »…). TR : kısa kimlik.
    engine_id: str = ""
    # EN : goes through the internet? FR : passe par internet ? TR : internetten geçiyor mu?
    online: bool = False
    # EN : shape of the protection markers it keeps best (step 11).
    # FR : forme des repères de protection qu'il garde le mieux (étape 11).
    # TR : en iyi koruduğu koruma işaretçisi biçimi (11. adım).
    marker_style: str = STYLE_BRACKETS

    @abstractmethod
    def supports(self, source_lang: str, target_lang: str) -> bool:
        """EN : can it translate from "source_lang" to "target_lang"?

        FR : peut-il traduire de « source_lang » vers « target_lang » ?

        TR : "source_lang" dilinden "target_lang" diline çevirebilir mi?
        """

    @abstractmethod
    def translate(self, texts: Sequence[str], source_lang: str, target_lang: str) -> list[str]:
        """EN : translate each text; returns as many translations as texts.
             Raises EngineUnavailable or TranslationError on failure.
        FR : traduit chaque texte ; renvoie autant de traductions que de textes.
             Lève EngineUnavailable ou TranslationError en cas d'échec.
        TR : her metni çevirir; metin sayısı kadar çeviri döndürür.
             Başarısızlık durumunda EngineUnavailable veya TranslationError yükseltir.
        """
