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

"""Online translation engines / Moteurs de traduction en ligne / Çevrim içi çeviri motorları.

EN : Seven engines, all with the same contract: Yandex free (the "page
     translation widget" method used by the LocoAI WordPress plugin;
     UNOFFICIAL: Yandex may limit or stop it at any time); Yandex Cloud
     (official key, paid; goes BEFORE the free method when a key is stored);
     Google free (like the Google Translate website, without an account;
     UNOFFICIAL too); DeepL, Google Cloud, Microsoft Translator (key) and
     LibreTranslate (server of your choice, optional key). Every error is
     turned into a clear reason (no internet, key refused, limit reached,
     service down): step 17's automatic fallback will then move to the next
     engine, then to local. Prices shown are orders of magnitude noted in
     October 2026, to be checked on each service's website.

FR : Sept moteurs, tous avec le même contrat (engines/base.py) :
       - Yandex gratuit : la méthode du « widget de traduction de page »
         utilisée par l'extension WordPress LocoAI. NON OFFICIELLE : Yandex
         peut la limiter ou l'arrêter à tout moment ;
       - Yandex Cloud (clé officielle, payant) : passe AVANT la méthode
         gratuite quand une clé est enregistrée ;
       - Google gratuit : comme le site Google Traduction, sans compte. NON
         OFFICIELLE également ;
       - DeepL, Google Cloud, Microsoft Translator (clé) et LibreTranslate
         (serveur au choix, clé facultative).
     Chaque erreur est traduite en une raison claire (pas d'internet, clé
     refusée, limite atteinte, service en panne) : le repli automatique de
     l'étape 17 passera alors au moteur suivant, puis au local.
     Les prix indiqués sont des ordres de grandeur relevés en octobre 2026,
     à vérifier sur le site de chaque service.

TR : Yedi motor, hepsi aynı sözleşmeyle: Yandex ücretsiz (LocoAI WordPress eklentisinin
     kullandığı "sayfa çeviri parçacığı" yöntemi; RESMÎ DEĞİL: Yandex onu her an sınırlayabilir
     veya durdurabilir); Yandex Cloud (resmî anahtar, ücretli; bir anahtar saklandığında
     ücretsiz yöntemden ÖNCE gelir); Google ücretsiz (Google Çeviri web sitesi gibi, hesapsız; o
     da RESMÎ DEĞİL); DeepL, Google Cloud, Microsoft Translator (anahtarlı) ve LibreTranslate
     (seçtiğin sunucu, isteğe bağlı anahtar). Her hata açık bir nedene dönüştürülür (internet
     yok, anahtar reddedildi, sınıra ulaşıldı, hizmet çöktü): 17. adımın otomatik yedeğe geçişi
     o zaman bir sonraki motora, sonra yerele geçer. Gösterilen fiyatlar Ekim 2026'da not
     edilmiş yaklaşık değerlerdir; her hizmetin web sitesinde denetlenmelidir.

     This module does not depend on Qt. / Ce module ne dépend pas de Qt. /
     Bu modül Qt'ye bağlı değildir.
"""

import html
import logging
import re
import threading
import uuid
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any

from runecast import about
from runecast.core.protect import STYLE_XML
from runecast.engines.base import Engine, EngineUnavailable, TranslationError

logger = logging.getLogger(__name__)

# EN : Unavailability reasons (shown to the user, and used by the fallback).
# FR : Raisons d'indisponibilité (affichées à l'utilisateur, et utiles au repli).
# TR : Kullanılamama nedenleri (kullanıcıya gösterilir ve yedeğe geçiş tarafından kullanılır).
REASON_OFFLINE = "offline"  # EN : no internet / FR : pas d'internet / TR : internet yok
# EN : key missing or refused
# FR : clé absente ou refusée
# TR : anahtar yok veya reddedildi
REASON_KEY = "key"
# EN : quota or limit reached
# FR : quota ou limite atteinte
# TR : kotaya veya sınıra ulaşıldı
REASON_LIMIT = "limit"
REASON_SERVICE = "service"  # EN : service down / FR : service en panne / TR : hizmet çöktü
# EN : unsupported language
# FR : langue non prise en charge
# TR : desteklenmeyen dil
REASON_LANGUAGE = "language"

