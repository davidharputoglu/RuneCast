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

"""Real test of the free online engines / Essai réel des moteurs en ligne gratuits /
Ücretsiz çevrim içi motorların gerçek denemesi.

EN : Run by GitHub when the online engine code changes: Yandex free and
     Google free translate a few sentences (with protection markers [0],
     [1]…) into French, Turkish, Kazakh and Arabic. The result is published
     as a GitHub "notice". Key engines are not tried here (keys would be
     needed): they are, with the "Test" button of the Settings.
FR : Lancé par GitHub (fichier .github/workflows/online.yml) quand le code des
     moteurs en ligne change : Yandex gratuit et Google gratuit traduisent
     quelques phrases (avec des repères de protection [0], [1]…) vers le
     français, le turc, le kazakh et l'arabe. Le résultat est publié en
     « notice » GitHub. Les moteurs à clé ne sont pas essayés ici (il faudrait
     des clés) : ils le sont avec le bouton « Tester » des Paramètres.
       uv run python tools/engines_check.py
TR : Çevrim içi motor kodu değiştiğinde GitHub tarafından çalıştırılır: ücretsiz Yandex ve
     ücretsiz Google birkaç cümleyi (koruma işaretçileri [0], [1]… ile) Fransızca, Türkçe,
     Kazakça ve Arapçaya çevirir. Sonuç bir GitHub "notice" olarak yayımlanır. Anahtarlı
     motorlar burada denenmez (anahtar gerekirdi): onlar Ayarlar'daki "Dene" düğmesiyle denenir.
"""

import json
import sys

from runecast.core.protect import protect, restore
from runecast.engines.online import OnlineError, create_engine

SENTENCES = ["Hello, how are you today?", "{b}Welcome{/b}, [player]! You have %d coins."]
TARGETS = ("fr", "tr", "kk", "ar", "ru")


def main() -> int:
    report: dict = {}
    for engine_id in ("yandex_free", "google_free"):
        engine = create_engine(engine_id)
        results: dict = {}
        for target in TARGETS:
            protected = [protect(text, engine.marker_style) for text in SENTENCES]
            try:
                translated = engine.translate([p.masked for p in protected], "en", target)
                restored = [restore(t, p) for t, p in zip(translated, protected, strict=True)]
                results[target] = [
                    {"text": r.text, "ok": r.ok, "problems": r.problems} for r in restored
                ]
            except OnlineError as error:
                results[target] = {"error": f"{error.reason}: {error}"}
            except Exception as error:  # noqa: BLE001 (record any error / on note toute erreur / her hata kaydedilir)
                results[target] = {"error": f"{type(error).__name__}: {error}"[:200]}
        results["method"] = getattr(engine, "method", "")
        try:
            results["languages"] = len(engine.fetch_languages())
        except Exception as error:  # noqa: BLE001
            results["languages"] = f"{type(error).__name__}: {error}"[:120]
        report[engine_id] = results
        engine.close()
    print(f"::notice title=online::{json.dumps(report, ensure_ascii=True)}")
    print(json.dumps(report, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
