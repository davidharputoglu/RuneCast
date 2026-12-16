# SPDX-License-Identifier: GPL-3.0-or-later
#
# RuneCast — traduction de jeux vidéo et d'utilitaires / video game and utility translation
# Copyright (C) 2026 HARPUTOGLU David
# Créé par HARPUTOGLU David, aidé par l'IA / Created by HARPUTOGLU David, assisted by AI
# Contact : kasparof57@gmail.com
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

"""Test de démarrage d'une version installée / Start-up test of an installed build.

FR : « runecast --smoke-test » vérifie qu'une version fabriquée (.exe, .deb,
     .rpm) contient bien tout ce qu'il faut : bibliothèques de traduction
     locale, trousseau, certificats pour internet, polices, icônes,
     traductions, et qu'elle ouvre sa fenêtre. GitHub le lance après avoir
     installé chaque fichier ; tu peux aussi le lancer toi-même. Il travaille
     dans un dossier temporaire : tes réglages ne sont jamais touchés.
EN : "runecast --smoke-test" checks that a built version (.exe, .deb, .rpm)
     contains everything it needs: local translation libraries, keyring,
     internet certificates, fonts, icons, translations, and that it opens its
     window. GitHub runs it after installing each file; you can run it
     yourself too. It works in a temporary folder: your settings are never
     touched.
"""

import sys
import tempfile
from collections.abc import Callable
from pathlib import Path

# FR : Une vérification renvoie un court texte (le détail) ou lève une erreur.
# EN : A check returns a short text (the detail) or raises an error.
Check = Callable[[], str]


def _check_local_translation() -> str:
    """FR : CTranslate2 et SentencePiece se chargent. EN : both libraries load."""
    import ctranslate2
    import sentencepiece

    types = ctranslate2.get_supported_compute_types("cpu")
    if "int8" not in types and "int8_float32" not in types:
        raise RuntimeError(f"int8 indisponible / int8 unavailable: {sorted(types)}")
    sentencepiece.SentencePieceProcessor()
    return f"ctranslate2 {ctranslate2.__version__}, sentencepiece {sentencepiece.__version__}"


def _check_internet_certificates() -> str:
    """FR : les certificats (connexions sécurisées) sont livrés. EN : certificates ship."""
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
    """FR : le module du trousseau se charge. EN : the keyring module loads.

    FR : Sur une machine sans trousseau (serveur de test), RuneCast utilise
         son fichier de repli : ce n'est pas une erreur.
    EN : On a machine without a keyring (test server), RuneCast uses its
         fallback file: this is not an error.
    """
    import keyring

    return type(keyring.get_keyring()).__module__


def _check_resources() -> str:
    """FR : icônes, polices, thèmes, catalogues, traductions. EN : bundled resources."""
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
    """FR : la fenêtre s'ouvre, en anglais et en arabe. EN : the window opens.

    FR : Les traductions de Qt lui-même (« Cancel » → « Annuler ») sont
         vérifiées aussi : elles viennent d'un autre dossier que celles de
         RuneCast.
    EN : Qt's own translations are checked too: they come from another folder
         than the RuneCast ones.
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
    """Lance toutes les vérifications / Run every check.

    FR : Affiche une ligne par vérification et renvoie 0 si tout va bien,
         1 sinon (pour que GitHub signale l'échec). Avec « report », le même
         texte est aussi écrit dans ce fichier.
    EN : Prints one line per check and returns 0 when all is well, 1
         otherwise (so that GitHub reports the failure). With "report", the
         same text is also written to that file.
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
        # FR : on rapporte toute erreur, quelle qu'elle soit. EN : report any error.
        except Exception as error:
            failures += 1
            say(f"  ÉCHEC / FAILED  {label} : {type(error).__name__}: {error}")
        else:
            say(f"  OK  {label} : {detail}")
    say("Résultat / Result: " + ("OK" if failures == 0 else f"{failures} ÉCHEC(S) / FAILURE(S)"))
    return 0 if failures == 0 else 1