USER_AGENT = f"RuneCast/{about.APP_VERSION} (+{about.REPOSITORY_URL})"

# EN : XML markers.
# FR : Repères XML (moteurs qui comprennent le HTML/XML).
# TR : XML işaretçileri.
_XML_MARKER = re.compile(r'<x id="\d+"/>')


class _NetworkLock:
    """EN : local mode lock. FR : verrou du mode local. TR : yerel mod kilidi."""

    allowed = True


# EN : In local mode this lock is closed: no online engine can connect, even by mistake.
# FR : En mode local, ce verrou est fermé : aucun moteur en ligne ne peut se connecter, même par
#      erreur.
# TR : Yerel modda bu kilit kapalıdır: hiçbir çevrim içi motor, yanlışlıkla bile bağlanamaz.
NETWORK = _NetworkLock()


def allow_online_translation(allowed: bool) -> None:
    """EN : open or close the local mode lock.
    FR : ouvre ou ferme le verrou du mode local.
    TR : yerel mod kilidini aç veya kapat.
    """
    if NETWORK.allowed != allowed:
        logger.info(
            "Traduction en ligne %s / Online translation %s",
            "autorisée" if allowed else "bloquée (mode local)",
            "allowed" if allowed else "blocked (local mode)",
        )
    NETWORK.allowed = allowed


class OnlineError(EngineUnavailable):
    """EN : online engine unavailable.
    FR : moteur en ligne indisponible, avec la raison.
    TR : çevrim içi motor kullanılamıyor.
    """

    def __init__(self, reason: str, message: str) -> None:
        super().__init__(message)
        self.reason = reason


@dataclass(frozen=True)
class EngineInfo:
    """Engine sheet / Fiche d'un moteur / Motor kartı."""

    engine_id: str
    name: str
    needs_key: bool
    unofficial: bool = False
    # EN : fields to fill in: "key", "folder_id", "url", "region".
    # FR : champs à remplir : « key », « folder_id », « url », « region ».
    # TR : doldurulacak alanlar: "key", "folder_id", "url", "region".
    fields: tuple[str, ...] = ()
    # EN : indicative price in dollars per million characters (None = free).
    # FR : prix indicatif en dollars par million de caractères (None = gratuit).
    # TR : milyon karakter başına dolar cinsinden yaklaşık fiyat (None = ücretsiz).
    price_per_million: float | None = None
    # EN : free share each month.
    # FR : part gratuite chaque mois, en caractères.
    # TR : her ayki ücretsiz pay.
    free_characters: int = 0
    signup_url: str = ""


def estimate_cost(info: EngineInfo, characters: int) -> float:
    """EN : estimated cost (in dollars) of translating "characters" characters,
         not counting the monthly free share (maybe already used).
    FR : coût estimé (en dollars) d'une traduction de « characters » caractères,
         sans compter la part gratuite mensuelle (déjà peut-être utilisée).
    TR : "characters" karakteri çevirmenin tahmini maliyeti (dolar), aylık ücretsiz pay (belki
         zaten kullanılmış) sayılmadan.
    """
    if info.price_per_million is None:
        return 0.0
    return round(info.price_per_million * characters / 1_000_000, 2)


def escape_outside_markers(text: str) -> str:
    """EN : escape & < > except in XML markers.
    FR : échappe & < > sauf dans les repères XML.
    TR : XML işaretçileri dışında & < > karakterlerini kaçışla yaz.
    """
    parts = _XML_MARKER.split(text)
    markers = _XML_MARKER.findall(text)
    escaped = [html.escape(part, quote=False) for part in parts]
    return "".join(piece for pair in zip(escaped, [*markers, ""], strict=True) for piece in pair)


