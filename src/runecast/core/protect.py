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

"""Protecting tags and variables / Protection des balises et des variables /
Etiketlerin ve değişkenlerin korunması.

EN : Before a line is sent to a translation engine, everything that must NOT
     be translated is replaced by a numbered marker, for example:

         {b}Bonjour{/b} [player] !   →   [0]Bonjour[1] [2] !

     The engine translates the text and keeps the markers; RuneCast then puts
     every original element back and CHECKS the result. If a marker is
     missing or duplicated, if the tags are out of order, or if the
     translation contains a Ren'Py special character that would crash the
     game ("[", "{"…), the line is marked "to check" instead of being written
     into the game.

     Protected:
       - Ren'Py text tags: {b}, {i}, {u}, {s}, {color=…}, {size=…}, {font=…},
         {a=…}, {w}, {p}, {nw}, {fast}, {cps=…}, {image=…}, {rb}/{rt}… and
         their closings {/b}…;
       - variables (interpolations): [player], [player!t], [obj.attr],
         [items[0]];
       - escapes: {{, [[, %%, \\n, \\" …;
       - Python formats: %s, %d, %(name)s, %.2f, {0}, {name};
       - line breaks and spaces at the start and the end.

FR : Avant d'envoyer une réplique à un moteur de traduction, tout ce qui ne
     doit PAS être traduit est remplacé par un repère numéroté (voir l'exemple
     ci-dessus). Le moteur traduit le texte en gardant les repères ; RuneCast
     remet ensuite chaque élément d'origine à sa place, puis CONTRÔLE le
     résultat. Si un repère a disparu, est en double, si les balises sont
     dans le désordre, ou si la traduction contient un caractère spécial de
     Ren'Py qui ferait planter le jeu (« [ », « { »…), la ligne est marquée
     « à vérifier » au lieu d'être écrite dans le jeu. Les éléments protégés
     sont listés ci-dessus.

TR : Bir replik bir çeviri motoruna gönderilmeden önce, çevrilmemesi gereken
     her şey numaralı bir işaretçiyle değiştirilir (yukarıdaki örneğe bakın).
     Motor metni çevirir ve işaretçileri korur; RuneCast ardından her özgün
     öğeyi yerine koyar ve sonucu DENETLER. Bir işaretçi kaybolmuşsa veya
     iki kez geçiyorsa, etiketlerin sırası bozulmuşsa ya da çeviri oyunu
     çökertecek bir Ren'Py özel karakteri ("[", "{"…) içeriyorsa, replik oyuna
     yazılmak yerine "kontrol edilecek" olarak işaretlenir. Korunan öğeler
     yukarıda listelenmiştir.

     This module does not depend on Qt. / Ce module ne dépend pas de Qt. /
     Bu modül Qt'ye bağlı değildir.
"""

import re
from dataclasses import dataclass, field

# EN : Two ways to write the markers: "brackets" [0], [1]… (kept well by most
#      engines); "xml" <x id="0"/>… (for engines that understand HTML).
# FR : Deux façons d'écrire les repères :
#        - « crochets » : [0], [1]… (bien gardés par la plupart des moteurs) ;
#        - « xml » : <x id="0"/>… (pour les moteurs qui comprennent le HTML).
# TR : İşaretçileri yazmanın iki yolu: "köşeli parantez" [0], [1]… (çoğu motor tarafından iyi
#      korunur); "xml" <x id="0"/>… (HTML'i anlayan motorlar için).
STYLE_BRACKETS = "brackets"
STYLE_XML = "xml"
STYLES = (STYLE_BRACKETS, STYLE_XML)

# EN : Problem codes found by the check.
# FR : Codes des problèmes détectés au contrôle.
# TR : Denetimin bulduğu sorun kodları.
PROBLEM_MISSING = "missing"  # EN : marker lost / FR : repère disparu / TR : işaretçi kayboldu
# EN : marker twice
# FR : repère en double
# TR : işaretçi iki kez
PROBLEM_DUPLICATED = "duplicated"
# EN : marker made up
# FR : repère inventé par le moteur
# TR : uydurulmuş işaretçi
PROBLEM_UNKNOWN = "unknown"
# EN : tags out of order
# FR : balises dans le désordre
# TR : etiketler sırasız
PROBLEM_TAG_ORDER = "tag_order"
# EN : stray "[", "{"…
# FR : « [ », « { »… isolé
# TR : başıboş "[", "{"…
PROBLEM_SPECIAL = "special"
PROBLEM_EMPTY = "empty"  # EN : empty translation / FR : traduction vide / TR : boş çeviri

