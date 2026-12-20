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

"""NLLB-200 extended model tests (step 15) / Tests du modèle étendu NLLB-200 (étape 15) /
NLLB-200 genişletilmiş model testleri (15. adım).

EN : The real model (630 MB) is tried by GitHub ("Models" check). Here, fake
     files are used: pinned sheet, checked download, complete-or-nothing
     installation, shape of the sentences sent to the model, and above all
     that nothing is downloaded without the license being accepted.
FR : Le vrai modèle (630 Mo) est essayé par GitHub (test « Modèles » :
     anglais → kazakh, ouzbek, turkmène, tatar, ouïghour). Ici, on vérifie
     avec des fichiers factices : fiche figée, téléchargement vérifié,
     installation complète ou rien, format des phrases envoyées au modèle,
     et surtout que rien n'est téléchargé sans acceptation de la licence.
TR : Gerçek model (630 MB) GitHub tarafından denenir ("Models" denetimi). Burada sahte dosyalar
     kullanılır: sabitlenmiş kart, denetlenen indirme, ya hep ya hiç kurulum, modele gönderilen
     cümlelerin biçimi ve hepsinden önemlisi, lisans kabul edilmeden hiçbir şeyin indirilmemesi.
"""

import hashlib
import re
import shutil
from dataclasses import replace
from pathlib import Path

import httpx
import pytest
from PySide6.QtWidgets import QLabel, QMessageBox

from runecast.core.settings import Settings, load_settings
from runecast.engines.base import EngineUnavailable
from runecast.engines.models import ChecksumError
from runecast.engines.nllb import (
    NLLB_CODES,
    NllbEngine,
    NllbFile,
    NllbStore,
    load_nllb_catalog,
)
from runecast.ui import main_window
from runecast.ui.i18n import LanguageManager
from runecast.ui.license_dialog import NllbLicenseDialog
from runecast.ui.models_page import ModelsPage


def test_catalog_is_pinned() -> None:
    """EN : pinned sheet, license.
    FR : fiche figée sur une révision précise, avec licence.
    TR : sabitlenmiş kart, lisans.
    """
    catalog = load_nllb_catalog()
    assert re.fullmatch(r"[0-9a-f]{40}", catalog.revision)
    assert catalog.license == "CC-BY-NC-4.0"
    assert {file.name for file in catalog.files} == {
        "config.json",
        "shared_vocabulary.txt",
        "sentencepiece.bpe.model",
        "model.bin",
    }
    url = catalog.url(catalog.files[0])
    assert url.startswith("https://huggingface.co/") and catalog.revision in url


def test_turkic_languages_are_covered() -> None:
    """EN : the 8 Turkic languages and the 15 interface languages are there.

    FR : les 8 langues turciques et les 15 langues de l'interface sont là.

    TR : 8 Türk dili ve 15 arayüz dili mevcut.
    """
    for code in (
        "tr",
        "az",
        "uz",
        "kk",
        "tk",
        "ky",
        "tt",
        "ug",
        "ar",
        "fr",
        "en",
        "es",
        "pt",
        "it",
    ):
        assert code in NLLB_CODES, code
    assert NLLB_CODES["kk"] == "kaz_Cyrl" and NLLB_CODES["ug"] == "uig_Arab"


@pytest.fixture
def files(tmp_path: Path, tokenizer_file: Path) -> dict[str, bytes]:
    """EN : content of the 4 fake files.
    FR : contenu des 4 fichiers factices.
    TR : 4 sahte dosyanın içeriği.
    """
    return {
        "config.json": b"{}",
        "shared_vocabulary.txt": b"a\nb\n",
        "sentencepiece.bpe.model": tokenizer_file.read_bytes(),
        "model.bin": b"poids" * 1000,
    }


def _store(tmp_path: Path, files: dict[str, bytes], wrong: str | None = None) -> NllbStore:
    """EN : fake model whose sheet knows the real fingerprints.

    FR : modèle factice dont la fiche connaît les vraies empreintes.

    TR : kartı gerçek parmak izlerini bilen sahte model.
    """
    catalog = load_nllb_catalog()
    sheet = replace(
        catalog,
        files=tuple(
            NllbFile(
                name,
                len(content),
                "0" * 64 if name == wrong else hashlib.sha256(content).hexdigest(),
            )
            for name, content in files.items()
        ),
    )
    return NllbStore(tmp_path / "models" / "nllb", tmp_path / "downloads", sheet)


def _server(files: dict[str, bytes]) -> httpx.Client:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, content=files[request.url.path.rsplit("/", 1)[-1]])

    return httpx.Client(transport=httpx.MockTransport(handler))


