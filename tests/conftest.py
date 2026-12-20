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

"""Settings shared by all tests / Réglages communs à tous les tests /
Tüm testlerin paylaştığı ayarlar.

EN : - Window tests run "offscreen": Qt draws the windows in memory without
       showing them, so nothing pops up on your desktop, and they also work on
       GitHub's servers, which have no screen.
     - Tests NEVER write into your real RuneCast folders: everything happens
       in temporary folders, deleted after the tests.
FR : - Les tests des fenêtres s'exécutent « hors écran » : Qt dessine les
       fenêtres en mémoire, sans les afficher. Les tests ne font donc rien
       apparaître sur ton bureau, et ils fonctionnent aussi sur les serveurs
       de GitHub, qui n'ont pas d'écran.
     - Les tests n'écrivent JAMAIS dans tes vrais dossiers RuneCast : tout se
       passe dans des dossiers temporaires, effacés après les tests.
TR : - Pencere testleri "offscreen" çalışır: Qt pencereleri göstermeden bellekte çizer; böylece
       masaüstünde hiçbir şey açılmaz ve ekranı olmayan GitHub sunucularında da çalışırlar.
     - Testler gerçek RuneCast klasörlerine ASLA yazmaz: her şey testlerden sonra silinen geçici
       klasörlerde olur.
"""

import os
from pathlib import Path

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from runecast.core import paths  # noqa: E402


@pytest.fixture(autouse=True)
def isolated_location_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """EN : the "emplacement.json" file is kept in a temporary folder.

    FR : le fichier « emplacement.json » est rangé dans un dossier temporaire.

    TR : "emplacement.json" dosyası geçici bir klasörde tutulur.
    """
    location = tmp_path / "standard-config" / paths.LOCATION_FILE_NAME
    monkeypatch.setattr(paths, "location_file", lambda: location)
    return location


@pytest.fixture
def standard_like_paths(tmp_path: Path) -> paths.AppPaths:
    """EN : fake "normal" folders, laid out like on Windows (cache and logs INSIDE
         the large-files folder).

    FR : dossiers « normaux » fictifs, rangés comme sous Windows (le cache et
         les journaux DANS le dossier des gros fichiers).

    TR : Windows'taki gibi düzenlenmiş sahte "normal" klasörler (önbellek ve günlükler büyük
         dosyalar klasörünün İÇİNDE).
    """
    local = tmp_path / "Local" / "RuneCast"
    return paths.AppPaths(
        mode=paths.MODE_NORMAL,
        config_dir=tmp_path / "standard-config",
        data_dir=local,
        cache_dir=local / "Cache",
        log_dir=local / "Logs",
    )


@pytest.fixture
def custom_paths(tmp_path: Path) -> paths.AppPaths:
    """EN : a fake custom folder.
    FR : un dossier personnalisé fictif.
    TR : sahte bir özel klasör.
    """
    return paths.single_folder_paths(tmp_path / "mes-donnees", paths.MODE_CUSTOM)


@pytest.fixture(scope="session")
def tokenizer_file(tmp_path_factory) -> Path:
    """EN : a real, tiny SentencePiece splitter (trained in one second), to try
         the local engines without the real 100 MB models.
    FR : un vrai découpeur SentencePiece, minuscule (entraîné en une seconde),
         pour essayer les moteurs locaux sans les vrais modèles de 100 Mo.
    TR : yerel motorları gerçek 100 MB'lık modeller olmadan denemek için gerçek, minicik bir
         SentencePiece bölücüsü (bir saniyede eğitilir).
    """
    import sentencepiece

    folder = tmp_path_factory.mktemp("spm")
    corpus = folder / "corpus.txt"
    corpus.write_text(
        "\n".join(["Hello, how are you today?", "The quick brown fox jumps.", "Bonjour."] * 40),
        encoding="utf-8",
    )
    sentencepiece.SentencePieceTrainer.train(
        input=str(corpus),
        model_prefix=str(folder / "sp"),
        vocab_size=64,
        hard_vocab_limit=False,
        minloglevel=2,
    )
    return folder / "sp.model"


class MemoryKeyring:
    """EN : in-memory keyring: tests NEVER touch your real keyring.

    FR : trousseau en mémoire : les tests ne touchent JAMAIS ton vrai trousseau.

    TR : bellekteki anahtarlık: testler gerçek anahtarlığına ASLA dokunmaz.
    """

    priority = 1

    def __init__(self) -> None:
        self.passwords: dict[tuple[str, str], str] = {}

    def get_password(self, service: str, name: str) -> str | None:
        return self.passwords.get((service, name))

    def set_password(self, service: str, name: str, value: str) -> None:
        self.passwords[(service, name)] = value

    def delete_password(self, service: str, name: str) -> None:
        self.passwords.pop((service, name), None)


@pytest.fixture(autouse=True)
def memory_keyring(monkeypatch: pytest.MonkeyPatch) -> MemoryKeyring:
    """EN : replaces the keyring.
    FR : remplace le trousseau du système pendant chaque test.
    TR : anahtarlığın yerine geçer.
    """
    from runecast.core import secrets

    fake = MemoryKeyring()
    monkeypatch.setattr(secrets, "_system_keyring", lambda: fake)
    return fake


@pytest.fixture(autouse=True)
def online_translation_allowed():
    """EN : reopen the local-mode lock.
    FR : rouvre le verrou du mode local après chaque test.
    TR : yerel mod kilidini yeniden aç.
    """
    yield
    from runecast.engines.online import allow_online_translation

    allow_online_translation(True)


@pytest.fixture(autouse=True)
def clean_up_qt_objects():
    """EN : after each test, delete the closed windows and free the memory, at once.
    FR : après chaque test, supprime les fenêtres fermées et libère la mémoire, tout de suite.
    TR : her testten sonra kapatılan pencereleri sil ve belleği hemen boşalt.

    EN : Without this, Python cleaned up a window of an earlier test at a random
         moment of the next test, sometimes from a background job's thread:
         Qt then stopped the program on Windows ("Fatal Python error:
         Aborted").
    FR : Sans cela, Python nettoyait une fenêtre d'un test précédent à un moment
         quelconque du test suivant, parfois depuis le fil d'un travail en
         arrière-plan : Qt arrêtait alors le programme sous Windows (« Fatal
         Python error: Aborted »).
    TR : Bu olmadan Python, önceki bir testin penceresini bir sonraki testin
         rastgele bir anında, bazen bir arka plan işinin iş parçacığından
         temizliyordu: Qt o zaman programı Windows'ta durduruyordu ("Fatal
         Python error: Aborted").
    """
    yield
    import gc

    from PySide6.QtCore import QCoreApplication, QEvent

    app = QCoreApplication.instance()
    if app is not None:
        app.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    gc.collect()
