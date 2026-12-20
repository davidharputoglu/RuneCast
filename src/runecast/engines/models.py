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

"""Local model manager / Gestionnaire des modèles locaux / Yerel model yöneticisi.

EN : Takes care of the translation models installed on the PC: CATALOGUE of
     available models (resources/models/argos-catalog.json, kept up to date
     in RuneCast's GitHub repository) with the address, size and SHA-256
     fingerprint of each; DOWNLOAD with resume after a cut (the ".part" file
     is kept and completed), then fingerprint check: a damaged or altered
     file is refused; INSTALLATION: the model is first unpacked aside,
     checked, then put in place at once; a booby-trapped file ("../" paths,
     huge size) is refused; DELETION of a model; OFFLINE PACK: download
     model files on a connected PC, copy them (USB stick…), then import them
     on a PC without internet. Models live in the data folder: models/argos/.

FR : S'occupe des modèles de traduction installés sur le PC :
       - CATALOGUE : la liste des modèles disponibles (fichier
         resources/models/argos-catalog.json, tenu à jour dans le dépôt
         GitHub de RuneCast), avec l'adresse, la taille et l'empreinte
         SHA-256 de chacun ;
       - TÉLÉCHARGEMENT : avec reprise après coupure (le fichier « .part »
         est gardé et complété), puis vérification de l'empreinte : un
         fichier abîmé ou modifié est refusé ;
       - INSTALLATION : le modèle est d'abord décompressé à part, vérifié,
         puis mis en place d'un coup ; un fichier piégé (chemins « ../ »,
         taille démesurée) est refusé ;
       - SUPPRESSION d'un modèle ;
       - PACK HORS-LIGNE : télécharger les fichiers de modèles sur un PC
         connecté, les copier (clé USB…), puis les importer sur un PC sans
         internet.
     Les modèles sont rangés dans le dossier des données : models/argos/.

TR : Bilgisayarda kurulu çeviri modelleriyle ilgilenir: mevcut modellerin KATALOĞU
     (resources/models/argos-catalog.json, RuneCast'in GitHub deposunda güncel tutulur), her
     birinin adresi, boyutu ve SHA-256 parmak iziyle; kesintiden sonra kaldığı yerden devam eden
     İNDİRME (".part" dosyası saklanır ve tamamlanır), ardından parmak izi denetimi: bozuk veya
     değiştirilmiş bir dosya reddedilir; KURULUM: model önce bir kenara açılır, denetlenir,
     sonra tek seferde yerine konur; tuzaklı bir dosya ("../" yolları, devasa boyut) reddedilir;
     bir modelin SİLİNMESİ; ÇEVRİM DIŞI PAKET: model dosyalarını bağlı bir bilgisayarda indir,
     kopyala (USB bellek…), sonra internetsiz bir bilgisayarda içe aktar. Modeller veri
     klasöründedir: models/argos/.

     This module does not depend on Qt. / Ce module ne dépend pas de Qt. /
     Bu modül Qt'ye bağlı değildir.
"""

import hashlib
import json
import logging
import shutil
import uuid
import zipfile
from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path, PurePosixPath

from runecast.engines.argos import METADATA_FILE, ArgosPackage, ModelFormatError, from_argos
from runecast.engines.base import TranslationError
from runecast.resources import resource_path

logger = logging.getLogger(__name__)