class OnlineEngine(Engine):
    """Base of online engines / Base des moteurs en ligne / Çevrim içi motorların temeli."""

    online = True
    info: EngineInfo
    # EN : texts and characters per request.
    # FR : textes et caractères au plus par requête.
    # TR : istek başına metinler ve karakterler.
    max_texts = 50
    max_chars = 4000
    # EN : languages offered when the live list could not be read.
    # FR : langues proposées si la liste en direct n'a pas pu être lue.
    # TR : canlı liste okunamadığında sunulan diller.
    default_languages: frozenset[str] = frozenset()

    def __init__(
        self,
        key: str = "",
        options: dict[str, str] | None = None,
        client_factory: Callable[[], Any] | None = None,
    ) -> None:
        self.key = key.strip()
        self.options = options or {}
        self.client_factory = client_factory
        self._client: Any = None
        self._lock = threading.Lock()
        self.languages: frozenset[str] | None = None

    @property
    def engine_id(self) -> str:  # type: ignore[override]
        return self.info.engine_id

    # ------------------------------------------------------------------
    # EN : Network / FR : Réseau / TR : Ağ
    # ------------------------------------------------------------------
    def client(self):
        """EN : reused connection (faster).
        FR : connexion réutilisée (plus rapide).
        TR : yeniden kullanılan bağlantı (daha hızlı).
        """
        if self._client is None:
            if self.client_factory is not None:
                self._client = self.client_factory()
            else:
                import httpx

                self._client = httpx.Client(
                    timeout=30, follow_redirects=True, headers={"User-Agent": USER_AGENT}
                )
        return self._client

    def close(self) -> None:
        """EN : close the connection. FR : ferme la connexion. TR : bağlantıyı kapat."""
        if self._client is not None:
            self._client.close()
            self._client = None

    def request(self, method: str, url: str, **options):
        """Send a request and translate errors / Envoie une requête et traduit les erreurs /
        Bir istek gönder ve hataları çevir.

        EN : Returns the response when all is well, otherwise raises OnlineError
             with a clear reason.
        FR : Renvoie la réponse si tout va bien, sinon lève OnlineError avec une
             raison claire.
        TR : Her şey yolundaysa yanıtı döndürür, aksi halde açık bir nedenle OnlineError
             yükseltir.
        """
        import httpx

        if not NETWORK.allowed:
            raise OnlineError(
                REASON_OFFLINE,
                f"{self.info.name} : mode local, aucune connexion / local mode, no connection",
            )
        try:
            response = self.client().request(method, url, **options)
        except (httpx.ConnectError, httpx.ConnectTimeout, httpx.ProxyError) as error:
            raise OnlineError(
                REASON_OFFLINE, f"{self.info.name} : pas de connexion / no connection"
            ) from error
        except httpx.TimeoutException as error:
            raise OnlineError(
                REASON_SERVICE, f"{self.info.name} : délai dépassé / timed out"
            ) from error
        except httpx.HTTPError as error:
            raise OnlineError(REASON_SERVICE, f"{self.info.name} : {error}") from error
        status = response.status_code
        if status in (401, 403):
            raise OnlineError(
                REASON_KEY, f"{self.info.name} : accès refusé / access refused ({status})"
            )
        if status in (429, 456):
            raise OnlineError(
                REASON_LIMIT, f"{self.info.name} : limite atteinte / limit reached ({status})"
            )
        if status >= 500:
            raise OnlineError(
                REASON_SERVICE, f"{self.info.name} : service en panne / service down ({status})"
            )
        if status >= 400:
            raise OnlineError(
                REASON_SERVICE, f"{self.info.name} : requête refusée / request refused ({status})"
            )
        return response

    # ------------------------------------------------------------------
    # EN : Common contract / FR : Contrat commun / TR : Ortak sözleşme
    # ------------------------------------------------------------------
    def code(self, language: str) -> str:
        """EN : the engine's own language code.
        FR : code de langue propre au moteur.
        TR : motorun kendi dil kodu.
        """
        return language

    def supports(self, source_lang: str, target_lang: str) -> bool:
        known = self.languages if self.languages is not None else self.default_languages
        if not known:
            return True
        return self.code(source_lang) in known and self.code(target_lang) in known

    def check_key(self) -> None:
        """EN : is a key stored?
        FR : une clé est-elle enregistrée ?
        TR : bir anahtar saklanmış mı?
        """
        if self.info.needs_key and not self.key:
            raise OnlineError(REASON_KEY, f"{self.info.name} : aucune clé / no key")

    def translate(self, texts: Sequence[str], source_lang: str, target_lang: str) -> list[str]:
        self.check_key()
        if source_lang == target_lang:
            return list(texts)
        results: list[str] = [""] * len(texts)
        pending = [(index, text) for index, text in enumerate(texts) if text.strip()]
        for index, text in enumerate(texts):
            if not text.strip():
                results[index] = text
        with self._lock:
            for batch in self._batches(pending):
                translated = self.translate_batch(
                    [text for _i, text in batch], source_lang, target_lang
                )
                if len(translated) != len(batch):
                    raise TranslationError(
                        f"{self.info.name} : réponse incomplète / incomplete answer"
                    )
                for (index, _text), result in zip(batch, translated, strict=True):
                    results[index] = result
        return results

    def _batches(self, items: list[tuple[int, str]]):
        """EN : group texts into batches respecting the engine's limits.

        FR : regroupe les textes en lots qui respectent les limites du moteur.

        TR : metinleri motorun sınırlarına uyan gruplara ayır.
        """
        batch: list[tuple[int, str]] = []
        size = 0
        for item in items:
            length = len(item[1])
            if batch and (len(batch) >= self.max_texts or size + length > self.max_chars):
                yield batch
                batch, size = [], 0
            batch.append(item)
            size += length
        if batch:
            yield batch

    def translate_batch(self, texts: list[str], source_lang: str, target_lang: str) -> list[str]:
        raise NotImplementedError

    def fetch_languages(self) -> frozenset[str]:
        """EN : languages read live from the engine (when possible).

        FR : langues lues en direct auprès du moteur (si possible).

        TR : motordan canlı okunan diller (mümkün olduğunda).
        """
        return self.default_languages


