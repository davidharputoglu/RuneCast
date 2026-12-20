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

"""Online engine and key storage tests (step 16) / Tests des moteurs en ligne et du
rangement des clés (étape 16) / Çevrim içi motor ve anahtar saklama testleri (16. adım).

EN : Here, a fake server answers instead of Yandex, Google, DeepL…: each
     engine must send the right request, read the answer correctly, and turn
     every failure into a clear reason. The real free Yandex and Google are
     tried by GitHub ("Online engines" check).
FR : Ici, un faux serveur répond à la place de Yandex, Google, DeepL… : on
     vérifie que chaque moteur envoie la bonne demande, lit bien la réponse,
     et transforme chaque panne en raison claire. Les vrais Yandex et Google
     gratuits sont essayés par GitHub (test « Moteurs en ligne »).
TR : Burada Yandex, Google, DeepL… yerine sahte bir sunucu yanıt verir: her motor doğru isteği
     göndermeli, yanıtı doğru okumalı ve her başarısızlığı açık bir nedene dönüştürmelidir.
     Gerçek ücretsiz Yandex ve Google GitHub tarafından denenir ("Online engines" denetimi).
"""

import json
import os
import re
from pathlib import Path

import httpx
import pytest

from runecast.core.protect import STYLE_XML, protect, restore
from runecast.core.secrets import KeyStore
from runecast.engines.online import (
    DEFAULT_ENABLED,
    DEFAULT_ORDER,
    ENGINE_CLASSES,
    REASON_KEY,
    REASON_LANGUAGE,
    REASON_LIMIT,
    REASON_OFFLINE,
    REASON_SERVICE,
    OnlineError,
    create_engine,
    escape_outside_markers,
    estimate_cost,
)


