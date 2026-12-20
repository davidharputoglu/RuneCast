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

"""Update the interface translations / Met à jour les traductions de l'interface /
Arayüz çevirilerini güncelle.

EN : Two operations, with Qt's official tools (shipped with PySide6):
       1. "lupdate" re-reads all RuneCast code and updates the
          translations/runecast_<language>.ts files: new texts are added (to be
          translated), removed texts are dropped, existing translations kept.
       2. "lrelease" compiles these files into .qm, the fast format RuneCast
          reads at start-up (src/runecast/resources/translations folder).
     .ts files are text (XML): they can be reviewed and fixed with Qt Linguist
     ("uv run pyside6-linguist") or on a collaborative translation platform
     such as Weblate.

FR : Deux opérations, avec les outils officiels de Qt (fournis avec PySide6) :
       1. « lupdate » relit tout le code de RuneCast et met à jour les fichiers
          translations/runecast_<langue>.ts : les nouveaux textes y sont
          ajoutés (à traduire), les textes disparus sont retirés, et les
          traductions existantes sont conservées.
       2. « lrelease » compile ces fichiers en .qm, le format rapide que
          RuneCast lit au démarrage (dossier src/runecast/resources/translations).
     Les fichiers .ts sont du texte (XML) : ils peuvent être relus et corrigés
     avec Qt Linguist (« uv run pyside6-linguist ») ou sur une plateforme de
     traduction collaborative comme Weblate.

TR : Qt'nin resmî araçlarıyla (PySide6 ile gelir) iki işlem:
     1. "lupdate" tüm RuneCast kodunu yeniden okur ve translations/runecast_<dil>.ts dosyalarını
     günceller: yeni metinler eklenir (çevrilecek), kaldırılan metinler çıkarılır, var olan
     çeviriler korunur.
     2. "lrelease" bu dosyaları, RuneCast'in başlangıçta okuduğu hızlı biçim olan .qm
     dosyalarına derler (src/runecast/resources/translations klasörü). .ts dosyaları metindir
     (XML): Qt Linguist ("uv run pyside6-linguist") ile veya Weblate gibi ortak bir çeviri
     platformunda gözden geçirilip düzeltilebilir.

Usage / Utilisation / Kullanım :
    uv run python tools/update_translations.py
"""

import shutil
import subprocess
import sys
from pathlib import Path

# EN : The script runs from the project folder: make the RuneCast code
#      importable to read the list of languages.
# FR : Le script est lancé depuis le dossier du projet : on rend le code de
#      RuneCast importable pour lire la liste des langues.
# TR : Betik proje klasöründen çalışır: dil listesini okumak için RuneCast kodunu içe
#      aktarılabilir yap.
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from runecast.core.languages import SOURCE_LANGUAGE, translated_languages  # noqa: E402

SOURCE_DIR = ROOT / "src" / "runecast"
TS_DIR = ROOT / "translations"
QM_DIR = SOURCE_DIR / "resources" / "translations"


def tool(name: str) -> str:
    """EN : path of a Qt tool.
    FR : chemin d'un outil Qt (pyside6-lupdate…).
    TR : bir Qt aracının yolu.
    """
    path = shutil.which(name)
    if path is None:
        raise SystemExit(f"Outil introuvable / Tool not found: {name} (lancer avec « uv run »)")
    return path


def source_files(source_dir: Path = SOURCE_DIR) -> list[str]:
    """EN : every RuneCast Python file.
    FR : tous les fichiers Python de RuneCast.
    TR : tüm RuneCast Python dosyaları.
    """
    return [str(path) for path in sorted(source_dir.rglob("*.py"))]


def ts_file(code: str, ts_dir: Path = TS_DIR) -> Path:
    """EN : .ts file of a language. FR : fichier .ts d'une langue. TR : bir dilin .ts dosyası."""
    return ts_dir / f"runecast_{code}.ts"


def qm_file(code: str, qm_dir: Path = QM_DIR) -> Path:
    """EN : .qm file of a language. FR : fichier .qm d'une langue. TR : bir dilin .qm dosyası."""
    return qm_dir / f"runecast_{code}.qm"


def run_lupdate(ts_dir: Path = TS_DIR) -> None:
    """EN : update .ts files from code.
    FR : met à jour les fichiers .ts depuis le code.
    TR : .ts dosyalarını koddan güncelle.
    """
    ts_dir.mkdir(parents=True, exist_ok=True)
    for code in translated_languages():
        subprocess.run(
            [
                tool("pyside6-lupdate"),
                *source_files(),
                # EN : no line numbers, so .ts files only change when texts change.
                # FR : pas de numéros de ligne : les .ts ne changent que si les textes changent.
                # TR : satır numarası yok; böylece .ts dosyaları yalnızca metinler değiştiğinde
                #      değişir.
                "-locations",
                "none",
                "-no-obsolete",
                "-source-language",
                SOURCE_LANGUAGE,
                "-target-language",
                code,
                "-ts",
                str(ts_file(code, ts_dir)),
            ],
            check=True,
            capture_output=True,
        )


def run_lrelease(ts_dir: Path = TS_DIR, qm_dir: Path = QM_DIR) -> None:
    """EN : compile .ts files into .qm.
    FR : compile les .ts en .qm.
    TR : .ts dosyalarını .qm olarak derle.
    """
    qm_dir.mkdir(parents=True, exist_ok=True)
    for code in translated_languages():
        subprocess.run(
            [
                tool("pyside6-lrelease"),
                str(ts_file(code, ts_dir)),
                "-qm",
                str(qm_file(code, qm_dir)),
            ],
            check=True,
            capture_output=True,
        )


def main() -> int:
    """Script entry point / Point d'entrée du script / Betiğin giriş noktası."""
    print("Mise à jour des traductions / Updating translations...")
    run_lupdate()
    run_lrelease()
    for code in translated_languages():
        print(f"  OK  {ts_file(code).relative_to(ROOT)} -> {qm_file(code).relative_to(ROOT)}")
    print("Terminé / Done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