# EN : Common base languages.
# FR : Langues de base communes (les 15 langues de l'interface et les plus courantes).
# TR : Ortak temel diller.
COMMON_LANGUAGES = frozenset(
    "en fr es pt it de nl pl cs ro hu sv da fi el ru uk bg ar fa he hi id ms vi th ja ko zh "
    "tr az uz kk ky tt".split()
)


# ----------------------------------------------------------------------
# EN : Yandex free (widget) / FR : Yandex gratuit (widget) / TR : Yandex ücretsiz (parçacık)
# ----------------------------------------------------------------------
class YandexFreeEngine(OnlineEngine):
    """Yandex free (unofficial) / Yandex gratuit (non officiel) / Yandex ücretsiz (resmî değil).

    EN : Two free entrances, tried in this order; the first that answers is
         kept: 1. Yandex BROWSER's translation service (the one translating
         pages in Yandex Browser): no key, no session, just a random id.
         Method documented by the free project OverTranslate (MIT license),
         measured on 30 October 2026; rules: GET request (a POST is refused),
         text sent as HTML (text mode is refused), about 2,000 characters at
         most per request. 2. The page-translation WIDGET (LocoAI's method):
         in October 2026 it often answers "429 limited". The
         translate.yandex.com site shows a captcha to programs.
    FR : Deux portes d'entrée gratuites, essayées dans cet ordre ; la première
         qui répond est retenue :
           1. le service de traduction du NAVIGATEUR Yandex (celui qui traduit
              les pages dans Yandex Browser) : pas de clé, pas de session, un
              simple identifiant au hasard. Méthode documentée par le projet
              libre OverTranslate (licence MIT), mesurée le 30 octobre 2026 ;
              règles à respecter : demande GET (un POST est refusé), texte
              envoyé en HTML (le mode texte est refusé), environ 2 000
              caractères au plus par demande ;
           2. le WIDGET de traduction de page (méthode de LocoAI) : en octobre
              2026, il répond souvent « 429 limited ».
         Le site translate.yandex.com, lui, affiche un captcha aux programmes.
    TR : Bu sırayla denenen iki ücretsiz giriş; ilk yanıt veren tutulur: 1. Yandex
         TARAYICISI'nın çeviri hizmeti (Yandex Browser'da sayfaları çeviren): anahtar yok,
         oturum yok, yalnızca rastgele bir kimlik. Ücretsiz OverTranslate projesinin (MIT
         lisansı) belgelediği yöntem, 30 Ekim 2026'da ölçüldü; kurallar: GET isteği (POST
         reddedilir), metin HTML olarak gönderilir (düz metin modu reddedilir), istek başına en
         fazla yaklaşık 2.000 karakter. 2. Sayfa çeviri PARÇACIĞI (LocoAI'nin yöntemi): Ekim
         2026'da sık sık "429 sınırlandı" yanıtı veriyor. translate.yandex.com sitesi
         programlara bir captcha gösterir.
    """

    info = EngineInfo(
        "yandex_free",
        "Yandex",
        needs_key=False,
        unofficial=True,
        signup_url="https://translate.yandex.com/",
    )
    max_texts = 50
    max_chars = 1000
    BROWSER_URL = "https://browser.translate.yandex.net/api/v1/tr.json"
    WIDGET_URL = (
        "https://translate.yandex.net/website-widget/v1/widget.js"
        "?widgetId=ytWidget&pageLang=en&widgetTheme=light&autoMode=false"
    )
    API_URL = "https://translate.yandex.net/api/v1/tr.json"
    SID = re.compile(r"""sid\s*:\s*['"]([0-9a-fA-F.]+)['"]""")
    METHODS = ("browser", "widget")
    default_languages = COMMON_LANGUAGES | {"tk", "ba", "cv", "sah", "ug"}

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        # EN : random identifier (32 hex digits), specific to this session.
        # FR : identifiant au hasard (32 chiffres hexadécimaux), propre à cette session.
        # TR : bu oturuma özgü rastgele kimlik (32 onaltılık basamak).
        self.browser_id = f"{uuid.uuid4().hex}-0-0"
        self.sid = ""
        self.method = ""

    def code(self, language: str) -> str:
        return {"pt-BR": "pt", "zh-Hant": "zh"}.get(language, language)

    def supports(self, source_lang: str, target_lang: str) -> bool:
        # EN : Yandex writes simplified Chinese only.
        # FR : Yandex n'écrit qu'un chinois (simplifié).
        # TR : Yandex yalnızca basitleştirilmiş Çince yazar.
        return target_lang != "zh-Hant" and super().supports(source_lang, target_lang)

    def translate_batch(self, texts, source_lang, target_lang):
        lang = f"{self.code(source_lang)}-{self.code(target_lang)}"
        escaped = [html.escape(text, quote=False) for text in texts]
        methods = [self.method] if self.method else list(self.METHODS)
        failure: OnlineError | None = None
        for method in methods:
            try:
                data = (
                    self._browser(escaped, lang)
                    if method == "browser"
                    else self._widget(escaped, lang)
                )
            except OnlineError as error:
                if error.reason == REASON_OFFLINE:
                    raise
                failure = error
                continue
            if self.method != method:
                logger.info("Yandex gratuit : méthode / Yandex free: method %s", method)
            self.method = method
            return [html.unescape(text) for text in data["text"]]
        raise failure or OnlineError(REASON_SERVICE, "Yandex")

    @staticmethod
    def _check(data: dict) -> dict:
        """EN : check Yandex's JSON answer.
        FR : vérifie la réponse JSON de Yandex.
        TR : Yandex'in JSON yanıtını denetle.
        """
        code = data.get("code", 200)
        if code == 501:
            raise OnlineError(
                REASON_LANGUAGE, "Yandex : langues non prises en charge / unsupported"
            )
        if code != 200 or not isinstance(data.get("text"), list):
            raise OnlineError(REASON_SERVICE, f"Yandex : {data.get('message', code)}")
        return data

    def _browser(self, texts: list[str], lang: str) -> dict:
        """EN : entrance 1: Yandex Browser.
        FR : porte n° 1 : le service du navigateur Yandex.
        TR : giriş 1: Yandex Browser.
        """
        params = [
            ("id", self.browser_id),
            ("srv", "yabrowser"),
            ("format", "html"),
            ("lang", lang),
            *(("text", text) for text in texts),
        ]
        return self._check(
            self.request("GET", f"{self.BROWSER_URL}/translate", params=params).json()
        )

    def session_id(self, refresh: bool = False) -> str:
        """EN : session id read from the widget.
        FR : identifiant de session lu dans le widget.
        TR : parçacıktan okunan oturum kimliği.
        """
        if refresh or not self.sid:
            script = self.request("GET", self.WIDGET_URL).text
            match = self.SID.search(script)
            if match is None:
                raise OnlineError(REASON_SERVICE, "Yandex : widget modifié / widget changed")
            self.sid = match.group(1)
        return self.sid

    def _widget(self, texts: list[str], lang: str) -> dict:
        """EN : entrance 2: page widget (LocoAI).
        FR : porte n° 2 : le widget de page (LocoAI).
        TR : giriş 2: sayfa parçacığı (LocoAI).
        """
        for attempt in (1, 2):
            sid = self.session_id(refresh=attempt == 2)
            try:
                response = self.request(
                    "POST",
                    f"{self.API_URL}/translate",
                    params={
                        "srv": "tr-url-widget",
                        "id": f"{sid}-0-0",
                        "format": "html",
                        "lang": lang,
                    },
                    data={"text": texts},
                )
                return self._check(response.json())
            except OnlineError as error:
                # EN : expired id: ask for a new one, once.
                # FR : identifiant périmé : on en redemande un, une fois.
                # TR : süresi dolmuş kimlik: bir kez yenisini iste.
                if attempt == 2 or error.reason != REASON_KEY:
                    raise
        raise OnlineError(REASON_SERVICE, "Yandex")  # pragma: no cover

    def fetch_languages(self):
        response = self.request(
            "GET", f"{self.BROWSER_URL}/getLangs", params={"srv": "yabrowser", "ui": "en"}
        )
        return frozenset(response.json().get("langs", {}))


