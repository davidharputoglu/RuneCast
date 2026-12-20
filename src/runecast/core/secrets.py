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

"""Storage of paid engine keys / Rangement des clés des moteurs payants /
Ücretli motor anahtarlarının saklanması.

EN : Access keys (DeepL, Google Cloud, Yandex…) are secrets: they are stored
     in the system's SECURE KEYRING, never in the settings file (Windows:
     Credential Manager; Linux: GNOME Keyring or KWallet, "Secret Service").
     Two exceptions, shown to the user: in portable mode the keys stay in the
     portable folder (the keyring does not travel on a USB stick); if the
     system has no keyring (some minimal Linux), they are kept in a file of
     the settings folder.

FR : Les clés d'accès (DeepL, Google Cloud, Yandex…) sont des secrets : elles
     sont rangées dans le TROUSSEAU SÉCURISÉ du système, jamais dans le
     fichier des réglages :
       - Windows : Gestionnaire d'identification ;
       - Linux : GNOME Trousseau ou KWallet (service « Secret Service »).
     Deux exceptions, signalées à l'utilisateur :
       - en mode portable, les clés restent dans le dossier portable (le
         trousseau ne voyage pas sur une clé USB) ;
       - si le système n'a pas de trousseau (certains Linux minimalistes),
         elles sont gardées dans un fichier du dossier des réglages.

TR : Erişim anahtarları (DeepL, Google Cloud, Yandex…) gizlidir: ayarlar dosyasında asla değil,
     sistemin GÜVENLİ ANAHTARLIĞINDA saklanır (Windows: Kimlik Bilgileri Yöneticisi; Linux:
     GNOME Keyring veya KWallet, "Secret Service"). Kullanıcıya gösterilen iki istisna:
     taşınabilir modda anahtarlar taşınabilir klasörde kalır (anahtarlık USB bellekle birlikte
     taşınmaz); sistemde anahtarlık yoksa (bazı en küçük Linux kurulumları) ayarlar klasöründeki
     bir dosyada tutulur.

     This module does not depend on Qt. / Ce module ne dépend pas de Qt. /
     Bu modül Qt'ye bağlı değildir.
"""

import json
import logging
import os
from pathlib import Path

logger = logging.getLogger(__name__)

# EN : Service name in the keyring.
# FR : Nom du service dans le trousseau.
# TR : Anahtarlıktaki hizmet adı.
SERVICE = "RuneCast"
# EN : Fallback file. FR : Fichier de repli. TR : Yedek dosya.
KEYS_FILE = "cles.json"


def _system_keyring():
    """EN : the system keyring, or None when there is no usable one.

    FR : le trousseau du système, ou None s'il n'y en a pas d'utilisable.

    TR : sistemin anahtarlığı veya kullanılabilir bir anahtarlık yoksa None.
    """
    try:
        import keyring
        from keyring.backends import fail, null
    except (
        ImportError
    ):  # pragma: no cover (keyring is shipped / keyring est livré / keyring paketle gelir)
        return None
    backend = keyring.get_keyring()
    if isinstance(backend, fail.Keyring | null.Keyring):
        return None
    return keyring


class KeyStore:
    """Engine keys / Clés des moteurs / Motor anahtarları."""

    def __init__(self, config_dir: Path, portable: bool = False) -> None:
        self.file = config_dir / KEYS_FILE
        self.keyring = None if portable else _system_keyring()
        self.portable = portable

    @property
    def secure(self) -> bool:
        """EN : in the secure keyring?
        FR : les clés sont-elles dans le trousseau sécurisé ?
        TR : güvenli anahtarlıkta mı?
        """
        return self.keyring is not None

    def _read_file(self) -> dict[str, str]:
        try:
            data = json.loads(self.file.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}
        return {str(k): str(v) for k, v in data.items()} if isinstance(data, dict) else {}

    def _write_file(self, keys: dict[str, str]) -> None:
        self.file.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.file.with_name(self.file.name + ".tmp")
        temporary.write_text(json.dumps(keys, indent=2), encoding="utf-8")
        if os.name != "nt":
            # EN : readable by you only
            # FR : lisible par toi seul
            # TR : yalnızca senin okuyabileceğin
            temporary.chmod(0o600)
        os.replace(temporary, self.file)

    def get(self, name: str) -> str:
        """EN : stored key (empty if none).
        FR : clé enregistrée (vide si aucune).
        TR : saklanan anahtar (yoksa boş).
        """
        if self.keyring is not None:
            try:
                return self.keyring.get_password(SERVICE, name) or ""
            except Exception as error:  # noqa: BLE001 (locked keyring, etc. / trousseau verrouillé, etc. / kilitli anahtarlık vb.)
                logger.warning("Trousseau illisible / Keyring unreadable: %s", error)
                return ""
        return self._read_file().get(name, "")

    def set(self, name: str, value: str) -> None:
        """EN : store a key; empty erases.
        FR : enregistre une clé ; une valeur vide l'efface.
        TR : bir anahtarı sakla; boş değer siler.
        """
        value = value.strip()
        if self.keyring is not None:
            if value:
                self.keyring.set_password(SERVICE, name, value)
            elif self.keyring.get_password(SERVICE, name) is not None:
                self.keyring.delete_password(SERVICE, name)
            return
        keys = self._read_file()
        if value:
            keys[name] = value
        else:
            keys.pop(name, None)
        self._write_file(keys)
