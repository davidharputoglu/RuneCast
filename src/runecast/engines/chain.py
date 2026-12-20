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

"""Translation chain with automatic fallback / Chaîne de traduction avec repli automatique /
Otomatik yedeğe geçişli çeviri zinciri.

EN : This is where everything meets: tag protection (step 11), cache (step
     12), local engines (steps 13 and 15) and online engines (16). ONLINE
     MODE: RuneCast tries the checked engines in the chosen order. If one
     does not answer (internet cut, limit reached, key refused, service
     down), it is set aside for the rest of the job and the next one takes
     over; as a last resort, local translation. Work goes in small chunks:
     if Wi-Fi is cut mid-translation, only the current chunk is redone,
     locally. LOCAL MODE: only local engines are used, and a lock prevents
     any connection to a translation service (internet stays usable for
     updates and models). Each line says which engine translated it, or
     "cache". A line whose tags did not survive is marked "to check".

FR : C'est ici que tout se rejoint : protection des balises (étape 11),
     cache (étape 12), moteurs locaux (étapes 13 et 15) et en ligne (16).
       - MODE EN LIGNE : RuneCast essaie les moteurs cochés, dans l'ordre
         choisi. Si l'un ne répond pas (internet coupé, limite atteinte, clé
         refusée, service en panne), il est mis de côté pour la suite du
         travail et le suivant prend le relais ; en dernier recours, la
         traduction locale. Le travail avance par petits paquets : si le
         Wi-Fi est coupé en pleine traduction, seul le paquet en cours est
         repris, en local.
       - MODE LOCAL : seuls les moteurs locaux sont utilisés, et un verrou
         empêche toute connexion vers un service de traduction. (Internet
         reste utilisable pour les mises à jour et les modèles.)
     Chaque ligne indique quel moteur l'a traduite, ou « cache ». Une ligne
     dont les balises n'ont pas survécu est marquée « à vérifier ».

TR : Her şey burada buluşur: etiket koruması (11. adım), önbellek (12. adım), yerel motorlar
     (13. ve 15. adımlar) ve çevrim içi motorlar (16). ÇEVRİM İÇİ MOD: RuneCast işaretli
     motorları seçilen sırayla dener. Biri yanıt vermezse (internet kesildi, sınıra ulaşıldı,
     anahtar reddedildi, hizmet çöktü) işin geri kalanı için kenara alınır ve bir sonraki
     devralır; son çare olarak yerel çeviri. Çalışma küçük parçalar halinde ilerler: çeviri
     ortasında Wi-Fi kesilirse yalnızca o anki parça yerel olarak yeniden yapılır. YEREL MOD:
     yalnızca yerel motorlar kullanılır ve bir kilit, bir çeviri hizmetine her türlü bağlantıyı
     engeller (internet güncellemeler ve modeller için kullanılabilir kalır). Her replik onu
     hangi motorun çevirdiğini veya "cache" olduğunu söyler. Etiketleri sağlam kalmayan bir
     replik "kontrol edilecek" olarak işaretlenir.

     This module does not depend on Qt. / Ce module ne dépend pas de Qt. /
     Bu modül Qt'ye bağlı değildir.
"""

import logging
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field

from runecast.core.cache import ORIGIN_CACHE, ORIGIN_ENGINE, TranslationCache
from runecast.core.glossary import Glossary
from runecast.core.paths import AppPaths
from runecast.core.protect import protect, restore
from runecast.core.secrets import KeyStore
from runecast.core.settings import Settings
from runecast.engines.argos import LocalEngine
from runecast.engines.base import Engine, EngineUnavailable, TranslationError
from runecast.engines.models import ModelStore, models_folder
from runecast.engines.nllb import NllbEngine, NllbStore, nllb_folder
from runecast.engines.online import (
    ENGINE_CLASSES,
    allow_online_translation,
    create_engine,
)

logger = logging.getLogger(__name__)

# EN : Translation modes. FR : Modes de traduction. TR : Çeviri modları.
MODE_ONLINE = "online"
MODE_LOCAL = "local"
# EN : Size of line chunks. FR : Taille des paquets de lignes. TR : Replik parçalarının boyutu.
CHUNK_SIZE = 20
# EN : Name for cached translations.
# FR : Nom donné aux traductions reprises du cache.
# TR : Önbellekteki çeviriler için ad.
FROM_CACHE = "cache"
# EN : Problem: an imposed term is missing.
# FR : Problème : un terme imposé du glossaire manque.
# TR : Sorun: dayatılan bir terim eksik.
PROBLEM_GLOSSARY = "glossary"