# EN : Catalogue file format. FR : Format du fichier catalogue. TR : Katalog dosyasının biçimi.
CATALOG_FORMAT = 1
# EN : File added by RuneCast in each installed model.
# FR : Fichier ajouté par RuneCast dans chaque modèle installé.
# TR : RuneCast'in kurulu her modele eklediği dosya.
INSTALL_FILE = "runecast-install.json"
# EN : Argos model file extension.
# FR : Extension des fichiers de modèles Argos.
# TR : Argos model dosyası uzantısı.
ARCHIVE_SUFFIX = ".argosmodel"
# EN : Max unpacked size.
# FR : Taille maximale d'un modèle décompressé (protection).
# TR : Açılmış en büyük boyut.
MAX_UNPACKED_BYTES = 4 * 1024**3
# EN : Size of read or downloaded chunks.
# FR : Taille des morceaux lus ou téléchargés.
# TR : Okunan veya indirilen parçaların boyutu.
CHUNK = 1024 * 1024
# EN : Text splitters of Argos models. RuneCast reads "sentencepiece"
#      models; "bpe" models (15 out of 100 in October 2026: Czech, Danish,
#      Hungarian, Indonesian…) would need 5 more libraries: they are not
#      offered for now.
# FR : Découpeurs de texte des modèles Argos. RuneCast lit les modèles
#      « sentencepiece » ; les modèles « bpe » (15 sur 100 en octobre 2026 :
#      tchèque, danois, hongrois, indonésien…) demanderaient 5 bibliothèques
#      de plus : ils ne sont pas proposés pour l'instant.
# TR : Argos modellerinin metin bölücüleri. RuneCast "sentencepiece" modellerini okur; "bpe"
#      modelleri (Ekim 2026'da 100 modelden 15'i: Çekçe, Danca, Macarca, Endonezce…) 5 kitaplık
#      daha gerektirir: şimdilik sunulmazlar.
TOKENIZER_SENTENCEPIECE = "sentencepiece"
TOKENIZER_BPE = "bpe"

# EN : Progress function: (bytes done, total bytes or 0).
# FR : Fonction de progression : (octets faits, octets au total ou 0).
# TR : İlerleme işlevi: (yapılan bayt, toplam bayt veya 0).
Progress = Callable[[int, int], None]


class ModelError(TranslationError):
    """EN : problem with a model (download, fingerprint, installation).

    FR : problème avec un modèle (téléchargement, empreinte, installation).

    TR : bir modelle ilgili sorun (indirme, parmak izi, kurulum).
    """


class ChecksumError(ModelError):
    """EN : the SHA-256 fingerprint differs.
    FR : l'empreinte SHA-256 ne correspond pas.
    TR : SHA-256 parmak izi farklı.
    """


class DownloadCancelled(ModelError):
    """EN : download cancelled by the user.
    FR : téléchargement annulé par l'utilisateur.
    TR : indirme kullanıcı tarafından iptal edildi.
    """


@dataclass(frozen=True)
class CatalogEntry:
    """A catalogue model / Un modèle du catalogue / Bir katalog modeli."""

    # EN : e.g. "translate-en_fr"
    # FR : ex. « translate-en_fr »
    # TR : örn. "translate-en_fr"
    code: str
    from_code: str  # EN : RuneCast code / FR : code RuneCast / TR : RuneCast kodu
    to_code: str
    from_name: str
    to_name: str
    version: str
    url: str
    size: int | None = None
    sha256: str | None = None
    # EN : the model's text splitter: "sentencepiece" (supported) or "bpe" (not yet).
    # FR : découpeur de texte du modèle : « sentencepiece » (pris en charge) ou « bpe » (pas
    #      encore).
    # TR : modelin metin bölücüsü: "sentencepiece" (destekleniyor) veya "bpe" (henüz değil).
    tokenizer: str | None = None

    @property
    def supported(self) -> bool:
        """EN : can RuneCast use this model?
        FR : RuneCast sait-il utiliser ce modèle ?
        TR : RuneCast bu modeli kullanabilir mi?
        """
        return self.tokenizer != TOKENIZER_BPE

    @property
    def file_name(self) -> str:
        """EN : downloaded file name.
        FR : nom du fichier téléchargé.
        TR : indirilen dosyanın adı.
        """
        return PurePosixPath(self.url).name


@dataclass(frozen=True)
class InstalledModel:
    """An installed model / Un modèle installé / Kurulu bir model."""

    package: ArgosPackage
    size: int
    sha256: str
    installed_at: str

    @property
    def key(self) -> tuple[str, str]:
        return (self.package.from_code, self.package.to_code)


