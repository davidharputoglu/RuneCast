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

"""RuneCast interface languages / Langues de l'interface de RuneCast / RuneCast arayüz dilleri.

EN : List of the languages in which the RuneCast interface is available, and
     choice of the language to use. Texts are written in French in the code
     ("source" language); the other languages are translations stored in the
     "translations" folder. For now: French, English and Arabic (first
     right-to-left trial). The 12 other planned languages will be added in
     step 33. Note: these are INTERFACE languages; games can be translated
     into many more languages.

FR : Liste des langues dans lesquelles l'interface de RuneCast est disponible,
     et choix de la langue à utiliser. Les textes sont écrits en français dans
     le code (langue « source ») ; les autres langues sont des traductions
     rangées dans le dossier « translations ».
     Pour l'instant : français, anglais et arabe (premier essai de l'écriture
     de droite à gauche). Les 12 autres langues prévues (8 langues turciques,
     espagnol, portugais, italien) seront ajoutées à l'étape 33.
     Attention : ce sont les langues de l'INTERFACE ; les jeux, eux, pourront
     être traduits vers bien d'autres langues.

TR : RuneCast arayüzünün mevcut olduğu dillerin listesi ve kullanılacak dilin seçimi. Metinler
     kodda Fransızca yazılır ("kaynak" dil); diğer diller "translations" klasöründe saklanan
     çevirilerdir. Şimdilik: Fransızca, İngilizce ve Arapça (ilk sağdan sola denemesi).
     Planlanan diğer 12 dil 33. adımda eklenecek. Not: bunlar ARAYÜZ dilleridir; oyunlar çok
     daha fazla dile çevrilebilir.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Language:
    """An interface language / Une langue de l'interface / Bir arayüz dili."""

    code: str  # EN : ISO code (e.g. "fr") / FR : code ISO (ex. « fr ») / TR : ISO kodu (örn. "fr")
    # EN : name in the language itself
    # FR : nom dans la langue elle-même
    # TR : dilin kendi dilindeki adı
    native_name: str
    # EN : right-to-left script
    # FR : écriture de droite à gauche
    # TR : sağdan sola yazı
    right_to_left: bool = False


# EN : Language in which texts are written in the code.
# FR : Langue dans laquelle les textes sont écrits dans le code.
# TR : Metinlerin kodda yazıldığı dil.
SOURCE_LANGUAGE = "fr"

# EN : Language used when the system language is not available.
# FR : Langue utilisée si la langue du système n'est pas disponible.
# TR : Sistem dili mevcut olmadığında kullanılan dil.
FALLBACK_LANGUAGE = "en"

# EN : Special setting: follow the system language.
# FR : Réglage spécial : suivre la langue du système.
# TR : Özel ayar: sistemin dilini izle.
SYSTEM_LANGUAGE = ""

# EN : Available languages, in menu display order.
# FR : Langues disponibles, dans l'ordre d'affichage du menu.
# TR : Mevcut diller, menüde gösterilme sırasıyla.
LANGUAGES: dict[str, Language] = {
    "fr": Language("fr", "Français"),
    "en": Language("en", "English"),
    "ar": Language("ar", "العربية", right_to_left=True),
}


def translated_languages() -> list[str]:
    """EN : languages that have a translation file (all but the source one).

    FR : langues qui ont un fichier de traduction (toutes sauf la source).

    TR : çeviri dosyası olan diller (kaynak dil hariç hepsi).
    """
    return [code for code in LANGUAGES if code != SOURCE_LANGUAGE]


def resolve_language(setting: str, system_locale: str) -> str:
    """Choose the language to display / Choisit la langue à afficher / Gösterilecek dili seç.

    EN : "setting" is the user's setting (empty = system language);
         "system_locale" is the system language, e.g. "fr_FR" or "ar_SA".
         If it is not available: English.
    FR : « setting » est le réglage de l'utilisateur (vide = langue du
         système) ; « system_locale » est la langue du système, par exemple
         « fr_FR » ou « ar_SA ». Si elle n'est pas disponible : anglais.
    TR : "setting" kullanıcının ayarıdır (boş = sistem dili); "system_locale" sistemin dilidir,
         örneğin "fr_FR" veya "ar_SA". Mevcut değilse: İngilizce.
    """
    if setting in LANGUAGES:
        return setting
    system_code = system_locale.replace("-", "_").split("_")[0].lower()
    if system_code in LANGUAGES:
        return system_code
    return FALLBACK_LANGUAGE