# ----------------------------------------------------------------------
# EN : Yandex Cloud (official key)
# FR : Yandex Cloud (clé officielle)
# TR : Yandex Cloud (resmî anahtar)
# ----------------------------------------------------------------------
class YandexCloudEngine(OnlineEngine):
    """Yandex Cloud Translate v2 (API key + folder id / clé API + identifiant de dossier /
    API anahtarı + klasör kimliği).
    """

    info = EngineInfo(
        "yandex_key",
        "Yandex Cloud",
        needs_key=True,
        fields=("key", "folder_id"),
        price_per_million=4.10,
        signup_url="https://yandex.cloud/en/services/translate",
    )
    max_texts = 50
    max_chars = 9000
    URL = "https://translate.api.cloud.yandex.net/translate/v2"
    default_languages = YandexFreeEngine.default_languages

    def translate_batch(self, texts, source_lang, target_lang):
        response = self.request(
            "POST",
            f"{self.URL}/translate",
            headers={"Authorization": f"Api-Key {self.key}"},
            json={
                "folderId": self.options.get("folder_id", ""),
                "texts": texts,
                "sourceLanguageCode": source_lang.split("-")[0],
                "targetLanguageCode": target_lang.split("-")[0],
                "format": "PLAIN_TEXT",
            },
        )
        return [item["text"] for item in response.json()["translations"]]


