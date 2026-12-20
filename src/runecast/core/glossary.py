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

"""Per-game glossaries / Glossaires par jeu / Oyun başına sözlükler.

EN : A glossary imposes the translation of some terms (character names,
     places, items…) for ONE game and ONE language pair. Forced application:
     before a line is sent to the engine, each glossary term is replaced by a
     protected marker (like Ren'Py tags, step 11); the engine never sees it,
     and RuneCast puts the imposed translation back itself. Result: the term
     is identical everywhere. The "control report" checks every line. Terms
     match whole words ("Ann" does not touch "Anna"), ignoring case unless
     asked, longest first ("Old Tom" before "Tom"). Storage: one JSON file
     per glossary ("glossaires" folder of the settings), with a format
     number. CSV import and export (Excel and LibreOffice compatible).

FR : Un glossaire impose la traduction de certains termes (noms de
     personnages, lieux, objets…) pour UN jeu et UNE paire de langues.
     Application forcée : avant d'envoyer une ligne au moteur, chaque terme
     du glossaire est remplacé par un repère protégé (comme les balises
     Ren'Py, étape 11) ; le moteur ne le voit donc jamais, et RuneCast remet
     lui-même la traduction imposée. Résultat : le terme est identique
     partout. Le « rapport de contrôle » vérifie chaque ligne.
     Les termes sont reconnus en mots entiers (« Ann » ne touche pas
     « Anna »), sans tenir compte des majuscules sauf si demandé, les plus
     longs d'abord (« Old Tom » avant « Tom »).
     Rangement : un fichier JSON par glossaire (dossier « glossaires » des
     réglages), avec numéro de format. Import et export en CSV (compatible
     Excel et LibreOffice).

TR : Bir sözlük, bazı terimlerin (karakter adları, yerler, eşyalar…) çevirisini TEK bir oyun ve
     TEK bir dil çifti için dayatır. Zorunlu uygulama: bir replik motora gönderilmeden önce her
     sözlük terimi korunan bir işaretçiyle değiştirilir (Ren'Py etiketleri gibi, 11. adım);
     motor onu asla görmez ve RuneCast dayatılan çeviriyi kendisi geri koyar. Sonuç: terim her
     yerde aynıdır. "Denetim raporu" her repliği kontrol eder. Terimler tam kelime olarak
     eşleşir ("Ann", "Anna"ya dokunmaz), istenmedikçe büyük/küçük harf ayrımı yapılmaz, en uzunu
     önce ("Old Tom", "Tom"dan önce). Saklama: sözlük başına bir JSON dosyası (ayarlar içindeki
     "glossaires" klasörü), bir biçim numarasıyla. CSV içe ve dışa aktarma (Excel ve LibreOffice
     uyumlu).

     This module does not depend on Qt. / Ce module ne dépend pas de Qt. /
     Bu modül Qt'ye bağlı değildir.
"""

import csv
import io
import json
import os
import re
from dataclasses import dataclass, field, replace
from pathlib import Path

from runecast.core.protect import Protected, marker, protect
from runecast.core.themes import make_theme_id

# EN : Glossary file format.
# FR : Format des fichiers de glossaire.
# TR : Sözlük dosyasının biçimi.
GLOSSARY_FORMAT = 1
# EN : Glossaries folder.
# FR : Dossier des glossaires (dans le dossier des réglages).
# TR : Sözlükler klasörü.
GLOSSARY_FOLDER = "glossaires"
# EN : CSV file columns. FR : Colonnes du fichier CSV. TR : CSV dosyasının sütunları.
CSV_COLUMNS = ("source", "target", "note", "case_sensitive")
# EN : Markers already there (left alone).
# FR : Repères déjà présents (à ne pas toucher).
# TR : Zaten var olan işaretçiler (dokunulmaz).
_ANY_MARKER = re.compile(r'\[\d+\]|<x id="\d+"/>')


class GlossaryError(ValueError):
    """EN : wrong glossary or CSV file.
    FR : glossaire ou fichier CSV incorrect.
    TR : hatalı sözlük veya CSV dosyası.
    """


@dataclass
class GlossaryEntry:
    """An imposed term / Un terme imposé / Dayatılan bir terim."""

    source: str
    target: str
    note: str = ""
    case_sensitive: bool = False

    def pattern(self) -> re.Pattern[str]:
        """EN : whole-word search of the term.
        FR : recherche du terme en mot entier.
        TR : terimin tam kelime olarak aranması.
        """
        flags = 0 if self.case_sensitive else re.IGNORECASE
        return re.compile(rf"(?<!\w){re.escape(self.source)}(?!\w)", flags)