def load_catalog(path: Path | None = None, include_unsupported: bool = False) -> list[CatalogEntry]:
    """EN : read the catalogue (the one shipped with RuneCast by default).
         Models RuneCast cannot read yet are left out, unless
         "include_unsupported".
    FR : lit le catalogue (celui livré avec RuneCast par défaut). Les
         modèles que RuneCast ne sait pas encore lire sont écartés, sauf
         avec « include_unsupported ».
    TR : kataloğu oku (varsayılan olarak RuneCast ile gelen). RuneCast'in henüz okuyamadığı
         modeller, "include_unsupported" verilmedikçe dışarıda bırakılır.
    """
    path = path or resource_path("models", "argos-catalog.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("format") != CATALOG_FORMAT:
        raise ModelError(f"catalogue de format inconnu / unknown catalogue format: {path}")
    entries = []
    for item in data["packages"]:
        entries.append(
            CatalogEntry(
                code=item["code"],
                from_code=from_argos(item["from_code"]),
                to_code=from_argos(item["to_code"]),
                from_name=item["from_name"],
                to_name=item["to_name"],
                version=item["version"],
                url=item["url"],
                size=item.get("size"),
                sha256=item.get("sha256"),
                tokenizer=item.get("tokenizer"),
            )
        )
    return [entry for entry in entries if include_unsupported or entry.supported]


def file_sha256(path: Path) -> str:
    """EN : SHA-256 fingerprint of a file.
    FR : empreinte SHA-256 d'un fichier.
    TR : bir dosyanın SHA-256 parmak izi.
    """
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(CHUNK), b""):
            digest.update(block)
    return digest.hexdigest()


def folder_size(folder: Path) -> int:
    """EN : total size of a folder.
    FR : taille totale d'un dossier.
    TR : bir klasörün toplam boyutu.
    """
    return sum(item.stat().st_size for item in folder.rglob("*") if item.is_file())


def models_folder(data_dir: Path) -> Path:
    """EN : Argos models folder. FR : dossier des modèles Argos. TR : Argos modelleri klasörü."""
    return data_dir / "models" / "argos"


def _safe_members(archive: zipfile.ZipFile) -> list[zipfile.ZipInfo]:
    """Check an archive's content / Vérifie le contenu d'une archive /
    Bir arşivin içeriğini denetle.

    EN : Refuses absolute paths or paths going up ("../"), and archives that
         would take a huge space once unpacked.
    FR : Refuse les chemins absolus ou qui remontent (« ../ »), et les
         archives qui prendraient une place démesurée une fois décompressées.
    TR : Mutlak yolları veya yukarı çıkan yolları ("../") ve açıldığında devasa yer kaplayacak
         arşivleri reddeder.
    """
    members = archive.infolist()
    total = 0
    for member in members:
        name = PurePosixPath(member.filename.replace("\\", "/"))
        if name.is_absolute() or ".." in name.parts or ":" in member.filename:
            raise ModelError(f"chemin refusé dans l'archive / refused path: {member.filename}")
        total += member.file_size
    if total > MAX_UNPACKED_BYTES:
        raise ModelError("archive trop grande une fois décompressée / archive too large")
    return members