# ----------------------------------------------------------------------
# EN : Google free / FR : Google gratuit / TR : Google ücretsiz
# ----------------------------------------------------------------------
class GoogleFreeEngine(OnlineEngine):
    """Google Translate without account / Google Traduction sans compte (non officiel) /
    Hesapsız Google Çeviri.
    """

    info = EngineInfo(
        "google_free",
        "Google",
        needs_key=False,
        unofficial=True,
        signup_url="https://translate.google.com/",
    )
    max_texts = 1
    max_chars = 4500
    URL = "https://translate.googleapis.com/translate_a/single"
    default_languages = COMMON_LANGUAGES | {"tk", "ug", "zh-CN", "zh-TW", "pt-PT"}

    def code(self, language: str) -> str:
        return {"pt": "pt-PT", "pt-BR": "pt", "zh": "zh-CN", "zh-Hant": "zh-TW"}.get(
            language, language
        )

    def supports(self, source_lang, target_lang):
        # EN : Google covers 200+ languages
        # FR : Google couvre plus de 200 langues
        # TR : Google 200'den fazla dili kapsar
        return True

    def translate_batch(self, texts, source_lang, target_lang):
        response = self.request(
            "GET",
            self.URL,
            params={
                "client": "gtx",
                "sl": self.code(source_lang),
                "tl": self.code(target_lang),
                "dt": "t",
                "q": texts[0],
            },
        )
        data = response.json()
        try:
            return ["".join(part[0] for part in data[0] if part and part[0])]
        except (TypeError, IndexError) as error:
            raise OnlineError(
                REASON_SERVICE, "Google : réponse inattendue / unexpected answer"
            ) from error


