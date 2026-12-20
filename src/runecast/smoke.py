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

"""Start-up test of an installed build / Test de démarrage d'une version installée /
Kurulu bir sürümün başlatma testi.

EN : "runecast --smoke-test" checks that a built version (.exe, .deb, .rpm)
     contains everything it needs: local translation libraries, keyring,
     internet certificates, fonts, icons, translations, and that it opens its
     window. GitHub runs it after installing each file; you can run it
     yourself too. It works in a temporary folder: your settings are never
     touched.
FR : « runecast --smoke-test » vérifie qu'une version fabriquée (.exe, .deb,
     .rpm) contient bien tout ce qu'il faut : bibliothèques de traduction
     locale, trousseau, certificats pour internet, polices, icônes,
     traductions, et qu'elle ouvre sa fenêtre. GitHub le lance après avoir
     installé chaque fichier ; tu peux aussi le lancer toi-même. Il travaille
     dans un dossier temporaire : tes réglages ne sont jamais touchés.
TR : "runecast --smoke-test", üretilmiş bir sürümün (.exe, .deb, .rpm) ihtiyaç duyduğu her şeyi
     içerdiğini denetler: yerel çeviri kitaplıkları, anahtarlık, internet sertifikaları, yazı
     tipleri, simgeler, çeviriler; ayrıca penceresini açtığını da denetler. GitHub onu her
     dosyayı kurduktan sonra çalıştırır; sen de kendin çalıştırabilirsin. Geçici bir klasörde
     çalışır: ayarlarına asla dokunulmaz.
"""

import sys
import tempfile
from collections.abc import Callable
from pathlib import Path

# EN : A check returns a short text (the detail) or raises an error.
# FR : Une vérification renvoie un court texte (le détail) ou lève une erreur.
# TR : Bir denetim kısa bir metin (ayrıntı) döndürür veya bir hata yükseltir.
Check = Callable[[], str]


def _check_local_translation() -> str:
    """EN : both libraries load.
    FR : CTranslate2 et SentencePiece se chargent.
    TR : iki kitaplık da yükleniyor.
    """
    import ctranslate2
    import sentencepiece

    types = ctranslate2.get_supported_compute_types("cpu")
    if "int8" not in types and "int8_float32" not in types:
        raise RuntimeError(f"int8 indisponible / int8 unavailable: {sorted(types)}")
    sentencepiece.SentencePieceProcessor()
    return f"ctranslate2 {ctranslate2.__version__}, sentencepiece {sentencepiece.__version__}"


def _check_internet_certificates() -> str:
    """EN : certificates ship.
    FR : les certificats (connexions sécurisées) sont livrés.
    TR : sertifikalar paketle birlikte geliyor.
    """
    import ssl

    import certifi
    import httpx

    bundle = Path(certifi.where())
    if not bundle.is_file():
        raise FileNotFoundError(bundle)
    ssl.create_default_context(cafile=str(bundle))
    httpx.Client().close()
    return f"httpx {httpx.__version__}"


def _check_keyring() -> str:
    """EN : the keyring module loads.
    FR : le module du trousseau se charge.
    TR : anahtarlık modülü yükleniyor.

    EN : On a machine without a keyring (test server), RuneCast uses its
         fallback file: this is not an error.
    FR : Sur une machine sans trousseau (serveur de test), RuneCast utilise
         son fichier de repli : ce n'est pas une erreur.
    TR : Anahtarlığı olmayan bir makinede (test sunucusu) RuneCast yedek dosyasını kullanır: bu
         bir hata değildir.
    """
    import keyring

    return type(keyring.get_keyring()).__module__


def _check_resources() -> str:
    """EN : bundled resources.
    FR : icônes, polices, thèmes, catalogues, traductions.
    TR : paketle gelen kaynaklar.
    """
    from runecast.resources import resource_path

    needed = [
        resource_path("icons", "runecast-256.png"),
        resource_path("fonts", "NotoSans-Regular.ttf"),
        resource_path("fonts", "NotoSansArabic-Regular.ttf"),
        resource_path("translations", "runecast_en.qm"),
        resource_path("translations", "runecast_ar.qm"),
        resource_path("models", "argos-catalog.json"),
        resource_path("models", "nllb-catalog.json"),
    ]
    missing = [str(path) for path in needed if not path.is_file()]
    if missing:
        raise FileNotFoundError(", ".join(missing))
    return f"{len(needed)} fichiers / files"


