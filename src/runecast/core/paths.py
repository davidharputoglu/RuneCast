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

"""RuneCast data folders / Dossiers de données de RuneCast / RuneCast veri klasörleri.

EN : Decides where RuneCast stores its files. Three modes:

     1. Normal (default): each system's standard (decision of 18 October 2026).
          - settings, themes, glossaries, profiles:
              Windows %APPDATA%\\RuneCast — Linux ~/.config/runecast
          - large files (models, backups, history):
              Windows %LOCALAPPDATA%\\RuneCast — Linux ~/.local/share/runecast
          - cache (temporary files):
              Windows %LOCALAPPDATA%\\RuneCast\\Cache — Linux ~/.cache/runecast
          - logs:
              Windows %LOCALAPPDATA%\\RuneCast\\Logs — Linux ~/.local/state/runecast/log

     2. Custom: the user chose a folder (e.g. D:\\RuneCast); everything goes
        there, in 4 subfolders (config, data, cache, logs). The chosen path is
        recorded in a small "emplacement.json" file, kept in the normal
        settings folder.

     3. Portable: everything goes into a folder next to the application, to
        carry it on a USB stick.

FR : Décide où RuneCast range ses fichiers. Trois modes :

     1. Normal (par défaut) : la norme de chaque système (décision du
        18 octobre 2026).
          - réglages, thèmes, glossaires, profils :
              Windows %APPDATA%\\RuneCast — Linux ~/.config/runecast
          - gros fichiers (modèles, sauvegardes, historique) :
              Windows %LOCALAPPDATA%\\RuneCast — Linux ~/.local/share/runecast
          - cache (fichiers temporaires) :
              Windows %LOCALAPPDATA%\\RuneCast\\Cache — Linux ~/.cache/runecast
          - journaux (logs) :
              Windows %LOCALAPPDATA%\\RuneCast\\Logs — Linux ~/.local/state/runecast/log

     2. Personnalisé : l'utilisateur a choisi un dossier (ex. D:\\RuneCast) ;
        tout y est rangé, dans 4 sous-dossiers (config, data, cache, logs).
        Le chemin choisi est noté dans un petit fichier « emplacement.json »,
        rangé dans le dossier normal des réglages.

     3. Portable : tout est rangé dans un dossier à côté de l'application,
        pour l'emporter sur une clé USB.

TR : RuneCast'in dosyalarını nerede sakladığına karar verir. Üç mod:

     1. Normal (varsayılan): her sistemin standardı (18 Ekim 2026 kararı).
          - ayarlar, temalar, sözlükler, profiller:
              Windows %APPDATA%\\RuneCast — Linux ~/.config/runecast
          - büyük dosyalar (modeller, yedekler, geçmiş):
              Windows %LOCALAPPDATA%\\RuneCast — Linux ~/.local/share/runecast
          - önbellek (geçici dosyalar):
              Windows %LOCALAPPDATA%\\RuneCast\\Cache — Linux ~/.cache/runecast
          - günlükler (log):
              Windows %LOCALAPPDATA%\\RuneCast\\Logs — Linux ~/.local/state/runecast/log

     2. Özel: kullanıcı bir klasör seçmiştir (örn. D:\\RuneCast); her şey
        oraya, 4 alt klasörde (config, data, cache, logs) saklanır. Seçilen
        yol, normal ayarlar klasöründe duran küçük bir "emplacement.json"
        dosyasına yazılır.

     3. Taşınabilir: her şey, USB bellekte taşınabilmesi için uygulamanın
        yanındaki bir klasörde saklanır.
"""

import json
import logging
import os
import sys
from dataclasses import dataclass
from pathlib import Path

import platformdirs

logger = logging.getLogger(__name__)

# EN : The three possible modes. FR : Les trois modes possibles. TR : Olası üç mod.
MODE_NORMAL = "normal"
MODE_CUSTOM = "custom"
MODE_PORTABLE = "portable"

