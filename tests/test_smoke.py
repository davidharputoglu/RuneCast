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

"""Tests of the start-up test / Tests du test de démarrage / Başlatma testinin testleri.

EN : The start-up test checks installed builds (.exe, .deb, .rpm). Here we
     check that it reports a failure, and that it passes when RuneCast runs
     from the source code.
FR : Le test de démarrage sert à vérifier les versions installées (.exe,
     .deb, .rpm). Ici, on vérifie qu'il signale bien un échec, et qu'il
     passe quand RuneCast est lancé depuis le code source.
TR : Başlatma testi kurulu sürümleri (.exe, .deb, .rpm) denetler. Burada bir başarısızlığı
     bildirdiğini ve RuneCast kaynak koddan çalıştığında geçtiğini denetliyoruz.
"""

import os
import subprocess
import sys

from runecast.__main__ import build_parser
from runecast.smoke import smoke_test


def _broken() -> str:
    raise FileNotFoundError("absent.qm")


def test_all_checks_pass(capsys) -> None:
    """EN : all good: exit code 0.
    FR : tout va bien : code 0.
    TR : her şey yolunda: çıkış kodu 0.
    """
    assert smoke_test([("Un", lambda: "détail")]) == 0
    output = capsys.readouterr().out
    assert "OK  Un : détail" in output
    assert "Résultat / Result: OK" in output


def test_a_failure_is_reported(capsys) -> None:
    """EN : failure reported.
    FR : une vérification ratée : code 1, avec la raison.
    TR : başarısızlık bildiriliyor.
    """
    assert smoke_test([("Un", lambda: "détail"), ("Deux", _broken)]) == 1
    output = capsys.readouterr().out
    assert "ÉCHEC / FAILED  Deux : FileNotFoundError: absent.qm" in output
    assert "1 ÉCHEC(S)" in output


def test_report_file(tmp_path, capsys) -> None:
    """EN : the report is also written to a file (Windows without a console).

    FR : le rapport est aussi écrit dans un fichier (Windows sans console).

    TR : rapor bir dosyaya da yazılıyor (konsolsuz Windows).
    """
    report = tmp_path / "rapport.txt"
    assert smoke_test([("Deux", _broken)], report=str(report)) == 1
    text = report.read_text(encoding="utf-8")
    assert "ÉCHEC / FAILED  Deux" in text
    assert text.rstrip().endswith("1 ÉCHEC(S) / FAILURE(S)")


def test_option_is_hidden() -> None:
    """EN : hidden. FR : option réservée aux vérifications : absente de l'aide. TR : gizli."""
    parser = build_parser()
    assert parser.parse_args(["--smoke-test"]).smoke_test == ""
    assert parser.parse_args(["--smoke-test", "r.txt"]).smoke_test == "r.txt"
    assert parser.parse_args([]).smoke_test is None
    assert "--smoke-test" not in parser.format_help()


def test_real_checks_pass_from_source(tmp_path) -> None:
    """EN : from the source code, every real check passes.
         Run in a separate program, so the language of the other tests is
         not changed.
    FR : depuis le code source, toutes les vraies vérifications passent.
         Lancé dans un programme séparé, pour ne pas changer la langue des
         autres tests.
    TR : kaynak koddan tüm gerçek denetimler geçiyor.
         Diğer testlerin dili değişmesin diye ayrı bir programda çalıştırılır.
    """
    env = {**os.environ, "QT_QPA_PLATFORM": "offscreen", "HOME": str(tmp_path)}
    result = subprocess.run(
        [sys.executable, "-m", "runecast", "--smoke-test"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
        timeout=120,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "Résultat / Result: OK" in result.stdout
