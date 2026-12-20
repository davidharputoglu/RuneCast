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

"""RuneCast "About" information / Informations « À propos » de RuneCast /
RuneCast "Hakkında" bilgileri.

EN : This module gathers in one place the mandatory mentions required by the
     specification (author, "assisted by AI" mention, contact, license). The
     "About" window (step 4) and the legal pages (step 34) will read them from
     here, so they are never written twice and can never disagree.

FR : Ce module rassemble en un seul endroit les mentions obligatoires du cahier
     des charges (auteur, mention « aidé par l'IA », contact, licence). La
     fenêtre « À propos » (étape 4) et les pages légales (étape 34) viendront
     les lire ici : ainsi, elles ne sont jamais écrites deux fois et ne peuvent
     pas se contredire.

TR : Bu modül, şartnamenin istediği zorunlu bilgileri (yazar, "yapay zekâ yardımıyla" notu,
     iletişim, lisans) tek bir yerde toplar. "Hakkında" penceresi (4. adım) ve yasal sayfalar
     (34. adım) onları buradan okur; böylece asla iki kez yazılmaz ve birbiriyle çelişmez.
"""

import json

from runecast import __version__
from runecast.resources import resource_path

# EN : Application name, as displayed everywhere.
# FR : Nom de l'application, tel qu'il s'affiche partout.
# TR : Uygulamanın adı, her yerde göründüğü biçimiyle.
APP_NAME = "RuneCast"

# EN : Application version (taken from runecast/__init__.py).
# FR : Version de l'application (reprise de runecast/__init__.py).
# TR : Uygulamanın sürümü (runecast/__init__.py'den alınır).
APP_VERSION = __version__

# EN : File only added to the builds made by GitHub (packaging/runecast.spec):
#      build number and commit. It tells exactly which test build is installed.
# FR : Fichier ajouté seulement dans les versions fabriquées par GitHub
#      (packaging/runecast.spec) : numéro de fabrication et commit. Il permet
#      de savoir exactement quelle version de test est installée.
# TR : Yalnızca GitHub'ın ürettiği sürümlere eklenen dosya (packaging/runecast.spec): üretim
#      numarası ve commit. Hangi deneme sürümünün kurulu olduğunu tam olarak gösterir.
BUILD_INFO_FILE = "build-info.json"


def build_info() -> dict[str, str]:
    """Build information / Informations de fabrication / Üretim bilgileri.

    EN : Empty dictionary when RuneCast runs from the source code.
    FR : Dictionnaire vide quand RuneCast est lancé depuis le code source.
    TR : RuneCast kaynak koddan çalıştığında boş sözlük.
    """
    path = resource_path(BUILD_INFO_FILE)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return {str(key): str(value) for key, value in data.items()} if isinstance(data, dict) else {}


def version_label(info: dict[str, str] | None = None) -> str:
    """Displayed version / Version affichée / Görüntülenen sürüm.

    EN : "0.1.18" from the source code, "0.1.18 (dev 12)" for the 12th test
         build made by GitHub.
    FR : « 0.1.18 » depuis le code source, « 0.1.18 (dev 12) » pour la 12e
         version de test fabriquée par GitHub.
    TR : Kaynak koddan "0.1.18", GitHub'ın ürettiği 12. deneme sürümü için "0.1.18 (dev 12)".
    """
    info = build_info() if info is None else info
    number = info.get("number")
    if info.get("channel") == "dev" and number:
        return f"{APP_VERSION} (dev {number})"
    return APP_VERSION


# EN : Version shown in the interface.
# FR : Version affichée partout dans l'interface.
# TR : Arayüzde gösterilen sürüm.
APP_VERSION_LABEL = version_label()

# EN : Project author.
# FR : Auteur du projet.
# TR : Projenin yazarı.
AUTHOR = "HARPUTOGLU David"

