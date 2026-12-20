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

"""RuneCast settings / Réglages de RuneCast / RuneCast ayarları.

EN : Settings are stored in a readable text file (settings.json) inside the
     settings folder. Three safeguards:
       - format version number ("schema_version"): when a future RuneCast
         version changes the format, it will convert the old file without
         losing anything ("migrations");
       - "atomic" writing: the file is first written next to the old one, then
         replaces it in one go, so a power cut cannot leave a half-written file;
       - safety copy: the previous file is kept as settings.json.bak, and a
         damaged file is set aside (never deleted) before falling back to the
         default settings.

FR : Les réglages sont enregistrés dans un fichier texte lisible
     (settings.json) du dossier des réglages. Trois protections :
       - numéro de version du format (« schema_version ») : quand une future
         version de RuneCast changera le format, elle saura convertir
         l'ancien fichier sans rien perdre (« migrations ») ;
       - écriture « atomique » : le fichier est d'abord écrit à côté, puis
         remplace l'ancien d'un coup ; une coupure de courant ne peut donc pas
         laisser un fichier à moitié écrit ;
       - copie de sécurité : l'ancien fichier est gardé en settings.json.bak,
         et un fichier abîmé est mis de côté (jamais effacé) avant de repartir
         des réglages par défaut.

TR : Ayarlar, ayarlar klasöründeki okunabilir bir metin dosyasında (settings.json) saklanır. Üç
     güvence:
     - biçim sürüm numarası ("schema_version"): gelecekteki bir RuneCast sürümü biçimi
       değiştirdiğinde eski dosyayı hiçbir şey kaybetmeden dönüştürür ("geçişler");
     - "bölünmez" yazma: dosya önce eskisinin yanına yazılır, sonra onun yerini tek seferde
       alır; böylece bir elektrik kesintisi yarım yazılmış bir dosya bırakamaz;
     - güvenlik kopyası: önceki dosya settings.json.bak olarak saklanır ve bozuk bir dosya,
       varsayılan ayarlara dönülmeden önce kenara alınır (asla silinmez).
"""

import json
import logging
import os
import shutil
from collections.abc import Callable
from dataclasses import asdict, dataclass, field, fields
from datetime import datetime
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)

# EN : Current version of the settings file format.
# FR : Version actuelle du format du fichier de réglages.
# TR : Ayarlar dosyası biçiminin güncel sürümü.
SCHEMA_VERSION = 1

# EN : Conversions from an old format to the next one: {old version: function}.
#      Empty for now, since this is the first format.
# FR : Conversions d'un ancien format vers le suivant : {ancienne version: fonction}.
#      Vide pour l'instant, puisque c'est le premier format.
# TR : Eski bir biçimden bir sonrakine dönüştürmeler: {eski sürüm: işlev}. Bu ilk biçim olduğu
#      için şimdilik boş.
MIGRATIONS: dict[int, Callable[[dict[str, Any]], dict[str, Any]]] = {}


@dataclass
class Settings:
    """RuneCast settings / Les réglages de RuneCast / RuneCast ayarları.

    EN : Every setting has a default value, used on first launch. Other
         settings (translation engines, etc.) will be added together with
         their features.
    FR : Chaque réglage a une valeur par défaut, utilisée au premier lancement.
         Les autres réglages (moteurs de traduction, etc.) seront ajoutés
         avec leurs fonctions.
    TR : Her ayarın ilk açılışta kullanılan varsayılan bir değeri vardır. Diğer ayarlar (çeviri
         motorları vb.) kendi özellikleriyle birlikte eklenecek.
    """

    schema_version: int = SCHEMA_VERSION
    # EN : interface language; empty = system language (step 7).
    # FR : langue de l'interface ; vide = langue du système (étape 7).
    # TR : arayüz dili; boş = sistem dili (7. adım).
    interface_language: str = ""
    # EN : chosen theme (step 8). FR : thème choisi (étape 8). TR : seçilen tema (8. adım).
    theme: str = "turquoise"
    # EN : size and position of the main window, remembered when it closes.
    # FR : taille et position de la fenêtre principale, mémorisées à la fermeture.
    # TR : ana pencerenin boyutu ve konumu, kapanırken hatırlanır.
    window_geometry: str = ""
    # EN : reopen the window with the same size and position (step 10).
    # FR : rouvrir la fenêtre à la même taille et à la même place (étape 10).
    # TR : pencereyi aynı boyut ve konumla yeniden aç (10. adım).
    remember_window: bool = True
    # EN : detailed log, useful to report a problem (step 10).
    # FR : journal détaillé, utile pour signaler un problème (étape 10).
    # TR : ayrıntılı günlük, bir sorunu bildirmek için yararlı (10. adım).
    detailed_log: bool = False
    # EN : local translation: cores used (0 = automatic) and search width
    #      (1 fast, 2 balanced, 4 accurate) (step 14).
    # FR : traduction locale : cœurs utilisés (0 = automatique) et largeur de
    #      recherche (1 rapide, 2 équilibré, 4 précis) (étape 14).
    # TR : yerel çeviri: kullanılan çekirdekler (0 = otomatik) ve arama genişliği (1 hızlı, 2
    #      dengeli, 4 doğru) (14. adım).
    local_threads: int = 0
    local_beam_size: int = 2
    # EN : date the NLLB-200 model license was accepted (empty = not accepted) (step 15).
    # FR : date d'acceptation de la licence du modèle NLLB-200 (vide = pas acceptée) (étape 15).
    # TR : NLLB-200 model lisansının kabul edildiği tarih (boş = kabul edilmedi) (15. adım).
    nllb_license_accepted: str = ""
    # EN : online engines: try order, checked engines, non-secret settings.
    #      Keys are in the keyring (step 16).
    # FR : moteurs en ligne : ordre d'essai, moteurs cochés, réglages non
    #      secrets (dossier Yandex Cloud, adresse LibreTranslate, région
    #      Microsoft). Les clés, elles, sont dans le trousseau (étape 16).
    # TR : çevrim içi motorlar: deneme sırası, işaretli motorlar, gizli olmayan ayarlar.
    #      Anahtarlar anahtarlıktadır (16. adım).
    engine_order: list[str] = field(
        default_factory=lambda: [
            "yandex_key",
            "yandex_free",
            "google_free",
            "deepl",
            "google_cloud",
            "microsoft",
            "libretranslate",
        ]
    )
    engines_enabled: list[str] = field(default_factory=lambda: ["yandex_free", "google_free"])
    engine_options: dict[str, dict[str, str]] = field(default_factory=dict)
    # EN : "online" (online engines, falling back to local) or "local" (no
    #      sentence sent over the internet) (step 17).
    # FR : « online » (moteurs en ligne, avec repli vers le local) ou « local »
    #      (aucune phrase envoyée sur internet) (étape 17).
    # TR : "online" (çevrim içi motorlar, gerekirse yerele düşülür) veya "local" (internet
    #      üzerinden hiçbir cümle gönderilmez) (17. adım).
    translation_mode: str = "online"
    # EN : unknown settings (written by a newer version): kept as they are.
    # FR : réglages inconnus (écrits par une version plus récente) : conservés tels quels.
    # TR : bilinmeyen ayarlar (daha yeni bir sürümün yazdıkları): olduğu gibi korunur.
    extra: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Settings":
        """EN : build the settings from the file content.

        FR : construit les réglages depuis le contenu du fichier.

        TR : ayarları dosyanın içeriğinden oluştur.
        """
        known = {f.name for f in fields(cls) if f.name != "extra"}
        values = {key: value for key, value in data.items() if key in known}
        extra = {key: value for key, value in data.items() if key not in known}
        settings = cls(**values)
        settings.extra = extra
        return settings

    def to_dict(self) -> dict[str, Any]:
        """EN : content to write to the file.
        FR : contenu à écrire dans le fichier.
        TR : dosyaya yazılacak içerik.
        """
        data = asdict(self)
        extra = data.pop("extra")
        data.update(extra)
        return data


