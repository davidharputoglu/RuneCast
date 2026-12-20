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

"""Tests for the "About" information / Tests des informations « À propos » /
"Hakkında" bilgilerinin testleri.

EN : These tests automatically check that the mandatory mentions from the
     specification are present and exact. If someone changes them by mistake,
     the tests fail.
FR : Ces tests vérifient automatiquement que les mentions obligatoires du
     cahier des charges sont présentes et exactes. Si quelqu'un les modifie
     par erreur, les tests échouent.
TR : Bu testler şartnamedeki zorunlu bilgilerin var ve doğru olduğunu otomatik olarak denetler.
     Biri onları yanlışlıkla değiştirirse testler başarısız olur.
"""

import re

from runecast import __main__ as cli
from runecast import about


def test_credit_line_is_exact() -> None:
    """EN : exact wording. FR : la mention exigée est écrite mot pour mot. TR : tam ifade."""
    assert about.CREDIT_LINE_FR == "Créé par HARPUTOGLU David, aidé par l'IA"


def test_contact_email_is_exact() -> None:
    """EN : correct contact address.
    FR : l'adresse de contact est la bonne.
    TR : doğru iletişim adresi.
    """
    assert about.CONTACT_EMAIL == "kasparof57@gmail.com"


def test_license_is_gpl3_or_later() -> None:
    """EN : license is GPLv3 or later.
    FR : la licence est GPLv3 ou ultérieure.
    TR : lisans GPLv3 veya daha sonrası.
    """
    assert about.LICENSE_SPDX == "GPL-3.0-or-later"


def test_version_looks_valid() -> None:
    """EN : version format. FR : la version a la forme 0.1.0 ou 0.1.0.dev0. TR : sürüm biçimi."""
    assert re.fullmatch(r"\d+\.\d+\.\d+(\.dev\d+)?", about.APP_VERSION)


def test_about_text_contains_every_mention() -> None:
    """EN : About text has everything.
    FR : le texte « À propos » contient tout.
    TR : Hakkında metni her şeyi içeriyor.
    """
    text = about.about_text()
    for expected in (
        about.APP_NAME,
        about.APP_VERSION,
        about.CREDIT_LINE_FR,
        about.CREDIT_LINE_EN,
        about.CONTACT_EMAIL,
        about.LICENSE_SPDX,
        about.REPOSITORY_URL,
    ):
        assert expected in text


def test_command_line_version(capsys) -> None:
    """EN : "runecast --version" prints the credits and succeeds.

    FR : « runecast --version » affiche les crédits et réussit.

    TR : "runecast --version" emeği geçenleri yazdırır ve başarılı olur.
    """
    exit_code = cli.main(["--version"])
    printed = capsys.readouterr().out
    assert exit_code == 0
    assert about.CREDIT_LINE_FR in printed
    assert about.CONTACT_EMAIL in printed


def test_version_label_of_a_test_build() -> None:
    """EN : a test build shows its build number.

    FR : la version de test affiche son numéro de fabrication.

    TR : bir deneme sürümü üretim numarasını gösterir.
    """
    assert about.version_label({}) == about.APP_VERSION
    assert about.version_label({"channel": "local", "number": ""}) == about.APP_VERSION
    assert (
        about.version_label({"channel": "dev", "number": "12"}) == f"{about.APP_VERSION} (dev 12)"
    )


def test_build_info_from_the_source_code_is_empty() -> None:
    """EN : from the source code, no build information.

    FR : depuis le code source, pas d'informations de fabrication.

    TR : kaynak koddan üretim bilgisi yok.
    """
    assert about.build_info() == {}
    assert about.APP_VERSION_LABEL == about.APP_VERSION


def test_build_info_file_is_read(tmp_path, monkeypatch) -> None:
    """EN : the build file is read.
    FR : le fichier ajouté par la fabrication est lu.
    TR : üretim dosyası okunuyor.
    """
    (tmp_path / about.BUILD_INFO_FILE).write_text(
        '{"channel": "dev", "number": 7, "commit": "abc1234"}', encoding="utf-8"
    )
    monkeypatch.setattr(about, "resource_path", lambda *parts: tmp_path.joinpath(*parts))
    assert about.build_info() == {"channel": "dev", "number": "7", "commit": "abc1234"}
    assert "Fabrication / Build : abc1234" in about.about_text()