# EN : Folder name: "RuneCast" on Windows, "runecast" on Linux (on Linux,
#      folder names are usually lower case).
# FR : Nom du dossier : « RuneCast » sous Windows, « runecast » sous Linux
#      (sous Linux, l'usage est d'écrire les noms de dossiers en minuscules).
# TR : Klasör adı: Windows'ta "RuneCast", Linux'ta "runecast" (Linux'ta klasör adları genellikle
#      küçük harfle yazılır).
WINDOWS_FOLDER_NAME = "RuneCast"
LINUX_FOLDER_NAME = "runecast"

# EN : If this file exists next to the application, RuneCast switches to
#      portable mode. The portable version (step 37) will ship with this file.
# FR : Si ce fichier existe à côté de l'application, RuneCast passe en mode
#      portable. La version portable (étape 37) sera livrée avec ce fichier.
# TR : Bu dosya uygulamanın yanında varsa RuneCast taşınabilir moda geçer. Taşınabilir sürüm
#      (37. adım) bu dosyayla birlikte gelecek.
PORTABLE_MARKER = "portable.txt"

# EN : Name of the data folder in portable mode.
# FR : Nom du dossier de données en mode portable.
# TR : Taşınabilir moddaki veri klasörünün adı.
PORTABLE_DATA_FOLDER = "data"

# EN : Folder used by the "--portable" option when RuneCast runs from the
#      source code (ignored by Git).
# FR : Dossier utilisé par l'option « --portable » quand on lance RuneCast
#      depuis le code source (ignoré par Git).
# TR : RuneCast kaynak koddan çalışırken "--portable" seçeneğinin kullandığı klasör (Git onu yok
#      sayar).
DEV_PORTABLE_FOLDER = "portable-data"

# EN : File that remembers the folder chosen by the user.
# FR : Fichier qui mémorise le dossier choisi par l'utilisateur.
# TR : Kullanıcının seçtiği klasörü hatırlayan dosya.
LOCATION_FILE_NAME = "emplacement.json"

# EN : Settings file name. FR : Nom du fichier des réglages. TR : Ayarlar dosyasının adı.
SETTINGS_FILE_NAME = "settings.json"


@dataclass(frozen=True)
class AppPaths:
    """The folders used by RuneCast / Les dossiers utilisés par RuneCast /
    RuneCast'in kullandığı klasörler.
    """

    mode: str  # MODE_NORMAL, MODE_CUSTOM ou/or MODE_PORTABLE
    # EN : settings, themes, glossaries
    # FR : réglages, thèmes, glossaires
    # TR : ayarlar, temalar, sözlükler
    config_dir: Path
    # EN : models, backups, history
    # FR : modèles, sauvegardes, historique
    # TR : modeller, yedekler, geçmiş
    data_dir: Path
    cache_dir: Path  # EN : temporary files / FR : fichiers temporaires / TR : geçici dosyalar
    log_dir: Path  # EN : logs / FR : journaux / TR : günlükler
    # EN : folder chosen by the user but missing at start-up (e.g. unplugged drive):
    #      RuneCast then uses the normal location and warns the user.
    # FR : dossier choisi par l'utilisateur mais introuvable au démarrage (ex. disque
    #      débranché) : RuneCast utilise alors l'emplacement normal et prévient.
    # TR : kullanıcının seçtiği ama başlangıçta bulunamayan klasör (örn. çıkarılmış disk):
    #      RuneCast o zaman normal konumu kullanır ve kullanıcıyı uyarır.
    unavailable_custom_root: Path | None = None

    @property
    def portable(self) -> bool:
        """EN : true in portable mode. FR : vrai en mode portable. TR : taşınabilir modda doğru."""
        return self.mode == MODE_PORTABLE

    @property
    def root(self) -> Path | None:
        """EN : single folder (custom and portable modes), otherwise None.

        FR : dossier unique (modes personnalisé et portable), sinon None.

        TR : tek klasör (özel ve taşınabilir modlar), aksi halde None.
        """
        if self.mode == MODE_NORMAL:
            return None
        return self.config_dir.parent

    @property
    def settings_file(self) -> Path:
        """EN : settings file path.
        FR : chemin du fichier des réglages.
        TR : ayarlar dosyasının yolu.
        """
        return self.config_dir / SETTINGS_FILE_NAME

    def folders(self) -> dict[str, Path]:
        """EN : the 4 folders, with a short name.
        FR : les 4 dossiers, avec un nom court.
        TR : 4 klasör, kısa adlarıyla.
        """
        return {
            "config": self.config_dir,
            "data": self.data_dir,
            "cache": self.cache_dir,
            "logs": self.log_dir,
        }

    def create(self) -> None:
        """EN : create missing folders.
        FR : crée les dossiers s'ils n'existent pas.
        TR : eksik klasörleri oluştur.
        """
        for folder in self.folders().values():
            folder.mkdir(parents=True, exist_ok=True)