@dataclass
class LineResult:
    """Result of one line / Résultat d'une ligne / Bir repliğin sonucu."""

    source: str
    text: str
    ok: bool
    # EN : engine used, or "cache"
    # FR : moteur utilisé, ou « cache »
    # TR : kullanılan motor veya "cache"
    engine: str
    problems: list[str] = field(default_factory=list)


@dataclass
class ChainEvent:
    """An engine set aside during the job / Un moteur mis de côté pendant le travail /
    İş sırasında kenara alınan bir motor.
    """

    engine: str
    reason: str


class EngineChain:
    """Engines to try in order / Moteurs à essayer dans l'ordre / Sırayla denenecek motorlar."""

    def __init__(
        self,
        online_engines: Sequence[Engine],
        local_engines: Sequence[Engine],
        mode: str = MODE_ONLINE,
    ) -> None:
        self.mode = mode
        # EN : in local mode, online engines are not even kept.
        # FR : en mode local, les moteurs en ligne ne sont même pas gardés.
        # TR : yerel modda çevrim içi motorlar tutulmaz bile.
        online = [] if mode == MODE_LOCAL else [e for e in online_engines if e.online]
        self.engines: list[Engine] = [*online, *[e for e in local_engines if not e.online]]
        self.events: list[ChainEvent] = []
        self._down: set[str] = set()

    def candidates(self, source_lang: str, target_lang: str) -> list[Engine]:
        """EN : engines still available.
        FR : moteurs encore disponibles pour ces langues.
        TR : hâlâ kullanılabilen motorlar.
        """
        return [
            engine
            for engine in self.engines
            if engine.engine_id not in self._down and engine.supports(source_lang, target_lang)
        ]

    def set_aside(self, engine: Engine, reason: str) -> None:
        """EN : set an engine aside.
        FR : met un moteur de côté pour la suite du travail.
        TR : bir motoru kenara al.
        """
        self._down.add(engine.engine_id)
        self.events.append(ChainEvent(engine.engine_id, reason))
        logger.warning(
            "Moteur %s indisponible (%s) : passage au suivant / unavailable, moving on",
            engine.engine_id,
            reason,
        )

    def translate_lines(
        self,
        lines: Sequence[str],
        source_lang: str,
        target_lang: str,
        glossary: Glossary | None = None,
    ) -> list[LineResult]:
        """Translate a chunk of lines / Traduit un paquet de lignes / Bir replik parçasını çevir.

        EN : Tries each available engine until one succeeds. Glossary terms
             are protected like tags, then replaced by their imposed
             translation.
        FR : Essaie chaque moteur disponible jusqu'à ce que l'un réussisse.
             Les termes du glossaire sont protégés comme les balises, puis
             remplacés par leur traduction imposée.
        TR : Biri başarılı olana kadar kullanılabilen her motoru dener. Sözlük terimleri
             etiketler gibi korunur, sonra dayatılan çevirileriyle değiştirilir.
        """
        use_glossary = glossary is not None and glossary.applies_to(source_lang, target_lang)
        for engine in self.candidates(source_lang, target_lang):
            protected = [protect(line, engine.marker_style) for line in lines]
            if use_glossary:
                protected = [glossary.apply(item) for item in protected]
            to_send = [p.masked for p in protected if p.translatable]
            try:
                answer = engine.translate(to_send, source_lang, target_lang)
                if len(answer) != len(to_send):
                    raise TranslationError("réponse incomplète / incomplete answer")
            except (EngineUnavailable, TranslationError) as error:
                self.set_aside(engine, getattr(error, "reason", "") or str(error))
                continue
            translated = iter(answer)
            results = []
            for line, item in zip(lines, protected, strict=True):
                if not item.translatable:
                    # EN : nothing to translate (tags, imposed terms only…).
                    # FR : rien à traduire (balises, termes imposés seuls…).
                    # TR : çevrilecek bir şey yok (yalnızca etiketler, dayatılan terimler…).
                    restored = restore(item.masked, item)
                    results.append(LineResult(line, restored.text, True, engine.engine_id))
                    continue
                restored = restore(next(translated), item)
                problems = list(restored.problems)
                if use_glossary and restored.ok and glossary.check(line, restored.text):
                    problems.append(PROBLEM_GLOSSARY)
                results.append(
                    LineResult(line, restored.text, not problems, engine.engine_id, problems)
                )
            return results
        raise EngineUnavailable(
            f"aucun moteur disponible pour / no engine available for {source_lang} → {target_lang}"
        )