def test_install_and_remove(tmp_path, files) -> None:
    """EN : the 4 files are downloaded, checked, then installed together.

    FR : les 4 fichiers sont téléchargés, vérifiés, puis installés ensemble.

    TR : 4 dosya indiriliyor, denetleniyor, sonra birlikte kuruluyor.
    """
    store = _store(tmp_path, files)
    steps: list[tuple[int, int]] = []
    store.install(progress=lambda d, t: steps.append((d, t)), client=_server(files))
    assert store.installed() and store.verify()
    assert steps[-1] == (sum(map(len, files.values())), sum(map(len, files.values())))
    assert store.size() > sum(
        map(len, files.values())
    )  # EN : + install sheet / FR : + fiche d'installation / TR : + kurulum kartı
    store.remove()
    assert not store.installed()


def test_bad_file_installs_nothing(tmp_path, files) -> None:
    """EN : nothing installed.
    FR : un fichier à l'empreinte fausse : rien n'est installé.
    TR : hiçbir şey kurulmadı.
    """
    store = _store(tmp_path, files, wrong="model.bin")
    with pytest.raises(ChecksumError):
        store.install(client=_server(files))
    assert not store.installed()
    assert not store.folder.exists()


class Seq2Seq:
    """EN : fake CTranslate2 imitating NLLB.
    FR : faux CTranslate2 imitant NLLB.
    TR : NLLB'yi taklit eden sahte CTranslate2.
    """

    batches: list = []

    def __init__(self, path, **options):
        pass

    def translate_batch(self, batch, target_prefix=None, **options):
        Seq2Seq.batches.append((batch, target_prefix))

        class Result:
            def __init__(self, tokens):
                self.hypotheses = [tokens]

        # EN : returns the language prefix then the pieces, without the source code nor "</s>".
        # FR : renvoie le préfixe de langue puis les morceaux, sans le code source ni « </s ».
        # TR : dil önekini, sonra parçaları döndürür; kaynak kod ve "</s>" olmadan.
        return [
            Result(prefix + tokens[1:-1])
            for prefix, tokens in zip(target_prefix, batch, strict=True)
        ]


@pytest.fixture
def installed(tmp_path, files) -> NllbStore:
    store = _store(tmp_path, files)
    store.install(client=_server(files))
    return store


def test_engine_translates(installed: NllbStore) -> None:
    """EN : right format, prefix removed.
    FR : phrases envoyées au bon format, préfixe retiré.
    TR : doğru biçim, önek kaldırıldı.
    """
    Seq2Seq.batches = []
    engine = NllbEngine(installed, translator_factory=Seq2Seq)
    assert engine.supports("en", "kk") and not engine.supports("en", "xx")
    texts = ["Hello, how are you today? The quick brown fox.", ""]
    assert engine.translate(texts, "en", "kk") == texts
    batch, prefix = Seq2Seq.batches[0]
    assert batch[0][0] == "eng_Latn" and batch[0][-1] == "</s>"
    assert prefix == [["kaz_Cyrl"], ["kaz_Cyrl"]]
    engine.unload()
    assert engine._model is None


def test_engine_without_model(tmp_path) -> None:
    """EN : no model: engine unavailable.
    FR : pas de modèle : moteur indisponible.
    TR : model yok: motor kullanılamıyor.
    """
    engine = NllbEngine(NllbStore(tmp_path / "rien", tmp_path / "dl"))
    assert not engine.supports("en", "kk")
    with pytest.raises(EngineUnavailable):
        engine.translate(["Hello"], "en", "kk")


# ----------------------------------------------------------------------
# EN : License and Settings page
# FR : Licence et page des Paramètres
# TR : Lisans ve Ayarlar sayfası
# ----------------------------------------------------------------------
def test_license_dialog_needs_the_box_checked(qtbot) -> None:
    """EN : "Accept and download" stays greyed until the box is checked.

    FR : « Accepter et télécharger » reste grisé tant que la case n'est pas cochée.

    TR : "Kabul et ve indir" kutu işaretlenene kadar soluk kalıyor.
    """
    dialog = NllbLicenseDialog(load_nllb_catalog())
    qtbot.addWidget(dialog)
    assert not dialog.ok_button.isEnabled()
    dialog.accept_check.setChecked(True)
    assert dialog.ok_button.isEnabled()
    texts = " ".join(label.text() for label in dialog.findChildren(QLabel))
    assert "NON COMMERCIALE" in texts and "creativecommons.org" in texts


@pytest.fixture
def page(qtbot, custom_paths) -> ModelsPage:
    widget = ModelsPage(custom_paths)
    qtbot.addWidget(widget)
    yield widget
    widget.shutdown()


