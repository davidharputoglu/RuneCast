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

"""Translation cache and history / Cache et historique des traductions /
Çeviri önbelleği ve geçmişi.

EN : A SQLite database (translations.sqlite3 file in the data folder) keeps:
       - the CACHE: every sentence already translated, per engine and per
         language pair. An identical sentence is never translated again: the
         translation comes from the cache (faster, and free with paid
         engines). The log says how many sentences came from the cache;
       - the HISTORY: what was translated, when, by which engine, for which
         game, and where the translation comes from (engine, cache, manual
         fix…).
     Safety: the file carries a version number (lossless migrations); a
     damaged file is set aside (never deleted) and a new one is created.
     Several translations may use it at the same time.

FR : Une base de données SQLite (fichier translations.sqlite3 du dossier des
     données) garde :
       - le CACHE : chaque phrase déjà traduite, par moteur et par paire de
         langues. Une phrase identique n'est jamais retraduite : la
         traduction est reprise du cache (plus rapide, et gratuit avec les
         moteurs payants). Le journal indique combien de phrases viennent du
         cache ;
       - l'HISTORIQUE : ce qui a été traduit, quand, par quel moteur, pour
         quel jeu, et d'où vient la traduction (moteur, cache, correction à
         la main…).
     Sécurité : le fichier porte un numéro de version (migrations sans
     perte) ; un fichier abîmé est mis de côté (jamais effacé) et un nouveau
     est créé. Plusieurs traductions peuvent l'utiliser en même temps.

TR : Bir SQLite veritabanı (veri klasöründeki translations.sqlite3 dosyası) şunları saklar:
     - ÖNBELLEK: daha önce çevrilmiş her cümle, motor ve dil çifti başına. Aynı cümle asla
       yeniden çevrilmez: çeviri önbellekten gelir (daha hızlı ve ücretli motorlarda bedava).
       Günlük, kaç cümlenin önbellekten geldiğini söyler;
     - GEÇMİŞ: neyin, ne zaman, hangi motorla, hangi oyun için çevrildiği ve çevirinin nereden
       geldiği (motor, önbellek, elle düzeltme…). Güvenlik: dosya bir sürüm numarası taşır
       (kayıpsız geçişler); bozuk bir dosya kenara alınır (asla silinmez) ve yenisi oluşturulur.
       Birden fazla çeviri onu aynı anda kullanabilir.

     This module does not depend on Qt. / Ce module ne dépend pas de Qt. /
     Bu modül Qt'ye bağlı değildir.
"""

import logging
import sqlite3
import threading
from collections.abc import Callable, Iterator, Sequence
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

logger = logging.getLogger(__name__)

# EN : Database file name. FR : Nom du fichier de la base. TR : Veritabanı dosyasının adı.
CACHE_FILE_NAME = "translations.sqlite3"

# EN : Database format version.
# FR : Version du format de la base.
# TR : Veritabanı biçiminin sürümü.
SCHEMA_VERSION = 1

# EN : Where a translation comes from ("origin" column of the history).
# FR : D'où vient une traduction (colonne « origin » de l'historique).
# TR : Bir çevirinin nereden geldiği (geçmişin "origin" sütunu).
# EN : translated by an engine
# FR : traduite par un moteur
# TR : bir motor tarafından çevrildi
ORIGIN_ENGINE = "engine"
# EN : taken from the cache
# FR : reprise du cache
# TR : önbellekten alındı
ORIGIN_CACHE = "cache"
# EN : written or fixed by hand
# FR : écrite ou corrigée à la main
# TR : elle yazıldı veya düzeltildi
ORIGIN_MANUAL = "manual"

_SCHEMA = """
CREATE TABLE IF NOT EXISTS translations (
    engine TEXT NOT NULL,
    source_lang TEXT NOT NULL,
    target_lang TEXT NOT NULL,
    source TEXT NOT NULL,
    translation TEXT NOT NULL,
    created_at TEXT NOT NULL,
    used_at TEXT NOT NULL,
    use_count INTEGER NOT NULL DEFAULT 1,
    PRIMARY KEY (engine, source_lang, target_lang, source)
);
CREATE INDEX IF NOT EXISTS translations_by_text
    ON translations (source_lang, target_lang, source);
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at TEXT NOT NULL,
    game TEXT NOT NULL DEFAULT '',
    engine TEXT NOT NULL,
    source_lang TEXT NOT NULL,
    target_lang TEXT NOT NULL,
    source TEXT NOT NULL,
    translation TEXT NOT NULL,
    origin TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS history_by_game ON history (game, created_at);
"""