# ----------------------------------------------------------------------
# EN : DeepL / FR : DeepL / TR : DeepL
# ----------------------------------------------------------------------
class DeepLEngine(OnlineEngine):
    """DeepL API Free or Pro / DeepL API Free ou Pro / DeepL API Free veya Pro."""

    info = EngineInfo(
        "deepl",
        "DeepL",
        needs_key=True,
        fields=("key",),
        price_per_million=25.0,
        free_characters=500_000,
        signup_url="https://www.deepl.com/pro-api",
    )
    marker_style = STYLE_XML
    max_texts = 50
    max_chars = 30000
    default_languages = frozenset(
        "en fr es pt pt-BR it de nl pl cs ro hu sv da fi el ru uk bg ar he id ja ko zh zh-Hant "
        "tr lt lv et sk sl nb vi th".split()
    )

    @property
    def url(self) -> str:
        """EN : free keys end with ":fx".
        FR : les clés gratuites finissent par « :fx ».
        TR : ücretsiz anahtarlar ":fx" ile biter.
        """
        host = "api-free.deepl.com" if self.key.endswith(":fx") else "api.deepl.com"
        return f"https://{host}/v2"

    @staticmethod
    def source_code(language: str) -> str:
        return language.split("-")[0].upper()

    @staticmethod
    def target_code(language: str) -> str:
        special = {
            "en": "EN-GB",
            "pt": "PT-PT",
            "pt-BR": "PT-BR",
            "zh": "ZH-HANS",
            "zh-Hant": "ZH-HANT",
        }
        return special.get(language, language.upper())

    def code(self, language: str) -> str:
        return language

    def translate_batch(self, texts, source_lang, target_lang):
        response = self.request(
            "POST",
            f"{self.url}/translate",
            headers={"Authorization": f"DeepL-Auth-Key {self.key}"},
            json={
                "text": [escape_outside_markers(text) for text in texts],
                "source_lang": self.source_code(source_lang),
                "target_lang": self.target_code(target_lang),
                "tag_handling": "xml",
                "ignore_tags": ["x"],
            },
        )
        return [html.unescape(item["text"]) for item in response.json()["translations"]]


# ----------------------------------------------------------------------
# EN : Google Cloud / FR : Google Cloud / TR : Google Cloud
# ----------------------------------------------------------------------
class GoogleCloudEngine(OnlineEngine):
    """with key / Google Cloud Translation (v2) avec clé / anahtarlı."""

    info = EngineInfo(
        "google_cloud",
        "Google Cloud",
        needs_key=True,
        fields=("key",),
        price_per_million=20.0,
        free_characters=500_000,
        signup_url="https://cloud.google.com/translate",
    )
    max_texts = 100
    max_chars = 25000
    URL = "https://translation.googleapis.com/language/translate/v2"

    def code(self, language: str) -> str:
        return GoogleFreeEngine.code(self, language)

    def supports(self, source_lang, target_lang):
        return True

    def translate_batch(self, texts, source_lang, target_lang):
        response = self.request(
            "POST",
            self.URL,
            params={"key": self.key},
            json={
                "q": texts,
                "source": self.code(source_lang),
                "target": self.code(target_lang),
                "format": "text",
            },
        )
        return [item["translatedText"] for item in response.json()["data"]["translations"]]