def fake(handler):
    """EN : client connected to a fake server.
    FR : client relié à un faux serveur.
    TR : sahte bir sunucuya bağlı istemci.
    """
    requests: list[httpx.Request] = []

    def recorder(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return handler(request)

    return (lambda: httpx.Client(transport=httpx.MockTransport(recorder))), requests


def test_default_order_and_enabled() -> None:
    """EN : Yandex key before Yandex free; free Yandex and Google enabled.

    FR : Yandex à clé avant Yandex gratuit ; Yandex et Google gratuits activés.

    TR : anahtarlı Yandex, ücretsiz Yandex'ten önce; ücretsiz Yandex ve Google etkin.
    """
    assert DEFAULT_ORDER[:3] == ("yandex_key", "yandex_free", "google_free")
    assert DEFAULT_ENABLED == ("yandex_free", "google_free")
    assert set(DEFAULT_ORDER) == set(ENGINE_CLASSES) and len(DEFAULT_ORDER) == 7
    assert all(ENGINE_CLASSES[e].info.unofficial for e in DEFAULT_ENABLED)


def test_yandex_free_browser_service() -> None:
    """EN : Yandex free: Yandex Browser's service, as GET, texts HTML-escaped, without
         fetching any session.
    FR : Yandex gratuit : service du navigateur Yandex, en GET, textes échappés en HTML,
         sans aller chercher de session.
    TR : ücretsiz Yandex: Yandex Browser'ın hizmeti, GET olarak, metinler HTML kaçışlı, oturum
         almadan.
    """

    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        assert request.url.host == "browser.translate.yandex.net"
        params = request.url.params
        assert params["srv"] == "yabrowser" and params["format"] == "html"
        assert params["lang"] == "en-fr"
        assert re.fullmatch(r"[0-9a-f]{32}-0-0", params["id"])
        assert params.get_list("text") == ["Tom &amp; Jerry &lt;3", "Hi"]
        return httpx.Response(
            200, json={"code": 200, "lang": "en-fr", "text": ["Tom &amp; Jerry FR", "Salut"]}
        )

    factory, requests = fake(handler)
    engine = create_engine("yandex_free", client_factory=factory)
    assert engine.translate(["Tom & Jerry <3", "Hi", ""], "en", "fr") == [
        "Tom & Jerry FR",
        "Salut",
        "",
    ]
    assert engine.method == "browser" and len(requests) == 1


def test_yandex_free_falls_back_to_widget() -> None:
    """EN : browser service refused (429): the widget takes over, then it is kept.

    FR : service du navigateur refusé (429) : le widget prend le relais, puis il est retenu.

    TR : tarayıcı hizmeti reddetti (429): parçacık devralıyor, sonra o tutuluyor.
    """
    calls = {"browser": 0, "widget": 0, "translate": 0}

    def handler(request):
        if request.url.host == "browser.translate.yandex.net":
            calls["browser"] += 1
            return httpx.Response(429, text="limited")
        if "widget.js" in str(request.url):
            calls["widget"] += 1
            return httpx.Response(200, text="var x={sid: 'abc123.def456', other: 1}")
        calls["translate"] += 1
        assert request.url.params["id"] == "abc123.def456-0-0"
        return httpx.Response(200, json={"code": 200, "text": ["Salut"]})

    factory, _requests = fake(handler)
    engine = create_engine("yandex_free", client_factory=factory)
    assert engine.translate(["Hi"], "en", "fr") == ["Salut"]
    assert engine.translate(["Hi"], "en", "fr") == ["Salut"]
    assert engine.method == "widget"
    assert calls == {"browser": 1, "widget": 1, "translate": 2}


def test_yandex_free_refreshes_expired_widget_id() -> None:
    """EN : widget: expired id (403): a new one is asked for, only once.

    FR : widget : identifiant périmé (403) : on en redemande un, une seule fois.

    TR : parçacık: süresi dolmuş kimlik (403): yalnızca bir kez yenisi isteniyor.
    """
    calls = {"translate": 0, "widget": 0}

    def handler(request):
        if request.url.host == "browser.translate.yandex.net":
            return httpx.Response(429)
        if "widget.js" in str(request.url):
            calls["widget"] += 1
            return httpx.Response(200, text=f"sid: '{calls['widget']}aa'")
        calls["translate"] += 1
        if request.url.params["id"].startswith("1aa"):
            return httpx.Response(403)
        return httpx.Response(200, json={"code": 200, "text": ["Salut"]})

    factory, _requests = fake(handler)
    engine = create_engine("yandex_free", client_factory=factory)
    assert engine.translate(["Hi"], "en", "fr") == ["Salut"]
    assert calls == {"translate": 2, "widget": 2}


def test_yandex_free_both_doors_closed() -> None:
    """EN : both entrances refuse: clear reason, the fallback takes over.

    FR : les deux portes refusent : raison claire, le repli prend le relais.

    TR : iki giriş de reddediyor: açık neden, yedeğe geçiş devralıyor.
    """

    def handler(request):
        if request.url.host == "browser.translate.yandex.net":
            return httpx.Response(429)
        return httpx.Response(200, text="nothing here")

    factory, _r = fake(handler)
    with pytest.raises(OnlineError) as caught:
        create_engine("yandex_free", client_factory=factory).translate(["Hi"], "en", "fr")
    assert caught.value.reason == REASON_SERVICE


def test_yandex_free_offline_does_not_try_twice() -> None:
    """EN : no internet: no useless retry.
    FR : pas d'internet : pas d'autre essai inutile.
    TR : internet yok: gereksiz yeniden deneme yok.
    """
    factory, requests = fake(
        lambda request: (_ for _ in ()).throw(httpx.ConnectError("x", request=request))
    )
    with pytest.raises(OnlineError) as caught:
        create_engine("yandex_free", client_factory=factory).translate(["Hi"], "en", "fr")
    assert caught.value.reason == REASON_OFFLINE and len(requests) == 1


def test_yandex_free_languages() -> None:
    """EN : unsupported direction (501); Traditional Chinese refused beforehand.

    FR : direction non prise en charge (501) ; chinois traditionnel refusé d'avance.

    TR : desteklenmeyen yön (501); Geleneksel Çince önceden reddediliyor.
    """
    factory, _r = fake(lambda request: httpx.Response(200, json={"code": 501, "message": "x"}))
    engine = create_engine("yandex_free", client_factory=factory)
    engine.method = "browser"
    with pytest.raises(OnlineError) as caught:
        engine.translate(["Hi"], "en", "xx")
    assert caught.value.reason == REASON_LANGUAGE
    assert not engine.supports("en", "zh-Hant") and engine.supports("en", "zh")
    assert engine.code("pt-BR") == "pt"


def test_yandex_cloud() -> None:
    """EN : Yandex Cloud: API key and folder.
    FR : Yandex Cloud : clé API et dossier.
    TR : Yandex Cloud: API anahtarı ve klasör.
    """

    def handler(request):
        assert request.headers["Authorization"] == "Api-Key secret"
        body = json.loads(request.content)
        assert body["folderId"] == "b1g" and body["targetLanguageCode"] == "kk"
        return httpx.Response(200, json={"translations": [{"text": "Сәлем"}]})

    factory, _r = fake(handler)
    engine = create_engine("yandex_key", "secret", {"folder_id": "b1g"}, factory)
    assert engine.translate(["Hello"], "en", "kk") == ["Сәлем"]


def test_google_free() -> None:
    """EN : Google free: pieces joined; Portugal Portuguese = "pt-PT".

    FR : Google gratuit : morceaux recollés ; portugais du Portugal = « pt-PT ».

    TR : ücretsiz Google: parçalar birleştiriliyor; Portekiz Portekizcesi = "pt-PT".
    """

    def handler(request):
        assert request.url.params["client"] == "gtx"
        assert request.url.params["tl"] == "pt-PT"
        return httpx.Response(
            200, json=[[["Olá. ", "Hello. "], ["Tudo bem?", "All good?"]], None, "en"]
        )

    factory, requests = fake(handler)
    engine = create_engine("google_free", client_factory=factory)
    assert engine.translate(["Hello. All good?", "Second"], "en", "pt") == [
        "Olá. Tudo bem?",
        "Olá. Tudo bem?",
    ]
    # EN : one text per request
    # FR : un texte par requête
    # TR : istek başına bir metin
    assert len(requests) == 2


def test_deepl_free_key_and_xml_markers() -> None:
    """EN : DeepL: ":fx" key = free API; XML markers kept as they are.

    FR : DeepL : clé « :fx » = API gratuite ; repères XML gardés tels quels.

    TR : DeepL: ":fx" anahtarı = ücretsiz API; XML işaretçileri olduğu gibi korunuyor.
    """
    protected = protect("{b}Tom & Jerry{/b} [player]", style=STYLE_XML)

    def handler(request):
        assert request.url.host == "api-free.deepl.com"
        assert request.headers["Authorization"] == "DeepL-Auth-Key k:fx"
        body = json.loads(request.content)
        assert body["text"] == ['<x id="0"/>Tom &amp; Jerry<x id="1"/> <x id="2"/>']
        assert body["target_lang"] == "PT-PT" and body["tag_handling"] == "xml"
        return httpx.Response(
            200,
            json={
                "translations": [{"text": '<x id="0"/>Tom &amp; Jerry PT<x id="1"/> <x id="2"/>'}]
            },
        )

    factory, _r = fake(handler)
    engine = create_engine("deepl", "k:fx", client_factory=factory)
    result = restore(engine.translate([protected.masked], "en", "pt")[0], protected)
    assert result.ok and result.text == "{b}Tom & Jerry PT{/b} [player]"
    assert create_engine("deepl", "pro-key").url == "https://api.deepl.com/v2"


def test_google_cloud_microsoft_libretranslate() -> None:
    """EN : the three other key engines.
    FR : les trois autres moteurs à clé.
    TR : diğer üç anahtarlı motor.
    """

    def handler(request):
        host = request.url.host
        if host == "translation.googleapis.com":
            assert request.url.params["key"] == "g"
            return httpx.Response(200, json={"data": {"translations": [{"translatedText": "G"}]}})
        if host == "api.cognitive.microsofttranslator.com":
            assert request.headers["Ocp-Apim-Subscription-Region"] == "westeurope"
            assert request.url.params["to"] == "zh-Hans"
            return httpx.Response(200, json=[{"translations": [{"text": "M"}]}])
        body = json.loads(request.content)
        assert str(request.url).startswith("https://lt.exemple.org/translate")
        assert body["api_key"] == "l" and body["target"] == "pb"
        return httpx.Response(200, json={"translatedText": ["L"]})

    factory, _r = fake(handler)
    assert create_engine("google_cloud", "g", client_factory=factory).translate(
        ["x"], "en", "fr"
    ) == ["G"]
    microsoft = create_engine("microsoft", "m", {"region": "westeurope"}, factory)
    assert microsoft.translate(["x"], "en", "zh") == ["M"]
    libre = create_engine("libretranslate", "l", {"url": "https://lt.exemple.org/"}, factory)
    assert libre.translate(["x"], "en", "pt-BR") == ["L"]


@pytest.mark.parametrize(
    ("status", "reason"),
    [
        (401, REASON_KEY),
        (403, REASON_KEY),
        (429, REASON_LIMIT),
        (456, REASON_LIMIT),
        (503, REASON_SERVICE),
        (400, REASON_SERVICE),
    ],
)
def test_errors_become_clear_reasons(status: int, reason: str) -> None:
    """EN : every failure becomes a clear reason.
    FR : chaque panne devient une raison claire.
    TR : her başarısızlık açık bir nedene dönüşüyor.
    """
    factory, _r = fake(lambda request: httpx.Response(status))
    with pytest.raises(OnlineError) as caught:
        create_engine("google_cloud", "k", client_factory=factory).translate(["x"], "en", "fr")
    assert caught.value.reason == reason


def test_no_internet() -> None:
    """EN : no internet: "offline" reason.
    FR : pas d'internet : raison « offline ».
    TR : internet yok: "offline" nedeni.
    """

    def handler(request):
        raise httpx.ConnectError("réseau coupé", request=request)

    factory, _r = fake(handler)
    with pytest.raises(OnlineError) as caught:
        create_engine("google_free", client_factory=factory).translate(["x"], "en", "fr")
    assert caught.value.reason == REASON_OFFLINE


def test_missing_key() -> None:
    """EN : paid engine without key: nothing sent.
    FR : moteur payant sans clé : rien envoyé.
    TR : anahtarsız ücretli motor: hiçbir şey gönderilmiyor.
    """
    factory, requests = fake(lambda request: httpx.Response(200))
    with pytest.raises(OnlineError) as caught:
        create_engine("deepl", client_factory=factory).translate(["x"], "en", "fr")
    assert caught.value.reason == REASON_KEY and requests == []


def test_batches_respect_limits() -> None:
    """EN : batch limits.
    FR : les lots respectent le nombre de textes et de caractères.
    TR : grup sınırları.
    """
    sizes: list[int] = []

    def handler(request):
        texts = json.loads(request.content)["q"]
        sizes.append(len(texts))
        return httpx.Response(
            200, json={"data": {"translations": [{"translatedText": t} for t in texts]}}
        )

    factory, _r = fake(handler)
    engine = create_engine("google_cloud", "k", client_factory=factory)
    engine.max_texts, engine.max_chars = 3, 20
    texts = [f"phrase {n}" for n in range(8)]
    assert engine.translate(texts, "en", "fr") == texts
    # EN : at most 20 characters
    # FR : 20 caractères au plus
    # TR : en fazla 20 karakter
    assert sizes == [2, 2, 2, 2]
    engine.max_chars = 1000
    sizes.clear()
    engine.translate(texts, "en", "fr")
    # EN : at most 3 texts
    # FR : 3 textes au plus
    # TR : en fazla 3 metin
    assert sizes == [3, 3, 2]


def test_escape_and_cost() -> None:
    """EN : escaping outside markers; cost.
    FR : échappement hors repères ; coût estimé.
    TR : işaretçilerin dışında kaçış; maliyet.
    """
    assert escape_outside_markers('a < b <x id="0"/> & c') == 'a &lt; b <x id="0"/> &amp; c'
    deepl = ENGINE_CLASSES["deepl"].info
    assert estimate_cost(deepl, 1_000_000) == 25.0
    assert estimate_cost(ENGINE_CLASSES["google_free"].info, 1_000_000) == 0.0


# ----------------------------------------------------------------------
# EN : Key storage / FR : Rangement des clés / TR : Anahtarların saklanması
# ----------------------------------------------------------------------
def test_keys_in_system_keyring(tmp_path: Path, memory_keyring) -> None:
    """EN : keys go to the keyring.
    FR : les clés vont dans le trousseau, jamais dans un fichier.
    TR : anahtarlar anahtarlığa gidiyor.
    """
    store = KeyStore(tmp_path)
    assert store.secure
    store.set("deepl", " ma-cle ")
    assert store.get("deepl") == "ma-cle"
    assert memory_keyring.passwords == {("RuneCast", "deepl"): "ma-cle"}
    assert not list(tmp_path.iterdir())
    store.set("deepl", "")
    assert store.get("deepl") == "" and memory_keyring.passwords == {}


def test_keys_in_portable_mode(tmp_path: Path, memory_keyring) -> None:
    """EN : portable mode: keys in the portable folder, readable by you only.

    FR : mode portable : clés dans le dossier portable, lisibles par toi seul.

    TR : taşınabilir mod: anahtarlar taşınabilir klasörde, yalnızca senin okuyabileceğin
         şekilde.
    """
    store = KeyStore(tmp_path, portable=True)
    assert not store.secure
    store.set("google_cloud", "g")
    assert KeyStore(tmp_path, portable=True).get("google_cloud") == "g"
    assert memory_keyring.passwords == {}
    if os.name != "nt":
        assert (tmp_path / "cles.json").stat().st_mode & 0o777 == 0o600


def test_keys_without_system_keyring(tmp_path: Path, monkeypatch) -> None:
    """EN : no keyring: fallback file.
    FR : pas de trousseau sur ce système : fichier de repli.
    TR : anahtarlık yok: yedek dosya.
    """
    from runecast.core import secrets

    monkeypatch.setattr(secrets, "_system_keyring", lambda: None)
    store = KeyStore(tmp_path)
    assert not store.secure
    store.set("microsoft", "m")
    assert store.get("microsoft") == "m"
    store.set("microsoft", "")
    assert json.loads((tmp_path / "cles.json").read_text(encoding="utf-8")) == {}