# EN : Conversions from an old format to the next one (empty for now).
# FR : Conversions d'un ancien format vers le suivant (vide pour l'instant).
# TR : Eski bir biçimden bir sonrakine dönüştürmeler (şimdilik boş).
MIGRATIONS: dict[int, str] = {}


def cache_file(data_dir: Path) -> Path:
    """EN : location of the database. FR : emplacement de la base. TR : veritabanının konumu."""
    return data_dir / CACHE_FILE_NAME


def _now() -> str:
    """EN : date and time (UTC, ISO format).
    FR : date et heure (UTC, format ISO).
    TR : tarih ve saat (UTC, ISO biçimi).
    """
    return datetime.now(UTC).isoformat(timespec="seconds")


@dataclass(frozen=True)
class HistoryEntry:
    """One history line / Une ligne de l'historique / Bir geçmiş satırı."""

    created_at: str
    game: str
    engine: str
    source_lang: str
    target_lang: str
    source: str
    translation: str
    origin: str


@dataclass(frozen=True)
class CacheStats:
    """Cache figures / Chiffres du cache / Önbellek rakamları."""

    # EN : sentences in the cache
    # FR : phrases en cache
    # TR : önbellekteki cümleler
    translations: int
    history: int  # EN : history lines / FR : lignes d'historique / TR : geçmiş satırları
    size_bytes: int  # EN : file size / FR : taille du fichier / TR : dosya boyutu