@dataclass
class Glossary:
    """A glossary / Un glossaire / Bir sözlük."""

    glossary_id: str
    name: str
    source_lang: str = "en"
    target_lang: str = "fr"
    entries: list[GlossaryEntry] = field(default_factory=list)

    def usable_entries(self) -> list[GlossaryEntry]:
        """EN : complete terms, longest first.
        FR : termes complets, les plus longs d'abord.
        TR : eksiksiz terimler, en uzunu önce.
        """
        entries = [e for e in self.entries if e.source.strip() and e.target.strip()]
        return sorted(entries, key=lambda e: len(e.source), reverse=True)

    def applies_to(self, source_lang: str, target_lang: str) -> bool:
        """EN : glossary made for these languages?
        FR : glossaire fait pour ces langues ?
        TR : bu diller için yapılmış bir sözlük mü?
        """
        return (self.source_lang, self.target_lang) == (source_lang, target_lang)

    def matches(self, text: str) -> bool:
        """EN : does the line hold a term?
        FR : la ligne contient-elle un terme du glossaire ?
        TR : replik bir terim içeriyor mu?
        """
        return any(entry.pattern().search(text) for entry in self.usable_entries())

    def apply(self, protected: Protected) -> Protected:
        """Replace terms by markers / Remplace les termes par des repères /
        Terimleri işaretçilerle değiştir.

        EN : Terms are searched outside markers already set (tags, variables);
             each found term becomes a new marker whose restored value is the
             imposed translation.
        FR : Les termes sont cherchés hors des repères déjà posés (balises,
             variables) ; chaque terme trouvé devient un nouveau repère dont la
             valeur restaurée est la traduction imposée.
        TR : Terimler, önceden konmuş işaretçilerin (etiketler, değişkenler) dışında aranır;
             bulunan her terim, geri konan değeri dayatılan çeviri olan yeni bir işaretçiye
             dönüşür.
        """
        tokens = list(protected.tokens)
        masked = protected.masked
        for entry in self.usable_entries():
            pieces = _ANY_MARKER.split(masked)
            markers = _ANY_MARKER.findall(masked)

            def put_marker(_match: re.Match[str], entry: GlossaryEntry = entry) -> str:
                tokens.append(entry.target)
                return marker(len(tokens) - 1, protected.style)

            pieces = [entry.pattern().sub(put_marker, piece) for piece in pieces]
            masked = "".join(p for pair in zip(pieces, [*markers, ""], strict=True) for p in pair)
        return replace(protected, masked=masked, tokens=tuple(tokens))

    def check(self, source: str, translation: str) -> list[GlossaryEntry]:
        """Control report of one line / Rapport de contrôle d'une ligne /
        Bir repliğin denetim raporu.

        EN : Imposed terms of the original (counted as when applying: outside
             tags and variables, longest first) whose imposed translation is
             missing from the translation.
        FR : Termes imposés dans l'original (comptés comme lors de
             l'application : hors balises et variables, plus longs d'abord)
             dont la traduction imposée manque dans la traduction.
        TR : Özgün metnin dayatılan terimleri (uygulamadaki gibi sayılır: etiketlerin ve
             değişkenlerin dışında, en uzunu önce) ve dayatılan çevirisi çeviride eksik olanlar.
        """
        before = protect(source)
        added = self.apply(before).tokens[len(before.tokens) :]
        missing = []
        for entry in self.usable_entries():
            expected = added.count(entry.target)
            if expected and translation.count(entry.target) < expected and entry not in missing:
                missing.append(entry)
        return missing

    # ------------------------------------------------------------------
    # EN : Files / FR : Fichiers / TR : Dosyalar
    # ------------------------------------------------------------------
    def to_dict(self) -> dict:
        return {
            "format": GLOSSARY_FORMAT,
            "id": self.glossary_id,
            "name": self.name,
            "source_lang": self.source_lang,
            "target_lang": self.target_lang,
            "entries": [entry.__dict__ for entry in self.entries],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Glossary":
        if not isinstance(data, dict) or data.get("format") != GLOSSARY_FORMAT:
            raise GlossaryError("format de glossaire inconnu / unknown glossary format")
        try:
            return cls(
                glossary_id=str(data["id"]),
                name=str(data["name"]),
                source_lang=str(data.get("source_lang", "en")),
                target_lang=str(data.get("target_lang", "fr")),
                entries=[
                    GlossaryEntry(
                        str(item["source"]),
                        str(item["target"]),
                        str(item.get("note", "")),
                        bool(item.get("case_sensitive", False)),
                    )
                    for item in data.get("entries", [])
                ],
            )
        except (KeyError, TypeError) as error:
            raise GlossaryError(f"glossaire incomplet / incomplete glossary: {error}") from error

    def to_csv(self) -> str:
        """EN : CSV content. FR : contenu CSV (en-tête + une ligne par terme). TR : CSV içeriği."""
        buffer = io.StringIO()
        writer = csv.writer(buffer)
        writer.writerow(CSV_COLUMNS)
        for entry in self.entries:
            writer.writerow(
                [entry.source, entry.target, entry.note, "1" if entry.case_sensitive else ""]
            )
        return buffer.getvalue()


def read_csv(text: str) -> list[GlossaryEntry]:
    """Read terms in CSV format / Lit des termes au format CSV / CSV biçimindeki terimleri oku.

    EN : Accepts comma or semicolon (French Excel), with or without a header
         row. Columns: term, translation, note, case.
    FR : Accepte la virgule ou le point-virgule (Excel en français), avec ou
         sans ligne d'en-tête. Colonnes : terme, traduction, note, casse.
    TR : Virgül veya noktalı virgül (Fransızca Excel) kabul eder, başlık satırıyla veya onsuz.
         Sütunlar: terim, çeviri, not, büyük/küçük harf.
    """
    text = text.lstrip("﻿")
    if not text.strip():
        return []
    first_line = text.splitlines()[0]
    delimiter = ";" if first_line.count(";") > first_line.count(",") else ","
    rows = list(csv.reader(io.StringIO(text), delimiter=delimiter))
    if rows and [cell.strip().lower() for cell in rows[0][:2]] == ["source", "target"]:
        rows = rows[1:]
    entries = []
    for number, row in enumerate(rows, start=1):
        if not any(cell.strip() for cell in row):
            continue
        if len(row) < 2 or not row[0].strip() or not row[1].strip():
            raise GlossaryError(f"ligne {number} incomplète / line {number} incomplete: {row}")
        entries.append(
            GlossaryEntry(
                row[0].strip(),
                row[1].strip(),
                row[2].strip() if len(row) > 2 else "",
                len(row) > 3 and row[3].strip().lower() in ("1", "oui", "yes", "true", "x"),
            )
        )
    return entries


def glossary_folder(config_dir: Path) -> Path:
    """EN : glossaries folder. FR : dossier des glossaires. TR : sözlükler klasörü."""
    return config_dir / GLOSSARY_FOLDER


def load_glossaries(folder: Path) -> dict[str, Glossary]:
    """EN : all glossaries (a damaged file is skipped, never deleted).

    FR : tous les glossaires (un fichier abîmé est ignoré, jamais effacé).

    TR : tüm sözlükler (bozuk bir dosya atlanır, asla silinmez).
    """
    glossaries: dict[str, Glossary] = {}
    if folder.is_dir():
        for path in sorted(folder.glob("*.json")):
            try:
                glossary = Glossary.from_dict(json.loads(path.read_text(encoding="utf-8")))
            except (OSError, ValueError):
                continue
            glossaries[glossary.glossary_id] = glossary
    return glossaries


def save_glossary(glossary: Glossary, folder: Path) -> Path:
    """EN : save a glossary (atomic write).
    FR : enregistre un glossaire (écriture atomique).
    TR : bir sözlüğü kaydet (bölünmez yazma).
    """
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{glossary.glossary_id}.json"
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(
        json.dumps(glossary.to_dict(), indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    os.replace(temporary, path)
    return path


def delete_glossary(glossary_id: str, folder: Path) -> None:
    """EN : delete a glossary. FR : supprime un glossaire. TR : bir sözlüğü sil."""
    (folder / f"{glossary_id}.json").unlink(missing_ok=True)


def new_glossary(name: str, taken: set[str], source_lang: str, target_lang: str) -> Glossary:
    """EN : new empty glossary.
    FR : nouveau glossaire vide, avec un identifiant libre.
    TR : yeni boş sözlük.
    """
    return Glossary(make_theme_id(name, taken), name.strip(), source_lang, target_lang)