class ModelStore:
    """The models installed on the PC / Les modèles installés sur le PC /
    Bilgisayarda kurulu modeller.
    """

    def __init__(self, folder: Path, download_folder: Path) -> None:
        self.folder = folder
        self.download_folder = download_folder

    # ------------------------------------------------------------------
    # EN : Installed models / FR : Modèles installés / TR : Kurulu modeller
    # ------------------------------------------------------------------
    def installed(self) -> dict[tuple[str, str], InstalledModel]:
        """EN : installed models, by direction.
        FR : modèles installés, par sens de traduction.
        TR : kurulu modeller, yöne göre.
        """
        models: dict[tuple[str, str], InstalledModel] = {}
        if not self.folder.is_dir():
            return models
        for folder in sorted(self.folder.iterdir()):
            if not folder.is_dir() or folder.name.startswith("."):
                continue
            try:
                package = ArgosPackage.read(folder)
                info = json.loads((folder / INSTALL_FILE).read_text(encoding="utf-8"))
            except (ModelFormatError, OSError, ValueError) as error:
                logger.warning("Modèle ignoré / Model skipped: %s (%s)", folder, error)
                continue
            model = InstalledModel(package, info["size"], info["sha256"], info["installed_at"])
            models[model.key] = model
        return models

    def packages(self) -> dict[tuple[str, str], ArgosPackage]:
        """EN : installed models, for the engine.
        FR : modèles installés, pour le moteur local.
        TR : kurulu modeller, motor için.
        """
        return {key: model.package for key, model in self.installed().items()}

    def remove(self, from_code: str, to_code: str) -> None:
        """EN : delete an installed model.
        FR : supprime un modèle installé.
        TR : kurulu bir modeli sil.
        """
        model = self.installed().get((from_code, to_code))
        if model is None:
            return
        shutil.rmtree(model.package.folder)
        logger.info("Modèle supprimé / Model deleted: %s → %s", from_code, to_code)

    # ------------------------------------------------------------------
    # EN : Installation / FR : Installation / TR : Kurulum
    # ------------------------------------------------------------------
    def install_archive(
        self, archive_path: Path, expected_sha256: str | None = None, source: str = ""
    ) -> InstalledModel:
        """Install an .argosmodel file / Installe un fichier .argosmodel /
        Bir .argosmodel dosyası kur.

        EN : Checks the fingerprint (when known), the archive content and the
             model files, then puts the model in place. A model already
             installed for the same direction is replaced only if everything
             succeeded.
        FR : Vérifie l'empreinte (si elle est connue), le contenu de
             l'archive et les fichiers du modèle, puis met le modèle en place.
             Un modèle déjà installé pour le même sens est remplacé
             seulement si tout a réussi.
        TR : Parmak izini (biliniyorsa), arşiv içeriğini ve model dosyalarını denetler, sonra
             modeli yerine koyar. Aynı yön için zaten kurulu bir model yalnızca her şey başarılı
             olduysa değiştirilir.
        """
        sha256 = file_sha256(archive_path)
        if expected_sha256 and sha256 != expected_sha256.lower():
            raise ChecksumError(
                f"empreinte incorrecte / wrong fingerprint: {archive_path.name} "
                f"({sha256} au lieu de / instead of {expected_sha256})"
            )
        self.folder.mkdir(parents=True, exist_ok=True)
        work = self.folder / f".installation-{uuid.uuid4().hex}"
        try:
            try:
                with zipfile.ZipFile(archive_path) as archive:
                    members = _safe_members(archive)
                    if archive.testzip() is not None:
                        raise ModelError(f"archive abîmée / damaged archive: {archive_path}")
                    archive.extractall(work, members)
            except zipfile.BadZipFile as error:
                raise ModelError(f"ce n'est pas un modèle / not a model: {archive_path}") from error
            roots = [path.parent for path in work.rglob(METADATA_FILE)]
            if len(roots) != 1:
                raise ModelFormatError(f"modèle introuvable dans / no model in {archive_path}")
            package = ArgosPackage.read(roots[0])
            size = folder_size(roots[0])
            installed_at = datetime.now(UTC).isoformat(timespec="seconds")
            (roots[0] / INSTALL_FILE).write_text(
                json.dumps(
                    {
                        "sha256": sha256,
                        "size": size,
                        "installed_at": installed_at,
                        "source": source or archive_path.name,
                        "version": package.version,
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )
            final = self.folder / f"{package.from_code}_{package.to_code}"
            old = self.folder / f".ancien-{uuid.uuid4().hex}"
            if final.exists():
                final.rename(old)
            try:
                roots[0].rename(final)
            except OSError:
                # EN : failure: the previous model is put back.
                # FR : échec : l'ancien modèle est remis en place.
                # TR : başarısızlık: önceki model geri konur.
                if old.exists():
                    old.rename(final)
                raise
        finally:
            shutil.rmtree(work, ignore_errors=True)
        shutil.rmtree(old, ignore_errors=True)
        logger.info(
            "Modèle installé / Model installed: %s → %s (version %s)",
            package.from_code,
            package.to_code,
            package.version,
        )
        return InstalledModel(ArgosPackage.read(final), size, sha256, installed_at)

    # ------------------------------------------------------------------
    # EN : Download / FR : Téléchargement / TR : İndirme
    # ------------------------------------------------------------------
    def download(
        self,
        entry: CatalogEntry,
        destination: Path | None = None,
        progress: Progress | None = None,
        should_cancel: Callable[[], bool] | None = None,
        client=None,
    ) -> Path:
        """Download a model, with resume / Télécharge un modèle, avec reprise /
        Bir modeli kaldığı yerden devam ederek indir.

        EN : The file in progress is called "name.part": if it already exists
             (interrupted download), only the rest is requested. At the end,
             the fingerprint is checked.
        FR : Le fichier en cours s'appelle « nom.part » : s'il existe déjà
             (téléchargement coupé), on demande seulement la suite. À la fin,
             l'empreinte est vérifiée.
        TR : İndirilmekte olan dosyanın adı "ad.part"tır: zaten varsa (yarıda kalmış indirme)
             yalnızca geri kalanı istenir. Sonunda parmak izi denetlenir.
        """
        import httpx

        folder = destination or self.download_folder
        folder.mkdir(parents=True, exist_ok=True)
        final = folder / entry.file_name
        partial = folder / (entry.file_name + ".part")
        own_client = client is None
        client = client or httpx.Client(follow_redirects=True, timeout=60)
        try:
            done = partial.stat().st_size if partial.exists() else 0
            headers = {"Range": f"bytes={done}-"} if done else {}
            with client.stream("GET", entry.url, headers=headers) as response:
                # EN : already complete
                # FR : déjà complet
                # TR : zaten tamamlanmış
                if response.status_code == 416:
                    pass
                else:
                    if response.status_code not in (200, 206):
                        raise ModelError(
                            f"téléchargement refusé / download refused ({response.status_code}): "
                            f"{entry.url}"
                        )
                    if response.status_code == 200:
                        # EN : restarted
                        # FR : le serveur recommence au début
                        # TR : yeniden başlatıldı
                        done = 0
                    length = int(response.headers.get("Content-Length") or 0)
                    total = entry.size or (done + length if length else 0)
                    with partial.open("ab" if done else "wb") as handle:
                        for block in response.iter_bytes(CHUNK):
                            if should_cancel is not None and should_cancel():
                                raise DownloadCancelled(entry.file_name)
                            handle.write(block)
                            done += len(block)
                            if progress is not None:
                                progress(done, total)
        except httpx.HTTPError as error:
            raise ModelError(
                f"téléchargement interrompu / download interrupted: {error}"
            ) from error
        finally:
            if own_client:
                client.close()
        sha256 = file_sha256(partial)
        if entry.sha256 and sha256 != entry.sha256.lower():
            partial.unlink()
            raise ChecksumError(f"empreinte incorrecte / wrong fingerprint: {entry.file_name}")
        partial.replace(final)
        logger.info("Modèle téléchargé / Model downloaded: %s", entry.file_name)
        return final

    def download_and_install(
        self,
        entry: CatalogEntry,
        progress: Progress | None = None,
        should_cancel: Callable[[], bool] | None = None,
        client=None,
    ) -> InstalledModel:
        """EN : download then install; the downloaded file is then erased.

        FR : télécharge puis installe ; le fichier téléchargé est ensuite effacé.

        TR : indir, sonra kur; indirilen dosya ardından silinir.
        """
        archive = self.download(entry, None, progress, should_cancel, client)
        try:
            return self.install_archive(archive, entry.sha256, source=entry.url)
        finally:
            archive.unlink(missing_ok=True)

    # ------------------------------------------------------------------
    # EN : Offline pack / FR : Pack hors-ligne / TR : Çevrim dışı paket
    # ------------------------------------------------------------------
    def import_files(
        self, archives: list[Path], catalog: list[CatalogEntry]
    ) -> list[InstalledModel]:
        """Import offline pack files / Importe des fichiers .argosmodel (pack hors-ligne) /
        Çevrim dışı paket dosyalarını içe aktar.

        EN : When a file is known to the catalogue, its fingerprint is
             checked. The original files are neither changed nor erased.
        FR : Si un fichier est connu du catalogue, son empreinte est vérifiée.
             Les fichiers d'origine ne sont ni modifiés ni effacés.
        TR : Bir dosya katalogda biliniyorsa parmak izi denetlenir. Özgün dosyalar ne
             değiştirilir ne de silinir.
        """
        known = {entry.file_name: entry.sha256 for entry in catalog}
        return [
            self.install_archive(path, known.get(path.name), source=str(path)) for path in archives
        ]