class TranslationCache:
    """Cache and history / Cache et historique / Önbellek ve geçmiş.

    EN : Use it with "with" to be sure the file is closed (see above).
    FR : S'utilise avec « with » pour être sûr de fermer le fichier :
             with TranslationCache(chemin) as cache: ...
    TR : Dosyanın kapandığından emin olmak için "with" ile kullan (yukarıya bakın).
    """

    def __init__(self, path: Path) -> None:
        self.path = path
        self._lock = threading.Lock()
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            self._connection = self._open()
        except sqlite3.DatabaseError as error:
            # EN : damaged file: set aside, never deleted, then start afresh.
            # FR : fichier abîmé : mis de côté, jamais effacé, puis on repart à neuf.
            # TR : bozuk dosya: kenara alınır, asla silinmez, sonra sıfırdan başlanır.
            damaged = path.with_name(f"{path.name}.abime-{datetime.now():%Y%m%d-%H%M%S}")
            path.replace(damaged)
            logger.error(
                "Cache illisible, mis de côté / Unreadable cache, set aside: %s (%s)",
                damaged,
                error,
            )
            self._connection = self._open()

    def _open(self) -> sqlite3.Connection:
        """EN : open the base and update its format.
        FR : ouvre la base et la met au bon format.
        TR : veritabanını aç ve biçimini güncelle.
        """
        connection = sqlite3.connect(self.path, check_same_thread=False, timeout=30)
        try:
            version = connection.execute("PRAGMA user_version").fetchone()[0]
            if version > SCHEMA_VERSION:
                # EN : written by a newer version: read it without converting anything.
                # FR : écrit par une version plus récente : on lit sans rien convertir.
                # TR : daha yeni bir sürüm tarafından yazılmış: hiçbir şeyi dönüştürmeden oku.
                logger.warning(
                    "Cache écrit par une version plus récente / Cache written by a newer "
                    "version (format %s)",
                    version,
                )
            else:
                # EN : tables created if needed, then conversions from an old format.
                # FR : tables créées si besoin, puis conversions d'un ancien format.
                # TR : gerekirse tablolar oluşturulur, ardından eski bir biçimden dönüştürmeler
                #      yapılır.
                connection.executescript(_SCHEMA)
                while 1 <= version < SCHEMA_VERSION:
                    connection.executescript(MIGRATIONS[version])
                    version += 1
                connection.execute(f"PRAGMA user_version = {SCHEMA_VERSION}")
                connection.commit()
            connection.execute("SELECT count(*) FROM translations").fetchone()
        except sqlite3.DatabaseError:
            connection.close()
            raise
        return connection

    # ------------------------------------------------------------------
    # EN : Opening and closing / FR : Ouverture et fermeture / TR : Açma ve kapama
    # ------------------------------------------------------------------
    def close(self) -> None:
        """EN : close the file. FR : ferme le fichier. TR : dosyayı kapat."""
        with self._lock:
            self._connection.close()

    def __enter__(self) -> "TranslationCache":
        return self

    def __exit__(self, *_exc) -> None:
        self.close()

    @contextmanager
    def _transaction(self) -> Iterator[sqlite3.Connection]:
        """EN : one write at a time, all or nothing.
        FR : une écriture à la fois, tout ou rien.
        TR : her seferinde tek bir yazma, ya hep ya hiç.
        """
        with self._lock, self._connection:
            yield self._connection

    # ------------------------------------------------------------------
    # EN : Cache / FR : Cache / TR : Önbellek
    # ------------------------------------------------------------------
    def get(
        self, source: str, source_lang: str, target_lang: str, engine: str | None = None
    ) -> str | None:
        """Look up an existing translation / Cherche une traduction déjà faite /
        Var olan bir çeviriyi ara.

        EN : With "engine": only that engine's. Without: the most recent one,
             whatever the engine. Returns None when nothing is found.
        FR : Avec « engine » : seulement celle de ce moteur. Sans : la plus
             récente, quel que soit le moteur. Renvoie None si rien n'est trouvé.
        TR : "engine" ile: yalnızca o motorunkiler. Onsuz: motor ne olursa olsun en yenisi.
             Hiçbir şey bulunamazsa None döndürür.
        """
        return self.get_many([source], source_lang, target_lang, engine).get(source)

    def get_many(
        self,
        sources: Sequence[str],
        source_lang: str,
        target_lang: str,
        engine: str | None = None,
    ) -> dict[str, str]:
        """EN : like get(), for many.
        FR : comme get(), pour plusieurs phrases d'un coup.
        TR : get() gibi, çok sayıda için.
        """
        found: dict[str, str] = {}
        unique = list(dict.fromkeys(sources))
        query = (
            "SELECT source, translation FROM translations "
            "WHERE source_lang = ? AND target_lang = ? AND source = ?"
        )
        if engine is not None:
            query += " AND engine = ?"
        query += " ORDER BY used_at DESC LIMIT 1"
        now = _now()
        with self._transaction() as connection:
            for source in unique:
                parameters = [source_lang, target_lang, source]
                if engine is not None:
                    parameters.append(engine)
                row = connection.execute(query, parameters).fetchone()
                if row is None:
                    continue
                found[source] = row[1]
                connection.execute(
                    "UPDATE translations SET used_at = ?, use_count = use_count + 1 "
                    "WHERE source_lang = ? AND target_lang = ? AND source = ?",
                    (now, source_lang, target_lang, source),
                )
        return found

    def put(
        self,
        source: str,
        translation: str,
        source_lang: str,
        target_lang: str,
        engine: str,
    ) -> None:
        """EN : keep a translation. FR : garde une traduction. TR : bir çeviriyi sakla."""
        self.put_many({source: translation}, source_lang, target_lang, engine)

    def put_many(
        self, pairs: dict[str, str], source_lang: str, target_lang: str, engine: str
    ) -> None:
        """EN : keep many translations at once.
        FR : garde plusieurs traductions d'un coup.
        TR : çok sayıda çeviriyi bir kerede sakla.
        """
        now = _now()
        with self._transaction() as connection:
            connection.executemany(
                "INSERT INTO translations "
                "(engine, source_lang, target_lang, source, translation, created_at, used_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?) "
                "ON CONFLICT (engine, source_lang, target_lang, source) DO UPDATE SET "
                "translation = excluded.translation, used_at = excluded.used_at",
                [
                    (engine, source_lang, target_lang, source, translation, now, now)
                    for source, translation in pairs.items()
                ],
            )

    def clear_cache(self) -> None:
        """EN : empty the cache (history kept).
        FR : vide le cache (l'historique est gardé).
        TR : önbelleği boşalt (geçmiş korunur).
        """
        with self._transaction() as connection:
            connection.execute("DELETE FROM translations")
        self._vacuum()
        logger.info("Cache des traductions vidé / Translation cache emptied")

    # ------------------------------------------------------------------
    # EN : History / FR : Historique / TR : Geçmiş
    # ------------------------------------------------------------------
    def record(
        self,
        source: str,
        translation: str,
        source_lang: str,
        target_lang: str,
        engine: str,
        origin: str,
        game: str = "",
    ) -> None:
        """EN : add a line to the history.
        FR : ajoute une ligne à l'historique.
        TR : geçmişe bir satır ekle.
        """
        self.record_many([(source, translation)], source_lang, target_lang, engine, origin, game)

    def record_many(
        self,
        pairs: Sequence[tuple[str, str]],
        source_lang: str,
        target_lang: str,
        engine: str,
        origin: str,
        game: str = "",
    ) -> None:
        """EN : add many history lines.
        FR : ajoute plusieurs lignes à l'historique.
        TR : geçmişe çok sayıda satır ekle.
        """
        now = _now()
        with self._transaction() as connection:
            connection.executemany(
                "INSERT INTO history (created_at, game, engine, source_lang, target_lang, "
                "source, translation, origin) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                [
                    (now, game, engine, source_lang, target_lang, source, translation, origin)
                    for source, translation in pairs
                ],
            )

    def history(self, game: str | None = None, limit: int = 1000) -> list[HistoryEntry]:
        """EN : last history lines (most recent first).

        FR : dernières lignes de l'historique (les plus récentes d'abord).

        TR : geçmişin son satırları (en yenisi önce).
        """
        query = (
            "SELECT created_at, game, engine, source_lang, target_lang, source, translation, "
            "origin FROM history"
        )
        parameters: list[object] = []
        if game is not None:
            query += " WHERE game = ?"
            parameters.append(game)
        query += " ORDER BY id DESC LIMIT ?"
        parameters.append(limit)
        with self._lock:
            rows = self._connection.execute(query, parameters).fetchall()
        return [HistoryEntry(*row) for row in rows]

    def clear_history(self) -> None:
        """EN : empty the history (cache kept).
        FR : vide l'historique (le cache est gardé).
        TR : geçmişi boşalt (önbellek korunur).
        """
        with self._transaction() as connection:
            connection.execute("DELETE FROM history")
        self._vacuum()
        logger.info("Historique des traductions vidé / Translation history emptied")

    # ------------------------------------------------------------------
    # EN : Figures / FR : Chiffres / TR : Rakamlar
    # ------------------------------------------------------------------
    def stats(self) -> CacheStats:
        """EN : counts and size.
        FR : nombre de phrases, de lignes d'historique, taille.
        TR : sayılar ve boyut.
        """
        with self._lock:
            translations = self._connection.execute("SELECT count(*) FROM translations").fetchone()
            history = self._connection.execute("SELECT count(*) FROM history").fetchone()
        size = self.path.stat().st_size if self.path.exists() else 0
        return CacheStats(translations[0], history[0], size)

    def _vacuum(self) -> None:
        """EN : give freed space back to the disk.
        FR : rend au disque la place libérée.
        TR : boşaltılan alanı diske geri ver.
        """
        with self._lock:
            self._connection.execute("VACUUM")