def translate_texts(
    texts: Sequence[str],
    source_lang: str,
    target_lang: str,
    chain: EngineChain,
    cache: TranslationCache | None = None,
    game: str = "",
    progress: Callable[[int, int], None] | None = None,
    should_cancel: Callable[[], bool] | None = None,
    chunk_size: int = CHUNK_SIZE,
    glossary: Glossary | None = None,
) -> list[LineResult | None]:
    """Translate lines, with cache and fallback / Traduit des lignes, avec cache et repli /
    Replikleri önbellek ve yedeğe geçişle çevir.

    EN : Identical lines are translated once; those already in the cache are
         taken from it. If cancelled, untranslated lines are None. Only
         problem-free translations enter the cache. Lines holding a glossary
         term skip the cache (their translation depends on the glossary).
    FR : Les lignes identiques ne sont traduites qu'une fois ; celles déjà
         dans le cache n'en sortent pas. En cas d'annulation, les lignes non
         traduites valent None. Seules les traductions sans problème entrent
         dans le cache. Les lignes qui contiennent un terme du glossaire ne
         passent pas par le cache (leur traduction dépend du glossaire).
    TR : Aynı replikler bir kez çevrilir; önbellekte olanlar oradan alınır. İptal edilirse
         çevrilmemiş replikler None olur. Önbelleğe yalnızca sorunsuz çeviriler girer. Bir
         sözlük terimi içeren replikler önbelleği atlar (çevirileri sözlüğe bağlıdır).
    """
    unique = list(dict.fromkeys(texts))
    results: dict[str, LineResult] = {}
    active = (
        glossary if glossary is not None and glossary.applies_to(source_lang, target_lang) else None
    )
    glossary_lines = {text for text in unique if active is not None and active.matches(text)}
    if cache is not None:
        cacheable = [text for text in unique if text not in glossary_lines]
        for source, text in cache.get_many(cacheable, source_lang, target_lang).items():
            results[source] = LineResult(source, text, True, FROM_CACHE)
        if results:
            cache.record_many(
                [(r.source, r.text) for r in results.values()],
                source_lang,
                target_lang,
                FROM_CACHE,
                ORIGIN_CACHE,
                game,
            )
    pending = [source for source in unique if source not in results]
    done = len(results)
    if progress is not None:
        progress(done, len(unique))
    for start in range(0, len(pending), chunk_size):
        if should_cancel is not None and should_cancel():
            break
        chunk = pending[start : start + chunk_size]
        for result in chain.translate_lines(chunk, source_lang, target_lang, active):
            results[result.source] = result
            if cache is not None and result.ok and result.source not in glossary_lines:
                cache.put(result.source, result.text, source_lang, target_lang, result.engine)
                cache.record(
                    result.source,
                    result.text,
                    source_lang,
                    target_lang,
                    result.engine,
                    ORIGIN_ENGINE,
                    game,
                )
        done += len(chunk)
        if progress is not None:
            progress(done, len(unique))
    engines = {r.engine for r in results.values()}
    logger.info(
        "%s ligne(s) traduite(s) / line(s) translated (%s), %s à vérifier / to check",
        len(results),
        ", ".join(sorted(engines)) or "-",
        sum(not r.ok for r in results.values()),
    )
    return [results.get(text) for text in texts]


def build_chain(settings: Settings, paths: AppPaths) -> EngineChain:
    """Build the chain from the settings / Prépare la chaîne selon les réglages /
    Zinciri ayarlardan oluştur.

    EN : Checked online engines (in order), then Argos models, then NLLB-200.
         In local mode, the network lock is closed.
    FR : Moteurs en ligne cochés (dans l'ordre), puis modèles Argos, puis
         NLLB-200. En mode local, le verrou réseau est fermé.
    TR : İşaretli çevrim içi motorlar (sırayla), sonra Argos modelleri, sonra NLLB-200. Yerel
         modda ağ kilidi kapalıdır.
    """
    local_only = settings.translation_mode == MODE_LOCAL
    allow_online_translation(not local_only)
    threads, beam = settings.local_threads or None, settings.local_beam_size
    models = ModelStore(models_folder(paths.data_dir), paths.cache_dir / "downloads")
    nllb = NllbStore(nllb_folder(paths.data_dir), paths.cache_dir / "downloads")
    local = [
        LocalEngine(models.packages, threads=threads, beam_size=beam),
        NllbEngine(nllb, threads=threads, beam_size=beam),
    ]
    online: list[Engine] = []
    if not local_only:
        keys = KeyStore(paths.config_dir, portable=paths.portable)
        for engine_id in settings.engine_order:
            if engine_id not in settings.engines_enabled or engine_id not in ENGINE_CLASSES:
                continue
            key = keys.get(engine_id) if "key" in ENGINE_CLASSES[engine_id].info.fields else ""
            online.append(create_engine(engine_id, key, settings.engine_options.get(engine_id)))
    return EngineChain(online, local, settings.translation_mode)