def application_folder() -> Path:
    """Folder containing the application / Dossier qui contient l'application /
    Uygulamayı içeren klasör.

    EN : For an installed or portable build (made from step 35 on), it is the
         folder of the RuneCast.exe file. When RuneCast runs from the source
         code, it is the project's main folder.
    FR : Pour une version installée ou portable (fabriquée à partir de
         l'étape 35), c'est le dossier du fichier RuneCast.exe. Quand on lance
         RuneCast depuis le code source, c'est le dossier principal du projet.
    TR : Kurulu veya taşınabilir bir sürüm için (35. adımdan itibaren üretilen) RuneCast.exe
         dosyasının klasörüdür. RuneCast kaynak koddan çalıştığında projenin ana klasörüdür.
    """
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    # EN : this file lives in src/runecast/core/: go up 3 folders.
    # FR : ce fichier est dans src/runecast/core/ : on remonte de 3 dossiers.
    # TR : bu dosya src/runecast/core/ içinde: 3 klasör yukarı çık.
    return Path(__file__).resolve().parents[3]


def single_folder_paths(root: Path, mode: str) -> AppPaths:
    """EN : the 4 folders stored inside a single folder (custom or portable).

    FR : les 4 dossiers rangés dans un seul dossier (personnalisé ou portable).

    TR : tek bir klasörde saklanan 4 klasör (özel ve taşınabilir mod).
    """
    return AppPaths(
        mode=mode,
        config_dir=root / "config",
        data_dir=root / "data",
        cache_dir=root / "cache",
        log_dir=root / "logs",
    )


def system_paths() -> AppPaths:
    """EN : the system's standard folders (normal mode).

    FR : dossiers standard du système (mode normal).

    TR : sistemin standart klasörleri (normal mod).
    """
    if sys.platform == "win32":
        name = WINDOWS_FOLDER_NAME
        return AppPaths(
            mode=MODE_NORMAL,
            # EN : AppData\Roaming: small files that follow the user.
            # FR : AppData\Roaming : petits fichiers qui suivent l'utilisateur.
            # TR : AppData\Roaming: kullanıcıyı izleyen küçük dosyalar.
            config_dir=Path(platformdirs.user_config_dir(name, appauthor=False, roaming=True)),
            # EN : AppData\Local: large files, specific to this PC.
            # FR : AppData\Local : gros fichiers, propres à ce PC.
            # TR : AppData\Local: bu bilgisayara özgü büyük dosyalar.
            data_dir=Path(platformdirs.user_data_dir(name, appauthor=False, roaming=False)),
            cache_dir=Path(platformdirs.user_cache_dir(name, appauthor=False)),
            log_dir=Path(platformdirs.user_log_dir(name, appauthor=False)),
        )
    name = LINUX_FOLDER_NAME
    return AppPaths(
        mode=MODE_NORMAL,
        config_dir=Path(platformdirs.user_config_dir(name, appauthor=False)),
        data_dir=Path(platformdirs.user_data_dir(name, appauthor=False)),
        cache_dir=Path(platformdirs.user_cache_dir(name, appauthor=False)),
        log_dir=Path(platformdirs.user_log_dir(name, appauthor=False)),
    )