# ----------------------------------------------------------------------
# EN : Microsoft / FR : Microsoft / TR : Microsoft
# ----------------------------------------------------------------------
class MicrosoftEngine(OnlineEngine):
    """with key / Microsoft Translator (Azure) avec clé / anahtarlı."""

    info = EngineInfo(
        "microsoft",
        "Microsoft Translator",
        needs_key=True,
        fields=("key", "region"),
        price_per_million=10.0,
        free_characters=2_000_000,
        signup_url="https://azure.microsoft.com/products/ai-services/ai-translator",
    )
    max_texts = 100
    max_chars = 9000
    URL = "https://api.cognitive.microsofttranslator.com"

    def code(self, language: str) -> str:
        return {"pt": "pt-PT", "pt-BR": "pt", "zh": "zh-Hans"}.get(language, language)

    def supports(self, source_lang, target_lang):
        return True

    def translate_batch(self, texts, source_lang, target_lang):
        headers = {"Ocp-Apim-Subscription-Key": self.key}
        if self.options.get("region"):
            headers["Ocp-Apim-Subscription-Region"] = self.options["region"]
        response = self.request(
            "POST",
            f"{self.URL}/translate",
            params={
                "api-version": "3.0",
                "from": self.code(source_lang),
                "to": self.code(target_lang),
            },
            headers=headers,
            json=[{"Text": text} for text in texts],
        )
        return [item["translations"][0]["text"] for item in response.json()]


# ----------------------------------------------------------------------
# EN : LibreTranslate / FR : LibreTranslate / TR : LibreTranslate
# ----------------------------------------------------------------------
class LibreTranslateEngine(OnlineEngine):
    """LibreTranslate (server of your choice) / LibreTranslate (serveur au choix) /
    LibreTranslate (seçtiğin sunucu).
    """

    info = EngineInfo(
        "libretranslate",
        "LibreTranslate",
        needs_key=False,
        fields=("url", "key"),
        signup_url="https://libretranslate.com/",
    )
    max_texts = 50
    max_chars = 5000
    DEFAULT_URL = "https://libretranslate.com"

    def code(self, language: str) -> str:
        return {"pt-BR": "pb", "zh": "zh-Hans", "zh-Hant": "zh-Hant"}.get(language, language)

    def supports(self, source_lang, target_lang):
        return True

    @property
    def url(self) -> str:
        return (self.options.get("url") or self.DEFAULT_URL).rstrip("/")

    def translate_batch(self, texts, source_lang, target_lang):
        payload = {
            "q": texts,
            "source": self.code(source_lang),
            "target": self.code(target_lang),
            "format": "text",
        }
        if self.key:
            payload["api_key"] = self.key
        response = self.request("POST", f"{self.url}/translate", json=payload)
        translated = response.json()["translatedText"]
        return translated if isinstance(translated, list) else [translated]


# EN : All online engines, in default order (Yandex key before Yandex free).
# FR : Tous les moteurs en ligne, dans l'ordre par défaut (clé Yandex avant le
#      Yandex gratuit, comme décidé le 18 octobre).
# TR : Tüm çevrim içi motorlar, varsayılan sırayla (anahtarlı Yandex, ücretsiz Yandex'ten önce).
ENGINE_CLASSES: dict[str, type[OnlineEngine]] = {
    cls.info.engine_id: cls
    for cls in (
        YandexCloudEngine,
        YandexFreeEngine,
        GoogleFreeEngine,
        DeepLEngine,
        GoogleCloudEngine,
        MicrosoftEngine,
        LibreTranslateEngine,
    )
}
DEFAULT_ORDER = tuple(ENGINE_CLASSES)
# EN : Engines enabled at first.
# FR : Moteurs activés au départ (sans clé à saisir).
# TR : Başlangıçta etkin motorlar.
DEFAULT_ENABLED = ("yandex_free", "google_free")


def create_engine(
    engine_id: str,
    key: str = "",
    options: dict[str, str] | None = None,
    client_factory: Callable[[], Any] | None = None,
) -> OnlineEngine:
    """EN : build an online engine.
    FR : fabrique un moteur en ligne.
    TR : bir çevrim içi motor oluştur.
    """
    return ENGINE_CLASSES[engine_id](key, options, client_factory)