def _check_window() -> str:
    """EN : the window opens.
    FR : la fenêtre s'ouvre, en anglais et en arabe.
    TR : pencere açılıyor.

    EN : Qt's own translations are checked too: they come from another folder
         than the RuneCast ones.
    FR : Les traductions de Qt lui-même (« Cancel » → « Annuler ») sont
         vérifiées aussi : elles viennent d'un autre dossier que celles de
         RuneCast.
    TR : Qt'nin kendi çevirileri de denetlenir: RuneCast'inkilerden farklı bir klasörden
         gelirler.
    """
    from PySide6.QtCore import QCoreApplication, QLibraryInfo
    from PySide6.QtWidgets import QApplication

    from runecast.core.paths import MODE_CUSTOM, single_folder_paths
    from runecast.core.settings import Settings
    from runecast.ui.app import create_application
    from runecast.ui.i18n import LanguageManager
    from runecast.ui.main_window import MainWindow

    qt_translations = Path(QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath))
    if not (qt_translations / "qtbase_fr.qm").is_file():
        raise FileNotFoundError(qt_translations / "qtbase_fr.qm")

    with tempfile.TemporaryDirectory(prefix="runecast-smoke-") as folder:
        paths = single_folder_paths(Path(folder), MODE_CUSTOM)
        paths.create()
        app = create_application(sys.argv[:1])
        languages = LanguageManager(app)
        languages.apply("en")
        window = MainWindow(paths, Settings(), languages)
        window.show()
        QApplication.processEvents()
        english = QCoreApplication.translate("FirstRunWizard", "Bienvenue dans RuneCast")
        if english != "Welcome to RuneCast":
            raise RuntimeError(f"traduction anglaise / English translation: {english!r}")
        languages.apply("ar")
        QApplication.processEvents()
        if not window.isRightToLeft():
            raise RuntimeError("arabe : pas de droite à gauche / Arabic: not right-to-left")
        languages.apply("fr")
        window.close()
        QApplication.processEvents()
        return f"{app.platformName()}, Qt {QLibraryInfo.version().toString()}"


CHECKS: list[tuple[str, Check]] = [
    ("Traduction locale / Local translation", _check_local_translation),
    ("Certificats internet / Internet certificates", _check_internet_certificates),
    ("Trousseau / Keyring", _check_keyring),
    ("Ressources / Resources", _check_resources),
    ("Fenêtre / Window", _check_window),
]


def smoke_test(checks: list[tuple[str, Check]] | None = None, report: str | None = None) -> int:
    """Run every check / Lance toutes les vérifications / Tüm denetimleri çalıştır.

    EN : Prints one line per check and returns 0 when all is well, 1
         otherwise (so that GitHub reports the failure). With "report", the
         same text is also written to that file.
    FR : Affiche une ligne par vérification et renvoie 0 si tout va bien,
         1 sinon (pour que GitHub signale l'échec). Avec « report », le même
         texte est aussi écrit dans ce fichier.
    TR : Her denetim için bir satır yazdırır; her şey yolundaysa 0, aksi halde 1 döndürür
         (GitHub başarısızlığı bildirsin diye). "report" verilirse aynı metin o dosyaya da
         yazılır.
    """
    from runecast import about

    if sys.stdout is not None and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    lines: list[str] = []

    def say(line: str) -> None:
        lines.append(line)
        print(line, flush=True)
        if report:
            Path(report).write_text("\n".join(lines) + "\n", encoding="utf-8")

    say(f"{about.APP_NAME} {about.APP_VERSION_LABEL} : test de démarrage / start-up test")
    failures = 0
    for label, check in checks if checks is not None else CHECKS:
        try:
            detail = check()
        # EN : report any error.
        # FR : on rapporte toute erreur, quelle qu'elle soit.
        # TR : her türlü hatayı bildir.
        except Exception as error:
            failures += 1
            say(f"  ÉCHEC / FAILED  {label} : {type(error).__name__}: {error}")
        else:
            say(f"  OK  {label} : {detail}")
    say("Résultat / Result: " + ("OK" if failures == 0 else f"{failures} ÉCHEC(S) / FAILURE(S)"))
    return 0 if failures == 0 else 1