def portable_root(app_folder: Path) -> Path | None:
    """Portable folder, or None / Dossier portable, ou None / Taşınabilir klasör veya None.

    EN : Returns the portable data folder if the "portable.txt" file sits next
         to the application, otherwise None.
    FR : Renvoie le dossier de données portable si le fichier « portable.txt »
         se trouve à côté de l'application, sinon None.
    TR : Uygulamanın yanında "portable.txt" dosyası varsa taşınabilir veri klasörünü, yoksa None
         döndürür.
    """
    if (app_folder / PORTABLE_MARKER).is_file():
        return app_folder / PORTABLE_DATA_FOLDER
    return None


def location_file() -> Path:
    """EN : file remembering the chosen folder (in the normal settings folder).

    FR : fichier qui mémorise le dossier choisi (dans le dossier normal des réglages).

    TR : seçilen klasörü hatırlayan dosya (normal ayarlar klasöründe).
    """
    return system_paths().config_dir / LOCATION_FILE_NAME


def read_custom_root() -> Path | None:
    """EN : folder chosen by the user, or None if none was chosen.

    FR : dossier choisi par l'utilisateur, ou None s'il n'en a pas choisi.

    TR : kullanıcının seçtiği klasör veya hiç seçilmediyse None.
    """
    path = location_file()
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return Path(data["data_folder"])
    except (OSError, UnicodeDecodeError, ValueError, KeyError, TypeError) as error:
        logger.error("Fichier d'emplacement illisible / Unreadable location file: %s", error)
        return None


def write_custom_root(root: Path | None) -> None:
    """Remember the chosen folder / Mémorise le dossier choisi / Seçilen klasörü hatırla.

    EN : root=None: back to the normal location (the file is removed).
    FR : root=None : retour à l'emplacement normal (le fichier est retiré).
    TR : root=None: normal konuma dönüş (dosya silinir).
    """
    path = location_file()
    if root is None:
        path.unlink(missing_ok=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    content = json.dumps({"data_folder": str(root)}, indent=2, ensure_ascii=False) + "\n"
    temporary.write_text(content, encoding="utf-8")
    os.replace(temporary, path)


def resolve_paths(force_portable: bool = False) -> AppPaths:
    """Choose which folders to use / Choisit les dossiers à utiliser /
    Hangi klasörlerin kullanılacağını seç.

    EN : In this order: 1. "--portable" option; 2. "portable.txt" file next to
         the application; 3. folder chosen by the user; 4. otherwise the system's
         standard folders.
    FR : Dans l'ordre :
         1. option « --portable » : dossier « portable-data » à côté de l'application ;
         2. fichier « portable.txt » à côté de l'application : mode portable ;
         3. dossier choisi par l'utilisateur : mode personnalisé ;
         4. sinon : dossiers standard du système (mode normal).
    TR : Şu sırayla: 1. "--portable" seçeneği; 2. uygulamanın yanındaki "portable.txt" dosyası;
         3. kullanıcının seçtiği klasör; 4. aksi halde sistemin standart klasörleri.
    """
    app_folder = application_folder()
    if force_portable:
        return single_folder_paths(app_folder / DEV_PORTABLE_FOLDER, MODE_PORTABLE)
    root = portable_root(app_folder)
    if root is not None:
        return single_folder_paths(root, MODE_PORTABLE)

    custom_root = read_custom_root()
    if custom_root is not None:
        try:
            custom_root.mkdir(parents=True, exist_ok=True)
        except OSError as error:
            logger.warning(
                "Dossier choisi introuvable / Chosen folder unavailable: %s (%s)",
                custom_root,
                error,
            )
            normal = system_paths()
            return AppPaths(
                mode=normal.mode,
                config_dir=normal.config_dir,
                data_dir=normal.data_dir,
                cache_dir=normal.cache_dir,
                log_dir=normal.log_dir,
                unavailable_custom_root=custom_root,
            )
        return single_folder_paths(custom_root, MODE_CUSTOM)
    return system_paths()