def _fake_install(page: ModelsPage, files: dict[str, bytes]):
    def install(progress=None, should_cancel=None, client=None):
        page.nllb.folder.mkdir(parents=True)
        for name, content in files.items():
            (page.nllb.folder / name).write_bytes(content)
        (page.nllb.folder / "runecast-install.json").write_text("{}")

    return install


def test_no_download_without_license(page, monkeypatch, files) -> None:
    """EN : license refused: nothing downloaded.
    FR : licence refusée : rien n'est téléchargé.
    TR : lisans reddedildi: hiçbir şey indirilmedi.
    """
    started = []
    monkeypatch.setattr(page.nllb, "install", lambda *a, **k: started.append(1))
    monkeypatch.setattr(
        NllbLicenseDialog, "exec", lambda dialog: NllbLicenseDialog.DialogCode.Rejected
    )
    page.install_nllb()
    assert started == [] and page.task is None and page.license_date == ""


def test_download_after_license(page, qtbot, monkeypatch, files) -> None:
    """EN : license accepted: date recorded, model installed, no more question afterwards.

    FR : licence acceptée : date notée, modèle installé, plus de question ensuite.

    TR : lisans kabul edildi: tarih kaydedildi, model kuruldu, ardından artık soru yok.
    """
    asked = []
    monkeypatch.setattr(page.nllb, "install", _fake_install(page, files))
    monkeypatch.setattr(
        NllbLicenseDialog,
        "exec",
        lambda dialog: asked.append(1) or NllbLicenseDialog.DialogCode.Accepted,
    )
    with qtbot.waitSignal(page.nllb_license_accepted) as signal:
        page.install_nllb()
    assert re.match(r"\d{4}-\d{2}-\d{2}T", signal.args[0])
    qtbot.waitUntil(lambda: page.task is None, timeout=10_000)
    assert page.nllb.installed()
    assert page.nllb_status.text().startswith("Installé")
    # EN : NLLB languages in "Try" / FR : langues NLLB dans « Essayer » / TR : "Dene"de NLLB dilleri
    assert page.try_from.findData("kk") >= 0
    shutil.rmtree(page.nllb.folder)
    page.refresh()
    page.install_nllb()
    qtbot.waitUntil(lambda: page.task is None, timeout=10_000)
    # EN : asked only once
    # FR : une seule question
    # TR : yalnızca bir kez soruldu
    assert asked == [1]


def test_try_uses_nllb_when_argos_cannot(page, qtbot, monkeypatch, files) -> None:
    """EN : "Try" English → Kazakh goes through NLLB-200 (Argos does not have it).

    FR : « Essayer » anglais → kazakh passe par NLLB-200 (Argos ne l'a pas).

    TR : "Dene" İngilizce → Kazakça NLLB-200 üzerinden geçiyor (Argos'ta yok).
    """
    _fake_install(page, files)()
    page.refresh()
    monkeypatch.setattr(page.nllb_engine, "translate", lambda texts, s, t: ["Сәлем"])
    page.try_from.setCurrentIndex(page.try_from.findData("en"))
    page.try_to.setCurrentIndex(page.try_to.findData("kk"))
    page.try_text.setText("Hello")
    page.try_button.click()
    qtbot.waitUntil(lambda: page.task is None, timeout=10_000)
    assert page.try_result.text() == "Сәлем"


def test_remove_after_confirmation(page, monkeypatch, files) -> None:
    """EN : deletion after confirmation.
    FR : suppression de NLLB-200 après confirmation.
    TR : onaydan sonra silme.
    """
    _fake_install(page, files)()
    page.refresh()
    monkeypatch.setattr(QMessageBox, "question", lambda *a, **k: QMessageBox.StandardButton.No)
    page.remove_nllb()
    assert page.nllb.installed()
    monkeypatch.setattr(QMessageBox, "question", lambda *a, **k: QMessageBox.StandardButton.Yes)
    page.remove_nllb()
    assert not page.nllb.installed()


def test_license_acceptance_is_saved(qtbot, custom_paths, qapp, monkeypatch) -> None:
    """EN : the acceptance is saved at once in the settings.

    FR : l'acceptation est enregistrée tout de suite dans les réglages.

    TR : kabul hemen ayarlara kaydediliyor.
    """
    window = main_window.MainWindow(custom_paths, Settings(), LanguageManager(qapp))
    qtbot.addWidget(window)
    dialog = window.create_settings_dialog()
    qtbot.addWidget(dialog)
    dialog.models_page.nllb_license_accepted.emit("2026-10-31T12:00:00+00:00")
    assert load_settings(custom_paths.settings_file).nllb_license_accepted.startswith("2026-10-31")
    dialog.done(0)
