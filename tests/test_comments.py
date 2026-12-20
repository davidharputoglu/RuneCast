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

"""Comment language tests / Tests des langues des commentaires / Yorum dili testleri.

EN : Every comment of the project is written in three languages, in this
     order: English, French, then Turkish (the author's decision of
     16 December 2026). This test finds every comment and docstring that has
     an "FR :" part and checks that it also has "EN :" before it and "TR :"
     after it. A new comment written in only one or two languages makes the
     tests fail.
FR : Chaque commentaire du projet est écrit en trois langues, dans cet ordre :
     anglais, français, puis turc (décision de l'auteur du 16 décembre 2026).
     Ce test trouve chaque commentaire et chaque docstring qui a une partie
     « FR : » et vérifie qu'il a aussi « EN : » avant et « TR : » après. Un
     nouveau commentaire écrit dans une ou deux langues seulement fait échouer
     les tests.
TR : Projenin her yorumu üç dilde, şu sırayla yazılır: İngilizce, Fransızca,
     sonra Türkçe (yazarın 16 Aralık 2026 kararı). Bu test "FR :" bölümü olan
     her yorumu ve docstring'i bulur ve önünde "EN :", arkasında "TR :" da
     olduğunu denetler. Yalnızca bir veya iki dilde yazılmış yeni bir yorum
     testlerin başarısız olmasına yol açar.
"""

import ast
import re
from pathlib import Path

import pytest

# EN : Project root folder (the parent of the "tests" folder).
# FR : Dossier racine du projet (le parent du dossier « tests »).
# TR : Projenin kök klasörü ("tests" klasörünün üstü).
ROOT = Path(__file__).resolve().parent.parent

# EN : Files whose comments are checked.
# FR : Fichiers dont les commentaires sont vérifiés.
# TR : Yorumları denetlenen dosyalar.
CHECKED = sorted(
    [
        path
        for folder in ("src", "tools", "tests", "packaging")
        for path in (ROOT / folder).rglob("*.py")
    ]
    + list((ROOT / "packaging").rglob("*.spec"))
    + list((ROOT / ".github" / "workflows").glob("*.yml"))
    + [ROOT / "pyproject.toml"]
)

MARKER = re.compile(r"(?:^|\s)(EN|FR|TR) : ")


def comment_units(text: str) -> list[tuple[int, str]]:
    """EN : comment blocks and trailing comments, with their first line number.
    FR : blocs de commentaires et commentaires en fin de ligne, avec leur 1re ligne.
    TR : yorum blokları ve satır sonu yorumları, ilk satır numaralarıyla.
    """
    units: list[tuple[int, str]] = []
    block: list[str] = []
    start = 0
    for number, line in enumerate(text.splitlines(), start=1):
        stripped = line.lstrip()
        if stripped.startswith("#"):
            if not block:
                start = number
            block.append(stripped)
            continue
        if block:
            units.append((start, "\n".join(block)))
            block = []
        if "  # " in line:
            units.append((number, line.split("  # ", 1)[1]))
    if block:
        units.append((start, "\n".join(block)))
    return units


def docstring_units(text: str) -> list[tuple[int, str]]:
    """EN : every docstring. FR : chaque docstring. TR : her docstring."""
    units = []
    for node in ast.walk(ast.parse(text)):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            doc = ast.get_docstring(node, clean=False)
            if doc is not None:
                units.append((node.body[0].lineno, doc))
    return units


def problems_in(path: Path) -> list[str]:
    """EN : comments whose languages are missing or out of order.
    FR : commentaires dont des langues manquent ou sont dans le désordre.
    TR : dilleri eksik veya sırası bozuk yorumlar.
    """
    text = path.read_text(encoding="utf-8")
    units = comment_units(text)
    if path.suffix == ".py":
        units += docstring_units(text)
    problems = []
    for line, unit in units:
        found = [match.group(1) for match in MARKER.finditer(unit)]
        if "FR" not in found:
            continue
        first = {code: found.index(code) for code in ("EN", "FR", "TR") if code in found}
        if len(first) < 3 or not first["EN"] < first["FR"] < first["TR"]:
            problems.append(f"{path.relative_to(ROOT).as_posix()}:{line} → {' '.join(found)}")
    return problems


def test_files_are_found() -> None:
    """EN : sanity check. FR : vérification de base. TR : temel denetim."""
    assert len(CHECKED) > 50


@pytest.mark.parametrize("path", CHECKED, ids=lambda path: path.relative_to(ROOT).as_posix())
def test_comments_are_in_three_languages(path: Path) -> None:
    """EN : English, then French, then Turkish.
    FR : anglais, puis français, puis turc.
    TR : İngilizce, sonra Fransızca, sonra Türkçe.
    """
    assert problems_in(path) == []


def test_a_two_language_comment_is_caught(tmp_path) -> None:
    """EN : an old-style comment (French then English only) is reported.
    FR : un commentaire à l'ancienne (français puis anglais seulement) est signalé.
    TR : eski tarzda bir yorum (yalnızca Fransızca, sonra İngilizce) bildirilir.
    """
    sample = ROOT / "tests" / "_sample_comment.py"
    try:
        sample.write_text("# FR : bonjour\n# EN : hello\nx = 1\n", encoding="utf-8")
        assert problems_in(sample) == ["tests/_sample_comment.py:1 → FR EN"]
    finally:
        sample.unlink()