def translate_with_cache(
    cache: TranslationCache,
    sources: Sequence[str],
    source_lang: str,
    target_lang: str,
    engine: str,
    translate: Callable[[list[str]], list[str]],
    game: str = "",
) -> list[str]:
    """Translate reusing the cache / Traduit en réutilisant le cache / Önbelleği kullanarak çevir.

    EN : Only sentences missing from the cache are sent to the engine
         ("translate"), each only once even if it appears several times. The
         log says how many came from the cache. Translations are kept in the
         cache and written to the history.
    FR : Seules les phrases absentes du cache sont envoyées au moteur
         (« translate »), et chacune une seule fois même si elle apparaît
         plusieurs fois. Le journal dit combien viennent du cache. Les
         traductions sont gardées dans le cache et notées dans l'historique.
    TR : Motora ("translate") yalnızca önbellekte olmayan cümleler gönderilir; her biri, birkaç
         kez geçse bile, yalnızca bir kez. Günlük, kaç tanesinin önbellekten geldiğini söyler.
         Çeviriler önbellekte saklanır ve geçmişe yazılır.
    """
    known = cache.get_many(sources, source_lang, target_lang)
    missing = [source for source in dict.fromkeys(sources) if source not in known]
    new: dict[str, str] = {}
    if missing:
        results = translate(missing)
        if len(results) != len(missing):
            raise ValueError(
                "le moteur n'a pas renvoyé autant de traductions que de phrases / "
                "the engine did not return as many translations as sentences"
            )
        new = dict(zip(missing, results, strict=True))
        cache.put_many(new, source_lang, target_lang, engine)
    from_cache = sum(1 for source in sources if source in known)
    logger.info(
        "%s phrase(s) : %s depuis le cache, %s traduite(s) par %s / "
        "%s sentence(s): %s from the cache, %s translated by %s",
        len(sources),
        from_cache,
        len(missing),
        engine,
        len(sources),
        from_cache,
        len(missing),
        engine,
    )
    cache.record_many(
        [(source, known[source]) for source in dict.fromkeys(sources) if source in known],
        source_lang,
        target_lang,
        engine,
        ORIGIN_CACHE,
        game,
    )
    cache.record_many(list(new.items()), source_lang, target_lang, engine, ORIGIN_ENGINE, game)
    translations = {**known, **new}
    return [translations[source] for source in sources]