def _timestamp() -> str:
    """EN : date and time for copy names.
    FR : date et heure pour nommer les copies.
    TR : kopya adları için tarih ve saat.
    """
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def migrate(data: dict[str, Any]) -> dict[str, Any]:
    """Convert an old format / Convertit un ancien format / Eski bir biçimi dönüştür.

    EN : Applies the conversions one by one up to the current format.
    FR : Applique les conversions une par une jusqu'au format actuel.
    TR : Dönüştürmeleri tek tek, güncel biçime kadar uygular.
    """
    version = int(data.get("schema_version", 1))
    if version > SCHEMA_VERSION:
        logger.warning(
            "Réglages écrits par une version plus récente de RuneCast (format %s) / "
            "Settings written by a newer RuneCast version (format %s)",
            version,
            version,
        )
        return data
    while version < SCHEMA_VERSION:
        data = MIGRATIONS[version](data)
        version += 1
        data["schema_version"] = version
    return data


def load_settings(path: Path) -> Settings:
    """Read the settings / Lit les réglages / Ayarları oku.

    EN : Missing file: default settings. Damaged file: it is renamed
         (settings.json.abime-DATE) so nothing is lost, then default settings
         are used.
    FR : Fichier absent : réglages par défaut. Fichier abîmé : il est renommé
         (settings.json.abime-DATE) pour ne rien perdre, puis on repart des
         réglages par défaut.
    TR : Dosya yok: varsayılan ayarlar. Bozuk dosya: hiçbir şey kaybolmasın diye yeniden
         adlandırılır (settings.json.abime-TARİH), sonra varsayılan ayarlar kullanılır.
    """
    if not path.exists():
        logger.info("Premier lancement : réglages par défaut / First launch: default settings")
        return Settings()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("le fichier ne contient pas un objet JSON / not a JSON object")
    except (OSError, UnicodeDecodeError, ValueError) as error:
        damaged = path.with_name(f"{path.name}.abime-{_timestamp()}")
        shutil.copy2(path, damaged)
        logger.error(
            "Réglages illisibles, copie mise de côté / Unreadable settings, copy kept: %s (%s)",
            damaged,
            error,
        )
        return Settings()
    return Settings.from_dict(migrate(data))


def save_settings(settings: Settings, path: Path) -> None:
    """Save the settings safely / Enregistre les réglages sans risque /
    Ayarları güvenli biçimde kaydet.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps(settings.to_dict(), indent=2, ensure_ascii=False) + "\n"

    # EN : 1. First write into a temporary file, next to the real one.
    # FR : 1. On écrit d'abord dans un fichier temporaire, à côté.
    # TR : 1. Önce gerçek dosyanın yanındaki geçici bir dosyaya yaz.
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(content, encoding="utf-8")

    # EN : 2. Keep a copy of the previous file.
    # FR : 2. On garde une copie de l'ancien fichier.
    # TR : 2. Önceki dosyanın bir kopyasını sakla.
    if path.exists():
        shutil.copy2(path, path.with_name(path.name + ".bak"))

    # EN : 3. The new file replaces the old one in one go.
    # FR : 3. Le nouveau fichier remplace l'ancien d'un seul coup.
    # TR : 3. Yeni dosya eskisinin yerini tek seferde alır.
    os.replace(temporary, path)