# EN : The items to protect, longest first. Order matters: "{{" must be
#      recognised before a "{…}" tag.
# FR : Les éléments à protéger, du plus long au plus court. L'ordre compte :
#      « {{ » doit être reconnu avant une balise « {…} ».
# TR : Korunacak öğeler, en uzunu önce. Sıra önemlidir: "{{", bir "{…}" etiketinden önce
#      tanınmalıdır.
# EN : What the pattern recognises, line by line: 1. escapes; 2. \n, \t, \", \', \\
#      written as is; 3. a Ren'Py tag or {0}; 4. a variable [name], [a[0]];
#      5. a Python format %s, %(name)s; 6. a real newline.
# FR : Ce que le motif reconnaît, ligne par ligne : 1. échappements ; 2. \n,
#      \t, \", \', \\ écrits tels quels ; 3. balise Ren'Py ou {0} ;
#      4. variable [nom], [a[0]] ; 5. format Python %s, %(nom)s ; 6. vrai retour
#      à la ligne.
# TR : Desenin tanıdıkları, satır satır: 1. kaçışlar; 2. olduğu gibi yazılmış
#      \n, \t, \", \', \\; 3. Ren'Py etiketi veya {0}; 4. değişken [ad],
#      [a[0]]; 5. Python biçimi %s, %(ad)s; 6. gerçek satır sonu.
_PROTECTED = re.compile(
    r"""
      \{\{ | \}\} | \[\[ | \]\] | %%               # 1
    | \\[nt"'\\]                                  # 2
    | \{[^{}\n]*\}                                # 3
    | \[(?:[^\[\]\n]|\[[^\[\]\n]*\])*\]           # 4
    | %(?:\([^()\n]*\))?[-#0+]*(?:\d+|\*)?(?:\.\d+)?[sdifouxXeEgGcr]  # 5
    | \n                                          # 6
    """,
    re.VERBOSE,
)

# EN : Ren'Py text tag that opens or closes: {b}, {/b}, {color=#f00}…
# FR : Balise de texte Ren'Py qui s'ouvre ou se ferme : {b}, {/b}, {color=#f00}…
# TR : Açan veya kapatan Ren'Py metin etiketi: {b}, {/b}, {color=#f00}…
_TAG = re.compile(r"^\{(/?)([a-z#][a-z_]*)(?:=[^{}]*)?\}$")

# EN : Ren'Py tags that are not closed (they act at one precise point).
# FR : Balises Ren'Py qui ne se ferment pas (elles agissent à un endroit précis).
# TR : Kapatılmayan Ren'Py etiketleri (belirli bir noktada etki ederler).
SELF_CLOSING_TAGS = frozenset(
    {"w", "p", "nw", "fast", "image", "space", "vspace", "done", "clear", "#"}
)

# EN : Markers as engines may send them back: "[ 0 ]", "［0］" (CJK
#      brackets), "<x id='0'>"…
# FR : Repères tels que les moteurs peuvent les renvoyer : « [ 0 ] », « ［0］ »
#      (crochets chinois/japonais), « <x id='0'> »…
# TR : Motorların geri gönderebileceği biçimde işaretçiler: "[ 0 ]", "［0］" (CJK parantezleri),
#      "<x id='0'>"…
_MARKERS = {
    STYLE_BRACKETS: re.compile(r"[\[［]\s*(\d{1,4})\s*[\]］]"),
    STYLE_XML: re.compile(
        r"""<\s*x\s+id\s*=\s*["']?(\d{1,4})["']?\s*/?\s*>(?:\s*<\s*/\s*x\s*>)?"""
    ),
}

# EN : Ren'Py special characters that must never be left alone.
# FR : Caractères spéciaux de Ren'Py qui ne doivent jamais rester isolés.
# TR : Asla yalnız bırakılmaması gereken Ren'Py özel karakterleri.
_SPECIAL = re.compile(r"[\[\]{}]")


@dataclass(frozen=True)
class Protected:
    """A protected line / Une réplique protégée / Korunan bir replik.

    EN : "masked" is the text sent to the engine; "tokens" are the original
         items, in the order of markers 0, 1, 2…
    FR : « masked » est le texte envoyé au moteur ; « tokens » sont les
         éléments d'origine, dans l'ordre des repères 0, 1, 2…
    TR : "masked" motora gönderilen metindir; "tokens" ise 0, 1, 2… işaretçilerinin sırasıyla
         özgün öğelerdir.
    """

    source: str
    masked: str
    tokens: tuple[str, ...]
    leading: str = ""  # EN : leading spaces / FR : espaces du début / TR : baştaki boşluklar
    trailing: str = ""  # EN : trailing spaces / FR : espaces de la fin / TR : sondaki boşluklar
    style: str = STYLE_BRACKETS

    @property
    def translatable(self) -> bool:
        """EN : is there anything left to translate? ("{w}" alone: no).

        FR : reste-t-il des mots à traduire ? (« {w} » seul : non).

        TR : çevrilecek bir şey kaldı mı? (yalnız başına "{w}": hayır).
        """
        without_markers = _MARKERS[self.style].sub("", self.masked)
        return any(character.isalpha() for character in without_markers)