# EN : Mandatory mention from the specification, in French and English.
#      The other interface languages will be added in step 34.
# FR : Mention obligatoire du cahier des charges, en français et en anglais.
#      Les autres langues de l'interface seront ajoutées à l'étape 34.
# TR : Şartnamedeki zorunlu not, Fransızca ve İngilizce. Arayüzün diğer dilleri 34. adımda
#      eklenecek.
CREDIT_LINE_FR = "Créé par HARPUTOGLU David, aidé par l'IA"
CREDIT_LINE_EN = "Created by HARPUTOGLU David, assisted by AI"
CREDIT_LINE_TR = "HARPUTOGLU David tarafından yapay zekâ yardımıyla oluşturuldu"

# EN : Contact address displayed in the application.
# FR : Adresse de contact affichée dans l'application.
# TR : Uygulamada gösterilen iletişim adresi.
CONTACT_EMAIL = "kasparof57@gmail.com"

# EN : License, in its standard form (SPDX identifier) and spelled out.
# FR : Licence, sous sa forme normalisée (identifiant SPDX) et en toutes lettres.
# TR : Lisans, standart biçimiyle (SPDX kimliği) ve açık yazılışıyla.
LICENSE_SPDX = "GPL-3.0-or-later"
LICENSE_NAME = "GNU General Public License v3.0 or later"

# EN : Address of the source code on GitHub.
# FR : Adresse du code source sur GitHub.
# TR : GitHub'daki kaynak kodun adresi.
REPOSITORY_URL = "https://github.com/davidharputoglu/RuneCast"

# EN : GitHub page to report a problem.
# FR : Page GitHub pour signaler un problème.
# TR : Sorun bildirmek için GitHub sayfası.
ISSUES_URL = REPOSITORY_URL + "/issues"

# EN : Address of the official license text.
# FR : Adresse du texte officiel de la licence.
# TR : Resmî lisans metninin adresi.
LICENSE_URL = "https://www.gnu.org/licenses/gpl-3.0.html"

# EN : Unique application identifier for Linux (.desktop file name, used by the
#      GNOME/KDE dock under Wayland to display the icon).
# FR : Identifiant unique de l'application pour Linux (nom du fichier .desktop,
#      reconnu par le dock de GNOME/KDE sous Wayland pour afficher l'icône).
# TR : Linux için benzersiz uygulama kimliği (.desktop dosyasının adı; Wayland altında GNOME/KDE
#      dock'u simgeyi göstermek için kullanır).
APP_ID = "io.github.davidharputoglu.RuneCast"

# EN : Identifier for the Windows taskbar: without it, Windows would show the
#      Python icon instead of the RuneCast one.
# FR : Identifiant pour la barre des tâches de Windows : sans lui, Windows
#      afficherait l'icône de Python au lieu de celle de RuneCast.
# TR : Windows görev çubuğu kimliği: o olmadan Windows, RuneCast simgesi yerine Python simgesini
#      gösterirdi.
WINDOWS_APP_USER_MODEL_ID = "davidharputoglu.RuneCast"


def about_text() -> str:
    """Build the "About" text / Construit le texte « À propos » / "Hakkında" metnini oluştur.

    EN : Returns a multi-line text with the name, version, credit lines,
         contact, license and source code address.
    FR : Renvoie un texte de plusieurs lignes avec le nom, la version, les
         mentions de création, le contact, la licence et l'adresse du code.
    TR : Adı, sürümü, emeği geçenler satırlarını, iletişimi, lisansı ve kaynak kod adresini
         içeren çok satırlı bir metin döndürür.
    """
    lines = [
        f"{APP_NAME} {APP_VERSION_LABEL}",
        CREDIT_LINE_FR,
        CREDIT_LINE_EN,
        f"Contact : {CONTACT_EMAIL}",
        f"Licence / License : {LICENSE_NAME} ({LICENSE_SPDX})",
        f"Code source / Source code : {REPOSITORY_URL}",
    ]
    commit = build_info().get("commit")
    if commit:
        lines.append(f"Fabrication / Build : {commit}")
    # EN : Lines are joined with a line break between each one.
    # FR : On assemble les lignes avec un retour à la ligne entre chacune.
    # TR : Satırlar, aralarına bir satır sonu konarak birleştirilir.
    return "\n".join(lines)