@dataclass
class Restored:
    """Result of the restoration / Résultat de la restauration / Geri yüklemenin sonucu."""

    text: str
    problems: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        """EN : True if the line can be written into the game.

        FR : True si la ligne peut être écrite dans le jeu.

        TR : Replik oyuna yazılabiliyorsa True.
        """
        return not self.problems


def marker(index: int, style: str = STYLE_BRACKETS) -> str:
    """EN : marker number "index". FR : repère numéro « index ». TR : "index" numaralı işaretçi."""
    if style == STYLE_XML:
        return f'<x id="{index}"/>'
    return f"[{index}]"


def protect(text: str, style: str = STYLE_BRACKETS) -> Protected:
    """Protect a line / Protège une réplique / Bir repliği koru.

    EN : Example: see above.
    FR : Exemple : protect("{i}Salut{/i} [mc] !").masked == "[0]Salut[1] [2] !"
    TR : Örnek: yukarıya bakın.
    """
    if style not in STYLES:
        raise ValueError(f"style inconnu / unknown style: {style}")
    core = text.strip()
    start = text.find(core) if core else len(text)
    leading, trailing = text[:start], text[start + len(core) :]
    tokens: list[str] = []

    def replace(match: re.Match[str]) -> str:
        tokens.append(match.group(0))
        return marker(len(tokens) - 1, style)

    masked = _PROTECTED.sub(replace, core)
    return Protected(text, masked, tuple(tokens), leading, trailing, style)


def _tag_order_ok(tokens: list[str]) -> bool:
    """EN : are opened tags closed in the right order?

    FR : les balises ouvertes sont-elles fermées dans le bon ordre ?

    TR : açılan etiketler doğru sırayla kapanıyor mu?
    """
    stack: list[str] = []
    for token in tokens:
        match = _TAG.match(token)
        if not match:
            continue
        closing, name = match.groups()
        if name in SELF_CLOSING_TAGS:
            continue
        if not closing:
            stack.append(name)
        elif not stack or stack.pop() != name:
            return False
    return True


def restore(translated: str, protected: Protected) -> Restored:
    """Put protected items back and check / Remet les éléments protégés et contrôle /
    Korunan öğeleri geri koy ve denetle.

    EN : Returns the final text and the list of problems found (empty if all
         is well). A line with a problem must not be written into the game:
         the user has to check it.
    FR : Renvoie le texte final et la liste des problèmes trouvés (vide si
         tout va bien). Une ligne avec un problème ne doit pas être écrite
         dans le jeu : elle est à vérifier par l'utilisateur.
    TR : Son metni ve bulunan sorunların listesini döndürür (her şey yolundaysa boş). Sorunlu
         bir replik oyuna yazılmamalıdır: kullanıcının onu kontrol etmesi gerekir.
    """
    problems: list[str] = []
    pattern = _MARKERS[protected.style]
    found = [int(index) for index in pattern.findall(translated)]
    expected = range(len(protected.tokens))

    if any(index not in expected for index in found):
        problems.append(PROBLEM_UNKNOWN)
    if any(found.count(index) > 1 for index in expected):
        problems.append(PROBLEM_DUPLICATED)
    if any(index not in found for index in expected):
        problems.append(PROBLEM_MISSING)

    # EN : a "[" or "{" ADDED by the engine would crash Ren'Py (those already
    #      in the original, like the "]" of "[[x]", are normal).
    # FR : un « [ » ou un « { » AJOUTÉ par le moteur ferait planter Ren'Py
    #      (ceux déjà présents dans l'original, comme le « ] » de « [[x] », sont normaux).
    # TR : motor tarafından EKLENEN bir "[" veya "{" Ren'Py'ı çökertir (özgün metinde zaten
    #      olanlar, "[[x]" içindeki "]" gibi, normaldir).
    before = _SPECIAL.findall(pattern.sub("", protected.masked))
    after = _SPECIAL.findall(pattern.sub("", translated))
    if any(after.count(character) > before.count(character) for character in set(after)):
        problems.append(PROBLEM_SPECIAL)

    def put_back(match: re.Match[str]) -> str:
        index = int(match.group(1))
        return protected.tokens[index] if index < len(protected.tokens) else match.group(0)

    core = pattern.sub(put_back, translated.strip())
    if protected.translatable and not core.strip():
        problems.append(PROBLEM_EMPTY)

    order = [protected.tokens[i] for i in found if i < len(protected.tokens)]
    if _tag_order_ok(list(protected.tokens)) and not _tag_order_ok(order):
        problems.append(PROBLEM_TAG_ORDER)

    return Restored(protected.leading + core + protected.trailing, problems)
