# Changelog / Journal des versions / Sürüm günlüğü

## Numbering rule / Règle de numérotation / Numaralandırma kuralı

Decided on 18 October 2026 / Décidée le 18 octobre 2026 / 18 Ekim 2026'da kararlaştırıldı:

| Number / Chiffre / Sayı | Who changes it / Qui le change / Kim değiştirir | Example / Exemple / Örnek |
|---|---|---|
| The first two ("0.1") / Les deux premiers (« 0.1 ») / İlk ikisi ("0.1") | **Only the author, HARPUTOGLU David** / **Uniquement l'auteur, HARPUTOGLU David** / **Yalnızca yazar, HARPUTOGLU David** | 0.1 → 0.2, 1.0… |
| The last one / Le dernier / Sonuncusu | With each validated step or fix / À chaque étape validée ou correctif / Her onaylanan adımda veya düzeltmede | 0.1.0 → 0.1.1 → 0.1.2… |

> **EN — Correction of 18 October 2026:** steps 5 to 8 had been numbered 0.2.0 to 0.2.3 by mistake (Claude had changed the middle number himself). They are renumbered 0.1.2 to 0.1.5 below. The commit messages of these steps keep the old number.
> **FR — Correction du 18 octobre 2026 :** les étapes 5 à 8 avaient été numérotées 0.2.0 à 0.2.3 par erreur (Claude avait changé lui-même le chiffre du milieu). Elles sont renumérotées 0.1.2 à 0.1.5 ci-dessous. Les messages de commit de ces étapes gardent l'ancien numéro.
> **TR — 18 Ekim 2026 düzeltmesi:** 5-8. adımlar yanlışlıkla 0.2.0 ile 0.2.3 arasında numaralandırılmıştı (Claude ortadaki sayıyı kendisi değiştirmişti). Aşağıda 0.1.2 ile 0.1.5 arasında yeniden numaralandırıldılar. Bu adımların commit iletileri eski numarayı korur.

Each entry: English, then French, then Turkish (decision of 16 December 2026) / Chaque entrée : anglais, puis français, puis turc (décision du 16 décembre 2026) / Her giriş: İngilizce, sonra Fransızca, sonra Türkçe (16 Aralık 2026 kararı).

## 0.1.19 (fix / correctif / düzeltme)

- EN: Every code comment, docstring and license header is now written in English, then French, then Turkish (author's decision of 16 December 2026). A new test (`tests/test_comments.py`) refuses any comment that does not follow this order.
  FR : Chaque commentaire du code, docstring et en-tête de licence est désormais écrit en anglais, puis en français, puis en turc (décision de l'auteur du 16 décembre 2026). Un nouveau test (`tests/test_comments.py`) refuse tout commentaire qui ne suit pas cet ordre.
  TR: Kodun her yorumu, docstring'i ve lisans başlığı artık önce İngilizce, sonra Fransızca, sonra Türkçe yazılıyor (yazarın 16 Aralık 2026 kararı). Yeni bir test (`tests/test_comments.py`) bu sırayı izlemeyen her yorumu reddeder.
- EN: Tracking documents in three languages: development plan (`docs/PLAN-V1.md`), step tracking (`docs/SUIVI-ETAPES.md`) and this changelog.
  FR : Documents de suivi en trois langues : plan de développement (`docs/PLAN-V1.md`), suivi des étapes (`docs/SUIVI-ETAPES.md`) et ce journal des versions.
  TR: Üç dilde takip belgeleri: geliştirme planı (`docs/PLAN-V1.md`), adımların takibi (`docs/SUIVI-ETAPES.md`) ve bu sürüm günlüğü.
- EN: Public texts in English, French, then Turkish: package description, `runecast --help`, Linux menu entry (English by default, with French and Turkish), Git configuration files.
  FR : Textes publics en anglais, français, puis turc : description du paquet, `runecast --help`, entrée du menu Linux (anglais par défaut, avec français et turc), fichiers de configuration Git.
  TR: Herkese açık metinler İngilizce, Fransızca, sonra Türkçe: paket açıklaması, `runecast --help`, Linux menü girişi (varsayılan İngilizce, Fransızca ve Türkçe ile), Git yapılandırma dosyaları.
- EN: Fix: a background job now frees the memory waiting to be freed before it starts, so that a closed window is never destroyed from the job's thread (risk of a crash on Windows, revealed by the automatic tests). The tests also clean up their windows after each test.
  FR : Correctif : un travail en arrière-plan libère désormais la mémoire en attente avant de démarrer, pour qu'une fenêtre fermée ne soit jamais détruite depuis le fil du travail (risque de plantage sous Windows, révélé par les tests automatiques). Les tests nettoient aussi leurs fenêtres après chaque test.
  TR: Düzeltme: bir arka plan işi artık başlamadan önce bekleyen belleği boşaltıyor; böylece kapatılmış bir pencere asla işin iş parçacığından yok edilmiyor (otomatik testlerin ortaya çıkardığı Windows'ta çökme riski). Testler de her testten sonra pencerelerini temizliyor.

## 0.1.18 (test build / version de test / deneme sürümü)

- EN: Test build ("dev"), brought forward at the author's request (16 December 2026). On every push, GitHub builds a Windows installer (`RuneCast-…-Setup.exe`, no administrator rights), a `.deb` (Ubuntu, Mint, Debian, Kali) and a `.rpm` (Fedora), installs each one on clean systems (Windows, Ubuntu 22.04 and 24.04, Debian 13, Fedora 44), starts RuneCast, installs the next build over it, uninstalls it, then publishes the files in Releases as the "dev" pre-release. Updating = installing the new file over the old one; settings are kept. Steps 35 to 42 will finish this work (portable version, AppImage, signatures, update repositories).
  FR : Version de test (« dev »), avancée à la demande de l'auteur (16 décembre 2026). À chaque envoi, GitHub fabrique un installateur Windows (`RuneCast-…-Setup.exe`, sans droits administrateur), un `.deb` (Ubuntu, Mint, Debian, Kali) et un `.rpm` (Fedora), installe chacun sur des systèmes neufs (Windows, Ubuntu 22.04 et 24.04, Debian 13, Fedora 44), démarre RuneCast, installe la version suivante par-dessus, le désinstalle, puis publie les fichiers dans Releases sous la pré-version « dev ». Mettre à jour = installer le nouveau fichier par-dessus l'ancien ; les réglages sont conservés. Les étapes 35 à 42 termineront ce travail (version portable, AppImage, signatures, dépôts de mise à jour).
  TR: Yazarın isteği üzerine öne alınan deneme sürümü ("dev") (16 Aralık 2026). Her gönderimde GitHub bir Windows kurulum programı (`RuneCast-…-Setup.exe`, yönetici hakları gerekmez), bir `.deb` (Ubuntu, Mint, Debian, Kali) ve bir `.rpm` (Fedora) üretir, her birini temiz sistemlere kurar (Windows, Ubuntu 22.04 ve 24.04, Debian 13, Fedora 44), RuneCast'i başlatır, bir sonraki sürümü üzerine kurar, kaldırır ve ardından dosyaları Releases bölümünde "dev" ön sürümü olarak yayımlar. Güncellemek = yeni dosyayı eskisinin üzerine kurmak; ayarlar korunur. 35-42. adımlar bu çalışmayı tamamlayacak (taşınabilir sürüm, AppImage, imzalar, güncelleme depoları).
- EN: The displayed version shows the test build number, for example "0.1.18 (dev 12)", and "runecast --version" gives its commit.
  FR : La version affichée indique le numéro de la version de test, par exemple « 0.1.18 (dev 12) », et « runecast --version » donne son commit.
  TR: Görüntülenen sürüm, deneme sürümünün numarasını gösterir, örneğin "0.1.18 (dev 12)"; "runecast --version" ise commit'ini verir.
- EN: Hidden start-up test `runecast --smoke-test [FILE]`: checks the local translation libraries, internet certificates, keyring, fonts, icons, translations and the window, in a temporary folder.
  FR : Test de démarrage caché `runecast --smoke-test [FICHIER]` : vérifie les bibliothèques de traduction locale, les certificats internet, le trousseau, les polices, les icônes, les traductions et la fenêtre, dans un dossier temporaire.
  TR: Gizli başlatma testi `runecast --smoke-test [DOSYA]`: yerel çeviri kitaplıklarını, internet sertifikalarını, anahtarlığı, yazı tiplerini, simgeleri, çevirileri ve pencereyi geçici bir klasörde denetler.
- EN: Linux packages: dependencies limited to the 64-bit system libraries (no needless 32-bit packages) and xz compression (about 100 MB instead of 125 MB).
  FR : Paquets Linux : dépendances limitées aux bibliothèques 64 bits du système (plus de paquets 32 bits inutiles) et compression xz (environ 100 Mo au lieu de 125 Mo).
  TR: Linux paketleri: bağımlılıklar sistemin 64 bit kitaplıklarıyla sınırlandı (gereksiz 32 bit paket yok) ve xz sıkıştırması (125 MB yerine yaklaşık 100 MB).
- EN: README in English first, then French, then Turkish.
  FR : README en anglais d'abord, puis en français, puis en turc.
  TR: README önce İngilizce, sonra Fransızca, sonra Türkçe.

## 0.1.17 (step 19 / étape 19 / 19. adım)

- EN: First-launch wizard: it opens by itself when RuneCast starts on a blank profile (no settings file), and stays available in Help → First-launch wizard…
  FR : Assistant de premier lancement : il s'ouvre tout seul quand RuneCast démarre sur un profil vierge (aucun fichier de réglages), et reste disponible dans Aide → Assistant de premier lancement…
  TR: İlk açılış sihirbazı: RuneCast boş bir profille (ayarlar dosyası yok) başladığında kendiliğinden açılır ve Yardım → İlk açılış sihirbazı… menüsünden her zaman erişilebilir.
- EN: Five pages: interface language and theme (applied at once, to see the result), online or 100 % local translation, advised local model for the chosen language (Argos, or NLLB-200 after accepting its license) with immediate, cancellable download, then summary. The summary warns when local mode is chosen without an installed model.
  FR : Cinq pages : langue de l'interface et thème (appliqués aussitôt, pour voir le résultat), traduction en ligne ou 100 % locale, modèle local conseillé pour la langue choisie (Argos, ou NLLB-200 après acceptation de sa licence) avec téléchargement immédiat et annulable, puis résumé. Le résumé prévient si le mode local est choisi sans modèle installé.
  TR: Beş sayfa: arayüz dili ve tema (sonucu görmek için hemen uygulanır), çevrim içi veya %100 yerel çeviri, seçilen dil için önerilen yerel model (Argos veya lisansı kabul edildikten sonra NLLB-200), hemen başlayan ve iptal edilebilen indirmeyle, ardından özet. Yerel mod kurulu model olmadan seçilirse özet uyarır.
- EN: No wizard when the custom data folder is missing (unplugged drive): this is not a real first launch.
  FR : Pas d'assistant quand le dossier de données personnalisé est introuvable (disque débranché) : ce n'est pas un vrai premier lancement.
  TR: Özel veri klasörü bulunamadığında (çıkarılmış disk) sihirbaz açılmaz: bu gerçek bir ilk açılış değildir.
- EN: Fix: RuneCast's style is no longer reinstalled at every theme change (only the palette and the stylesheet). Reinstalling rebuilt the open windows and crashed the wizard.
  FR : Correction : le style de RuneCast n'est plus réinstallé à chaque changement de thème (seulement la palette et la feuille de style). La réinstallation reconstruisait les fenêtres ouvertes et faisait planter l'assistant.
  TR: Düzeltme: RuneCast'in stili artık her tema değişikliğinde yeniden kurulmuyor (yalnızca palet ve stil sayfası). Yeniden kurulum açık pencereleri yeniden oluşturuyor ve sihirbazı çökertiyordu.

## 0.1.16 (fix / correctif / düzeltme)

- EN: Yandex free: new entrance, Yandex Browser's translation service: no key, no session, several sentences per request. Method documented by the free project OverTranslate (MIT license), measured on 30 October 2026. The old widget method (LocoAI), which answered "429 limited", is still tried second; the first one answering is kept.
  FR : Yandex gratuit : nouvelle porte d'entrée, le service de traduction du navigateur Yandex (celui de Yandex Browser) : pas de clé, pas de session, plusieurs phrases par demande. Méthode documentée par le projet libre OverTranslate (licence MIT), mesurée le 30 octobre 2026. L'ancienne méthode du widget (LocoAI), qui répondait « 429 limited », reste essayée en second ; la première qui répond est retenue.
  TR: Ücretsiz Yandex: yeni giriş, Yandex Browser'ın çeviri hizmeti: anahtar yok, oturum yok, istek başına birkaç cümle. Ücretsiz OverTranslate projesinin (MIT lisansı) belgelediği yöntem, 30 Ekim 2026'da ölçüldü. "429 sınırlandı" yanıtı veren eski parçacık yöntemi (LocoAI) ikinci olarak denenmeye devam ediyor; ilk yanıt veren tutulur.
- EN: Yandex writes Simplified Chinese only: Traditional Chinese is left to the next engine.
  FR : Yandex n'écrit que le chinois simplifié : le chinois traditionnel est laissé au moteur suivant.
  TR: Yandex yalnızca Basitleştirilmiş Çince yazar: Geleneksel Çince bir sonraki motora bırakılır.

## 0.1.15 (step 18 / étape 18 / 18. adım)

- EN: Per-game glossaries, one file per glossary in the settings folder, with a format number. They will be linked to game profiles in steps 21 and 28.
  FR : Glossaires par jeu (`core/glossary.py`), un fichier par glossaire dans le dossier des réglages (`glossaires`), avec numéro de format. Ils seront reliés aux profils de jeux aux étapes 21 et 28.
  TR: Oyun başına sözlükler, ayarlar klasöründe sözlük başına bir dosya, bir biçim numarasıyla. 21. ve 28. adımlarda oyun profillerine bağlanacaklar.
- EN: Forced application: each imposed term is protected like a tag before being sent to the engine (which never sees it), then replaced by its imposed translation. Whole words, longest first, case ignored unless asked, tags and variables never touched. Lines with an imposed term skip the cache.
  FR : Application forcée : chaque terme imposé est protégé comme une balise avant l'envoi au moteur (qui ne le voit jamais), puis remplacé par sa traduction imposée. Mots entiers (« Ann » ne touche pas « Anna »), les plus longs d'abord, majuscules ignorées sauf si demandé, balises et variables jamais touchées. Les lignes avec un terme imposé ne passent pas par le cache.
  TR: Zorunlu uygulama: dayatılan her terim, motora gönderilmeden önce bir etiket gibi korunur (motor onu asla görmez), sonra dayatılan çevirisiyle değiştirilir. Tam kelimeler, en uzunu önce, istenmedikçe büyük/küçük harf ayrımı yok, etiketlere ve değişkenlere asla dokunulmaz. Dayatılan terim içeren replikler önbelleği atlar.
- EN: Control report: each line is checked; a missing imposed term marks it "to check".
  FR : Rapport de contrôle : chaque ligne est vérifiée ; un terme imposé absent la marque « à vérifier ».
  TR: Denetim raporu: her replik denetlenir; eksik bir dayatılan terim onu "kontrol edilecek" olarak işaretler.
- EN: Tools → Glossaries…: create, rename, delete; editable table; CSV import and export (Excel and LibreOffice compatible); "Translate and check" with report.
  FR : Outils → Glossaires… : créer, renommer, supprimer ; tableau modifiable (terme, traduction imposée, note, respecter la casse) ; import et export CSV (virgule ou point-virgule, compatible Excel et LibreOffice) ; « Traduire et contrôler » avec rapport.
  TR: Araçlar → Sözlükler…: oluşturma, yeniden adlandırma, silme; düzenlenebilir tablo; CSV içe ve dışa aktarma (Excel ve LibreOffice uyumlu); raporlu "Çevir ve denetle".
- EN: New "Tools" menu.
  FR : Nouveau menu « Outils ».
  TR: Yeni "Araçlar" menüsü.

## 0.1.14 (step 17 / étape 17 / 17. adım)

- EN: Translation chain: tag protection, cache, checked online engines in order, then Argos models, then NLLB-200. A line losing a tag is marked "to check" and does not enter the cache.
  FR : Chaîne de traduction (`engines/chain.py`) : protection des balises, cache, moteurs en ligne cochés dans l'ordre, puis modèles Argos, puis NLLB-200. Une ligne qui perd une balise est marquée « à vérifier » et n'entre pas dans le cache.
  TR: Çeviri zinciri: etiket koruması, önbellek, işaretli çevrim içi motorlar sırayla, sonra Argos modelleri, sonra NLLB-200. Bir etiketini kaybeden replik "kontrol edilecek" olarak işaretlenir ve önbelleğe girmez.
- EN: Automatic fallback: an engine that stops answering is set aside for the rest of the job and the next one takes over. Work goes in chunks of 20 lines: a Wi-Fi cut mid-translation loses no line.
  FR : Repli automatique : un moteur qui ne répond plus (internet coupé, limite atteinte, clé refusée, service en panne) est mis de côté pour la suite du travail et le suivant prend le relais. Le travail avance par paquets de 20 lignes : un Wi-Fi coupé en pleine traduction ne fait perdre aucune ligne.
  TR: Otomatik yedeğe geçiş: yanıt vermeyi bırakan bir motor işin geri kalanı için kenara alınır ve bir sonraki devralır. Çalışma 20 replikli parçalar halinde ilerler: çeviri ortasında Wi-Fi kesilmesi hiçbir replik kaybettirmez.
- EN: 100 % local mode: online engines are not even created, and a lock blocks any connection to a translation service (updates and model downloads remain possible).
  FR : Mode 100 % local : les moteurs en ligne ne sont même pas créés, et un verrou bloque toute connexion vers un service de traduction (les mises à jour et le téléchargement des modèles restent possibles).
  TR: %100 yerel mod: çevrim içi motorlar oluşturulmaz bile ve bir kilit, bir çeviri hizmetine her türlü bağlantıyı engeller (güncellemeler ve model indirmeleri mümkün kalır).
- EN: Settings → Translation: mode choice, order really used, and chain test (one sentence per line) showing each line's engine and the hand-overs.
  FR : Paramètres → Traduction : choix du mode, ordre réellement utilisé, et essai de la chaîne (une phrase par ligne) montrant le moteur de chaque ligne et les relais.
  TR: Ayarlar → Çeviri: mod seçimi, gerçekten kullanılan sıra ve her repliğin motorunu ve devirleri gösteren zincir denemesi (satır başına bir cümle).

## 0.1.13 (step 16 / étape 16 / 16. adım)

- EN: Online translation engines, all with the same contract as the local engine: Yandex free (LocoAI's widget method, unofficial), Yandex Cloud (official key, goes before the free one), Google free (unofficial), DeepL (Free ":fx" or Pro key), Google Cloud, Microsoft Translator and LibreTranslate (server of your choice).
  FR : Moteurs de traduction en ligne, tous avec le même contrat que le moteur local : Yandex gratuit (méthode du widget de LocoAI, non officielle), Yandex Cloud (clé officielle, passe avant le gratuit), Google gratuit (non officiel), DeepL (clé Free « :fx » ou Pro), Google Cloud, Microsoft Translator et LibreTranslate (serveur au choix).
  TR: Hepsi yerel motorla aynı sözleşmeye sahip çevrim içi çeviri motorları: ücretsiz Yandex (LocoAI'nin parçacık yöntemi, resmî değil), Yandex Cloud (resmî anahtar, ücretsiz olandan önce gelir), ücretsiz Google (resmî değil), DeepL (Free ":fx" veya Pro anahtarı), Google Cloud, Microsoft Translator ve LibreTranslate (seçtiğin sunucu).
- EN: Every failure becomes a clear reason (no internet, key refused, limit reached, service down), ready for step 17's automatic fallback. Texts sent in batches respecting each service's limits.
  FR : Chaque panne devient une raison claire (pas d'internet, clé refusée, limite atteinte, service en panne), prête pour le repli automatique de l'étape 17. Textes envoyés par lots qui respectent les limites de chaque service.
  TR: Her başarısızlık, 17. adımın otomatik yedeğe geçişine hazır açık bir nedene dönüşür (internet yok, anahtar reddedildi, sınıra ulaşıldı, hizmet çöktü). Metinler her hizmetin sınırlarına uyan gruplar halinde gönderilir.
- EN: Settings → Online engines: engines to check and adjustable order, key and settings for each engine, indicative price and estimate for an average game, warning for unofficial accesses, "Test" button.
  FR : Paramètres → Moteurs en ligne : moteurs à cocher et ordre réglable (« Monter », « Descendre »), clé et réglages de chaque moteur, prix indicatif et estimation pour un jeu moyen, avertissement pour les accès non officiels, bouton « Tester ».
  TR: Ayarlar → Çevrim içi motorlar: işaretlenecek motorlar ve ayarlanabilir sıra, her motor için anahtar ve ayarlar, yaklaşık fiyat ve ortalama bir oyun için tahmin, resmî olmayan erişimler için uyarı, "Dene" düğmesi.
- EN: Keys stored in the system's secure keyring, never in the settings; in portable mode, in the portable folder (with a warning).
  FR : Clés rangées dans le trousseau sécurisé du système (Gestionnaire d'identification Windows, GNOME Trousseau ou KWallet), jamais dans les réglages ; en mode portable, dans le dossier portable (avec un avertissement).
  TR: Anahtarlar asla ayarlarda değil, sistemin güvenli anahtarlığında saklanır; taşınabilir modda taşınabilir klasörde (bir uyarıyla).
- EN: Real test by GitHub: Google free works and keeps tags and variables; Yandex free answers "limit reached" from GitHub's servers (to be tried from a personal connection).
  FR : Essai réel par GitHub : Google gratuit fonctionne et garde balises et variables ; Yandex gratuit répond « limite atteinte » depuis les serveurs de GitHub (à essayer depuis une connexion personnelle).
  TR: GitHub tarafından gerçek deneme: ücretsiz Google çalışıyor ve etiketleri ve değişkenleri koruyor; ücretsiz Yandex GitHub sunucularından "sınıra ulaşıldı" yanıtı veriyor (kişisel bir bağlantıdan denenmeli).
- EN: New dependency: keyring (MIT), with its small libraries (all GPLv3-compatible).
  FR : Nouvelle dépendance : keyring (MIT), avec ses petites bibliothèques (jaraco, more-itertools, jeepney, SecretStorage, cryptography ; toutes compatibles GPLv3).
  TR: Yeni bağımlılık: keyring (MIT), küçük kitaplıklarıyla birlikte (hepsi GPLv3 uyumlu).

## 0.1.12 (step 15 / étape 15 / 15. adım)

- EN: NLLB-200 extended model (Meta, "distilled 600M", CTranslate2 int8, about 600 MB): direct local translation between 38 offered languages, including Kazakh, Uzbek, Turkmen, Tatar and Uyghur, which Argos models do not cover.
  FR : Modèle étendu NLLB-200 (Meta, version « distillée 600M », format CTranslate2 int8, environ 600 Mo) : traduction locale directe entre 38 langues proposées, dont le kazakh, l'ouzbek, le turkmène, le tatar et l'ouïghour, que les modèles Argos ne couvrent pas.
  TR: NLLB-200 genişletilmiş model (Meta, "distilled 600M", CTranslate2 int8, yaklaşık 600 MB): Argos modellerinin kapsamadığı Kazakça, Özbekçe, Türkmence, Tatarca ve Uygurca dahil sunulan 38 dil arasında doğrudan yerel çeviri.
- EN: Downloaded only after its license (CC-BY-NC 4.0, non-commercial use) is accepted in a dedicated window; the acceptance date is recorded.
  FR : Téléchargé seulement après acceptation de sa licence (CC-BY-NC 4.0, usage non commercial) dans une fenêtre dédiée ; la date d'acceptation est enregistrée.
  TR: Yalnızca lisansı (CC-BY-NC 4.0, ticari olmayan kullanım) özel bir pencerede kabul edildikten sonra indirilir; kabul tarihi kaydedilir.
- EN: Files pinned to one precise revision of the Hugging Face repository, each checked by its SHA-256 fingerprint; complete-or-nothing installation.
  FR : Fichiers figés sur une révision précise du dépôt Hugging Face, chacun vérifié par son empreinte SHA-256 ; installation complète ou rien.
  TR: Dosyalar Hugging Face deposunun belirli bir sürümüne sabitlenmiştir, her biri SHA-256 parmak iziyle denetlenir; ya hep ya hiç kurulum.
- EN: Really checked by GitHub (see the sentences above).
  FR : Vérifié pour de vrai par GitHub : « Hello, how are you today? » → « Сәлем, бүгін қалайсыз? » (kazakh), « Salom, bugun qandaysan? » (ouzbek), « Salam, bu gün nähili? » (turkmène), « Сәлам, син бүген ничек? » (tatar), « ئەسسالامۇ ئەلەيكۇم، بۈگۈن قانداق؟ » (ouïghour).
  TR: GitHub tarafından gerçekten denetlendi (yukarıdaki cümlelere bakın).
- EN: "Try" uses NLLB-200 when no Argos model covers the language pair.
  FR : « Essayer » utilise NLLB-200 quand aucun modèle Argos ne couvre la paire de langues.
  TR: Hiçbir Argos modeli dil çiftini kapsamadığında "Dene" NLLB-200'ü kullanır.

## 0.1.11 (step 14 / étape 14 / 14. adım)

- EN: Local translation benchmark: `runecast --benchmark [from to]` measures speed and memory for each core count and search width, checks that memory stays stable, recommends the best settings and saves a report in the log folder.
  FR : Banc d'essai de la traduction locale : `runecast --benchmark [de vers]` mesure, sur le PC, la vitesse (phrases par seconde) et la mémoire pour chaque nombre de cœurs et chaque largeur de recherche (rapide, équilibrée, précise), vérifie que la mémoire reste stable, conseille les meilleurs réglages et enregistre un rapport dans le dossier du journal.
  TR: Yerel çeviri hız testi: `runecast --benchmark [kaynak hedef]` her çekirdek sayısı ve arama genişliği için hızı ve belleği ölçer, belleğin sabit kaldığını denetler, en iyi ayarları önerir ve günlük klasörüne bir rapor kaydeder.
- EN: Settings → Translation models → Performance: cores used and fast/balanced/accurate translation; "Measure the speed…" button selecting the recommended settings.
  FR : Paramètres → Modèles de traduction → Performance : cœurs utilisés (automatique ou au choix) et traduction rapide, équilibrée ou précise ; bouton « Mesurer la vitesse… » qui choisit les réglages conseillés.
  TR: Ayarlar → Çeviri modelleri → Performans: kullanılan çekirdekler ve hızlı/dengeli/doğru çeviri; önerilen ayarları seçen "Hızı ölç…" düğmesi.
- EN: Real measures on GitHub's machine (2 cores): 53 sentences per second English → French, under 400 MB of memory, stable. Default settings confirmed: balanced, automatic cores.
  FR : Mesures réelles sur la machine de GitHub (2 cœurs) : 53 phrases par seconde en anglais → français, moins de 400 Mo de mémoire, stable. Réglages par défaut confirmés : équilibrée, cœurs automatiques.
  TR: GitHub'ın makinesinde (2 çekirdek) gerçek ölçümler: İngilizce → Fransızca saniyede 53 cümle, 400 MB'nin altında bellek, sabit. Varsayılan ayarlar doğrulandı: dengeli, otomatik çekirdekler.
- EN: New dependency: psutil (BSD), to measure memory and count cores.
  FR : Nouvelle dépendance : psutil (BSD), pour mesurer la mémoire et compter les cœurs.
  TR: Yeni bağımlılık: belleği ölçmek ve çekirdekleri saymak için psutil (BSD).

## 0.1.10 (step 13 / étape 13 / 13. adım)

- EN: Local translation engine: Argos Translate's free models run on the PC, without internet and without GPU, thanks to CTranslate2 (compact "int8" format) and SentencePiece. When there is no direct model, RuneCast goes through English. At most two models in memory, to stay light on 8 GB.
  FR : Moteur de traduction locale : les modèles libres d'Argos Translate tournent sur le PC, sans internet et sans GPU, grâce à CTranslate2 (format compact « int8 ») et SentencePiece. S'il n'y a pas de modèle direct, RuneCast passe par l'anglais (Français → English → Türkçe). Au plus deux modèles en mémoire, pour rester léger sur 8 Go.
  TR: Yerel çeviri motoru: Argos Translate'in ücretsiz modelleri, CTranslate2 (sıkı "int8" biçimi) ve SentencePiece sayesinde bilgisayarda, internetsiz ve GPU'suz çalışır. Doğrudan model yoksa RuneCast İngilizce üzerinden geçer. 8 GB'ta hafif kalmak için bellekte en fazla iki model.
- EN: Common engine contract (`engines/base.py`): the online engines of step 16 will follow the same one.
  FR : Contrat commun des moteurs (`engines/base.py`) : les moteurs en ligne de l'étape 16 suivront le même.
  TR: Ortak motor sözleşmesi (`engines/base.py`): 16. adımın çevrim içi motorları da aynısına uyacak.
- EN: Catalogue of 85 models, each with its size and SHA-256 fingerprint. These fingerprints were measured by GitHub, which downloaded each model and made it translate a sentence with RuneCast's engine (new "Models" automatic check, re-run when the catalogue or the engine changes).
  FR : Catalogue de 85 modèles (`resources/models/argos-catalog.json`), chacun avec sa taille et son empreinte SHA-256. Ces empreintes ont été mesurées par GitHub, qui a téléchargé chaque modèle et lui a fait traduire une phrase avec le moteur de RuneCast (nouveau test automatique « Modèles », relancé quand le catalogue ou le moteur change).
  TR: Her biri boyutu ve SHA-256 parmak iziyle 85 modellik katalog. Bu parmak izleri, her modeli indirip RuneCast'in motoruyla bir cümle çevirten GitHub tarafından ölçüldü (yeni "Models" otomatik denetimi; katalog veya motor değiştiğinde yeniden çalışır).
- EN: Settings → Translation models: search by language, download with progress bar, cancel and resume, fingerprint check, safe installation, deletion, offline pack, and "Try" to translate a sentence.
  FR : Paramètres → Modèles de traduction : recherche par langue (noms écrits dans chaque langue), téléchargement avec barre de progression, annulation et reprise après coupure, vérification de l'empreinte, installation sûre (archive vérifiée, ancien modèle remplacé seulement si tout réussit), suppression, pack hors-ligne (« Télécharger pour un autre PC… » puis « Importer des fichiers… »), et « Essayer » pour traduire une phrase.
  TR: Ayarlar → Çeviri modelleri: dile göre arama, ilerleme çubuklu indirme, iptal ve kaldığı yerden devam, parmak izi denetimi, güvenli kurulum, silme, çevrim dışı paket ve bir cümle çevirmek için "Dene".
- EN: Known limit: 15 Argos models use another text splitter ("BPE"). Reading them would need 5 more libraries: they are not offered for now (the online engines of step 16 cover these languages).
  FR : Limite connue : 15 modèles Argos utilisent un autre découpeur de texte (« BPE » : tchèque, danois, hongrois, indonésien, lituanien, polonais, et espagnol, finnois, roumain, ukrainien vers l'anglais). Les lire demanderait 5 bibliothèques de plus : ils ne sont pas proposés pour l'instant (les moteurs en ligne de l'étape 16 couvrent ces langues).
  TR: Bilinen sınır: 15 Argos modeli başka bir metin bölücü ("BPE") kullanıyor. Onları okumak 5 kitaplık daha gerektirirdi: şimdilik sunulmuyorlar (16. adımın çevrim içi motorları bu dilleri kapsıyor).
- EN: New dependencies: ctranslate2 (MIT, with numpy and PyYAML), sentencepiece (Apache 2.0), httpx (BSD).
  FR : Nouvelles dépendances : ctranslate2 (MIT, avec numpy et PyYAML), sentencepiece (Apache 2.0), httpx (BSD).
  TR: Yeni bağımlılıklar: ctranslate2 (MIT, numpy ve PyYAML ile), sentencepiece (Apache 2.0), httpx (BSD).

## 0.1.9 (step 12 / étape 12 / 12. adım)

- EN: Translation cache (SQLite base `translations.sqlite3` in the data folder): an identical sentence is never translated again, and each sentence is sent only once to the engine even when it repeats. The log says how many sentences came from the cache.
  FR : Cache des traductions (base SQLite `translations.sqlite3` dans le dossier des données) : une phrase identique n'est jamais retraduite, et chaque phrase n'est envoyée qu'une fois au moteur même si elle se répète. Le journal indique combien de phrases viennent du cache.
  TR: Çeviri önbelleği (veri klasöründeki `translations.sqlite3` SQLite veritabanı): aynı cümle asla yeniden çevrilmez ve her cümle, tekrarlansa bile motora yalnızca bir kez gönderilir. Günlük kaç cümlenin önbellekten geldiğini söyler.
- EN: Translation history: date, game, engine, languages, and origin (engine, cache or manual fix).
  FR : Historique des traductions : date, jeu, moteur, langues, et origine (moteur, cache ou correction à la main).
  TR: Çeviri geçmişi: tarih, oyun, motor, diller ve kaynak (motor, önbellek veya elle düzeltme).
- EN: Protected base: version number for future conversions, damaged file set aside (never deleted), simultaneous use possible.
  FR : Base protégée : numéro de version pour les futures conversions, fichier abîmé mis de côté (jamais effacé), utilisation simultanée possible.
  TR: Korunan veritabanı: gelecekteki dönüştürmeler için sürüm numarası, bozuk dosya kenara alınır (asla silinmez), eşzamanlı kullanım mümkün.
- EN: Settings → Translation cache: number of sentences, history lines, size; buttons to empty the cache or the history (after confirmation).
  FR : Paramètres → Cache des traductions : nombre de phrases, lignes d'historique, taille ; boutons pour vider le cache ou l'historique (après confirmation).
  TR: Ayarlar → Çeviri önbelleği: cümle sayısı, geçmiş satırları, boyut; önbelleği veya geçmişi (onaydan sonra) boşaltma düğmeleri.
- EN: Fix: file sizes ("RuneCast folders" window) are now shown in the chosen language ("11.8 MB" in English) instead of always in French.
  FR : Correctif : les tailles de fichiers (fenêtre « Dossiers de RuneCast ») s'affichent maintenant dans la langue choisie (« 11.8 MB » en anglais) au lieu de toujours en français.
  TR: Düzeltme: dosya boyutları ("RuneCast klasörleri" penceresi) artık her zaman Fransızca değil, seçilen dilde gösteriliyor (İngilizcede "11.8 MB").

## 0.1.8 (step 11 / étape 11 / 11. adım)

- EN: Tag and variable protection before translation (`core/protect.py`): Ren'Py tags, variables, escapes, Python formats, line breaks and leading/trailing spaces. Each item is replaced by a numbered marker ([0], [1]… or <x id="0"/> for HTML engines), then put back.
  FR : Protection des balises et des variables avant traduction (`core/protect.py`) : balises Ren'Py ({b}, {color=…}, {w}, {a=…}, {rb}/{rt}…), variables ([player], [mc!t], [items[0]]…), échappements ({{, [[, %%, \n…), formats Python (%s, %(nom)s, {0}…), retours à la ligne et espaces de début et de fin. Chaque élément est remplacé par un repère numéroté ([0], [1]… ou <x id="0"/> pour les moteurs HTML), puis remis à sa place.
  TR: Çeviriden önce etiket ve değişken koruması (`core/protect.py`): Ren'Py etiketleri, değişkenler, kaçışlar, Python biçimleri, satır sonları ve baştaki/sondaki boşluklar. Her öğe numaralı bir işaretçiyle değiştirilir ([0], [1]… veya HTML motorları için <x id="0"/>), sonra geri konur.
- EN: Check after translation: lost, duplicated or made-up marker, tags out of order, "[" or "{" added by the engine, empty translation. A failing line is marked "to check" instead of being written into the game.
  FR : Contrôle après traduction : repère perdu, en double ou inventé, balises dans le désordre, « [ » ou « { » ajouté par le moteur, traduction vide. Une ligne qui échoue est marquée « à vérifier » au lieu d'être écrite dans le jeu.
  TR: Çeviriden sonra denetim: kaybolan, yinelenen veya uydurulan işaretçi, sırası bozuk etiketler, motorun eklediği "[" veya "{", boş çeviri. Başarısız bir replik oyuna yazılmak yerine "kontrol edilecek" olarak işaretlenir.
- EN: About 190 test cases taken from real Ren'Py games, and a command-line demonstration: `runecast --protect "text"`.
  FR : Environ 190 cas de test tirés de vrais jeux Ren'Py, et démonstration en ligne de commande : `runecast --protect "texte"`.
  TR: Gerçek Ren'Py oyunlarından alınmış yaklaşık 190 test durumu ve bir komut satırı gösterimi: `runecast --protect "metin"`.

## 0.1.7 (step 10 / étape 10 / 10. adım)

- EN: "Settings" window (File → Settings…, or Ctrl+comma), with OK, Cancel and Apply buttons, and three pages:
  FR : Fenêtre « Paramètres » (Fichier → Paramètres…, ou Ctrl+virgule), avec les boutons OK, Annuler et Appliquer, et trois pages :
  TR: Tamam, İptal ve Uygula düğmeli ve üç sayfalı "Ayarlar" penceresi (Dosya → Ayarlar… veya Ctrl+virgül):
  - EN: General: interface language and theme (with access to the theme editor);
    FR : Général : langue de l'interface et thème (avec accès à l'éditeur de thèmes) ;
    TR: Genel: arayüz dili ve tema (tema düzenleyicisine erişimle);
  - EN: Window: reopen the window with the same size and position, or not;
    FR : Fenêtre : rouvrir ou non la fenêtre à la même taille et à la même place ;
    TR: Pencere: pencereyi aynı boyut ve konumla yeniden açmak ya da açmamak;
  - EN: Folders and log: folders in use, access to "RuneCast folders", detailed log (to report a problem), opening the log folder.
    FR : Dossiers et journal : dossiers utilisés, accès à « Dossiers de RuneCast », journal détaillé (pour signaler un problème), ouverture du dossier du journal.
    TR: Klasörler ve günlük: kullanılan klasörler, "RuneCast klasörleri"ne erişim, ayrıntılı günlük (sorun bildirmek için), günlük klasörünün açılması.
- EN: New menus: View → Full screen (F11); Help → Open the log folder; Help → Report a problem… (project's GitHub page).
  FR : Nouveaux menus : Affichage → Plein écran (F11) ; Aide → Ouvrir le dossier du journal ; Aide → Signaler un problème… (page GitHub du projet).
  TR: Yeni menüler: Görünüm → Tam ekran (F11); Yardım → Günlük klasörünü aç; Yardım → Sorun bildir… (projenin GitHub sayfası).
- EN: An automatic test checks that no menu entry is a dummy (specification rule).
  FR : Un test automatique vérifie qu'aucune entrée de menu n'est factice (règle du cahier des charges).
  TR: Bir otomatik test, hiçbir menü girişinin göstermelik olmadığını denetler (şartname kuralı).
- EN: Settings: two new settings (`remember_window`, `detailed_log`), with a default value; older settings files stay readable.
  FR : Réglages : deux nouveaux réglages (`remember_window`, `detailed_log`), avec une valeur par défaut ; les anciens fichiers de réglages restent lisibles.
  TR: Ayarlar: varsayılan değerli iki yeni ayar (`remember_window`, `detailed_log`); eski ayarlar dosyaları okunabilir kalır.

## 0.1.6 (step 9 / étape 9 / 9. adım)

- EN: Custom theme editor (View → Theme → Manage themes…): duplicate a theme, change its 12 colours (colour picker or #RRGGBB code), its name and the dark/light flag, with a live preview.
  FR : Éditeur de thèmes personnels (Affichage → Thème → Gérer les thèmes…) : dupliquer un thème, changer ses 12 couleurs (sélecteur de couleurs ou code #RRGGBB), son nom et le caractère sombre ou clair, avec un aperçu en direct.
  TR: Özel tema düzenleyicisi (Görünüm → Tema → Temaları yönet…): bir temayı çoğalt, 12 rengini (renk seçici veya #RRGGBB kodu), adını ve koyu/açık işaretini canlı önizlemeyle değiştir.
- EN: Readability warning: when a text becomes hard to read (contrast below 4.5:1, WCAG standard), the editor says so.
  FR : Avertissement de lisibilité : si un texte devient difficile à lire (contraste inférieur à 4,5:1, norme WCAG), l'éditeur l'indique.
  TR: Okunabilirlik uyarısı: bir metin okunması zor hale geldiğinde (WCAG standardına göre 4,5:1'in altında karşıtlık) düzenleyici bunu söyler.
- EN: Save, use, delete (after confirmation), import and export a theme (.json file). Custom themes are stored in the `themes` folder of the settings, travel with the data when it is moved, and are still there after a restart. Built-in themes are never modified.
  FR : Enregistrer, utiliser, supprimer (après confirmation), importer et exporter un thème (fichier .json). Les thèmes personnels sont rangés dans le dossier `themes` des réglages, voyagent avec les données si on les déplace, et sont toujours là après un redémarrage. Les thèmes intégrés ne sont jamais modifiés.
  TR: Bir temayı (.json dosyası) kaydet, kullan, sil (onaydan sonra), içe ve dışa aktar. Özel temalar ayarların `themes` klasöründe saklanır, veriler taşındığında onlarla birlikte gider ve yeniden başlatmadan sonra hâlâ oradadır. Yerleşik temalar asla değiştirilmez.
- EN: A damaged theme file is skipped (and logged), without being deleted and without preventing RuneCast from starting. An export never replaces an existing file without consent.
  FR : Un fichier de thème abîmé est ignoré (et noté dans le journal), sans être supprimé et sans empêcher RuneCast de démarrer. Un export ne remplace jamais un fichier existant sans accord.
  TR: Bozuk bir tema dosyası silinmeden ve RuneCast'in başlamasını engellemeden atlanır (ve günlüğe yazılır). Bir dışa aktarma, onay olmadan var olan bir dosyanın yerini asla almaz.
- EN: Fix: check boxes are now clearly visible in every theme (their outline disappeared on the Black theme).
  FR : Correctif : les cases à cocher sont maintenant bien visibles dans tous les thèmes (leur contour disparaissait sur le thème Noir).
  TR: Düzeltme: onay kutuları artık her temada açıkça görünüyor (Siyah temada kenar çizgileri kayboluyordu).

## 0.1.5 (step 8 / étape 8 / 8. adım)

- EN: 4 built-in themes: Turquoise (default), Black, Dark and Light, chosen from View → Theme. The change is immediate and remembered; the Windows title bar follows the theme (dark or light).
  FR : 4 thèmes intégrés : Turquoise (par défaut), Noir, Sombre et Clair, au choix dans Affichage → Thème. Le changement est immédiat et retenu au prochain lancement ; la barre de titre de Windows suit le thème (sombre ou claire).
  TR: 4 yerleşik tema: Turkuaz (varsayılan), Siyah, Koyu ve Açık; Görünüm → Tema menüsünden seçilir. Değişiklik anında olur ve hatırlanır; Windows başlık çubuğu temayı izler (koyu veya açık).
- EN: Themes described in JSON files (`resources/themes` folder), checked when loaded: this format will be used by the custom themes of step 9.
  FR : Thèmes décrits dans des fichiers JSON (dossier `resources/themes`), vérifiés au chargement : ce format servira aux thèmes personnels de l'étape 9.
  TR: Yüklenirken denetlenen JSON dosyalarında tanımlanan temalar (`resources/themes` klasörü): bu biçim 9. adımın özel temalarında kullanılacak.
- EN: Readability guaranteed by tests: contrast of at least 4.5 (WCAG accessibility standard) for text, links and selection, in every theme.
  FR : Lisibilité garantie par des tests : contraste d'au moins 4,5 (norme d'accessibilité WCAG) pour le texte, les liens et la sélection, dans chaque thème.
  TR: Testlerle güvence altına alınan okunabilirlik: her temada metin, bağlantılar ve seçim için en az 4,5 karşıtlık (WCAG erişilebilirlik standardı).

## 0.1.4 (step 7 / étape 7 / 7. adım)

- EN: Interface languages: French, English and Arabic, switched live (View → Interface language), without restarting. "System language" by default; if the system language is not available: English.
  FR : Langues de l'interface : français, anglais et arabe, avec changement en direct (Affichage → Langue de l'interface), sans redémarrer. Choix « Langue du système » par défaut ; si la langue du système n'est pas disponible : anglais.
  TR: Arayüz dilleri: Fransızca, İngilizce ve Arapça, yeniden başlatmadan canlı olarak değiştirilir (Görünüm → Arayüz dili). Varsayılan "Sistem dili"; sistem dili mevcut değilse: İngilizce.
- EN: Arabic: the whole interface switches to right-to-left; paths and addresses stay readable inside Arabic sentences.
  FR : Arabe : toute l'interface passe de droite à gauche ; chemins et adresses restent lisibles dans les phrases arabes.
  TR: Arapça: tüm arayüz sağdan sola geçer; yollar ve adresler Arapça cümlelerin içinde okunabilir kalır.
- EN: Bundled Noto Sans and Noto Sans Arabic fonts (OFL license): all Turkic, Cyrillic, Arabic and Uyghur letters display, identical on Windows and Linux.
  FR : Polices embarquées Noto Sans et Noto Sans Arabic (licence OFL) : toutes les lettres turciques, cyrilliques, arabes et ouïghoures s'affichent, identiques sous Windows et Linux.
  TR: Paketle gelen Noto Sans ve Noto Sans Arabic yazı tipleri (OFL lisansı): tüm Türk, Kiril, Arap ve Uygur harfleri, Windows'ta ve Linux'ta aynı şekilde görünür.
- EN: Qt-format translations (.ts / .qm) with the `tools/update_translations.py` tool; tests check that every text is translated in every language.
  FR : Traductions au format Qt (.ts / .qm) avec l'outil `tools/update_translations.py` ; les tests vérifient que chaque texte est traduit dans chaque langue.
  TR: `tools/update_translations.py` aracıyla Qt biçiminde çeviriler (.ts / .qm); testler her metnin her dilde çevrildiğini denetler.

## 0.1.3 (step 6 / étape 6 / 6. adım)

- EN: Data folders following each system's standard: settings in AppData\Roaming (Windows) or ~/.config (Linux), large files in AppData\Local or ~/.local/share, plus cache and logs.
  FR : Dossiers de données selon la norme de chaque système : réglages dans AppData\Roaming (Windows) ou ~/.config (Linux), gros fichiers dans AppData\Local ou ~/.local/share, plus cache et journaux.
  TR: Her sistemin standardına uyan veri klasörleri: ayarlar AppData\Roaming (Windows) veya ~/.config (Linux) içinde, büyük dosyalar AppData\Local veya ~/.local/share içinde, ayrıca önbellek ve günlükler.
- EN: Custom folder for all data (Help → RuneCast folders…): copy, SHA-256 verification, then deletion of the old location only if the user agrees. Going back to the standard location is possible.
  FR : Choix d'un dossier personnalisé pour toutes les données (Aide → Dossiers de RuneCast…) : copie, vérification par empreinte SHA-256, puis suppression de l'ancien emplacement seulement si l'utilisateur l'accepte. Retour possible à l'emplacement standard.
  TR: Tüm veriler için özel klasör (Yardım → RuneCast klasörleri…): kopyalama, SHA-256 doğrulaması, sonra eski konumun yalnızca kullanıcı kabul ederse silinmesi. Standart konuma dönmek mümkündür.
- EN: Portable mode (`portable.txt` file next to the application, or `--portable` option).
  FR : Mode portable (fichier `portable.txt` à côté de l'application, ou option `--portable`).
  TR: Taşınabilir mod (uygulamanın yanındaki `portable.txt` dosyası veya `--portable` seçeneği).
- EN: Settings saved safely (atomic write, .bak copy, damaged file set aside), with a format version number for future migrations. The window reopens at the same size and position.
  FR : Réglages enregistrés sans risque (écriture atomique, copie .bak, fichier abîmé mis de côté), avec numéro de version du format pour les futures migrations. La fenêtre se rouvre à la même taille et à la même place.
  TR: Ayarlar güvenli biçimde kaydedilir (bölünmez yazma, .bak kopyası, bozuk dosya kenara alınır), gelecekteki geçişler için bir biçim sürüm numarasıyla. Pencere aynı boyut ve konumla yeniden açılır.
- EN: Rotating log: 1 MB per file, 5 files kept. `--paths` option to print the folders.
  FR : Journal (logs) avec rotation : 1 Mo par fichier, 5 fichiers gardés. Option `--paths` pour afficher les dossiers.
  TR: Dönen günlük: dosya başına 1 MB, 5 dosya saklanır. Klasörleri yazdırmak için `--paths` seçeneği.
- EN: New dependency: platformdirs (MIT).
  FR : Nouvelle dépendance : platformdirs (MIT).
  TR: Yeni bağımlılık: platformdirs (MIT).

## 0.1.2 (step 5, end of milestone 1 / étape 5, fin du jalon 1 / 5. adım, 1. kilometre taşının sonu)

- EN: Automatic tests on GitHub (GitHub Actions) on every push: Windows, Ubuntu and Fedora 44, with code quality checks.
  FR : Tests automatiques sur GitHub (GitHub Actions) à chaque envoi : Windows, Ubuntu et Fedora 44, avec contrôle de la qualité du code.
  TR: Her gönderimde GitHub'da otomatik testler (GitHub Actions): Windows, Ubuntu ve Fedora 44, kod kalitesi denetimleriyle.
- EN: "Tests" badge on the project home page.
  FR : Badge « Tests » sur la page d'accueil du projet.
  TR: Projenin ana sayfasında "Tests" rozeti.
- EN: End of milestone 1 (start-up).
  FR : Fin du jalon 1 (démarrage).
  TR: 1. kilometre taşının sonu (başlangıç).

## 0.1.1 (step 4 / étape 4 / 4. adım)

- EN: First RuneCast window: title with version, icon, basic Turquoise theme (logo colours, same look on Windows and Linux), welcome screen.
  FR : Première fenêtre de RuneCast : titre avec la version, icône, thème Turquoise de base (couleurs du logo, même aspect sous Windows et Linux), écran d'accueil.
  TR: İlk RuneCast penceresi: sürümlü başlık, simge, temel Turkuaz tema (logo renkleri, Windows'ta ve Linux'ta aynı görünüm), karşılama ekranı.
- EN: Real menus: File → Quit (Ctrl+Q); Help → About RuneCast, About Qt.
  FR : Menus réels : Fichier → Quitter (Ctrl+Q) ; Aide → À propos de RuneCast, À propos de Qt.
  TR: Gerçek menüler: Dosya → Çık (Ctrl+Q); Yardım → RuneCast Hakkında, Qt Hakkında.
- EN: "About" window: logo, version, credits, contact, GPLv3-or-later license, link to the source code.
  FR : Fenêtre « À propos » : logo, version, « Créé par HARPUTOGLU David, aidé par l'IA », contact, licence GPLv3 ou ultérieure, lien vers le code source.
  TR: "Hakkında" penceresi: logo, sürüm, emeği geçenler, iletişim, GPLv3 veya sonrası lisans, kaynak kod bağlantısı.
- EN: Correct icon in the Windows taskbar; `tools/install_desktop_entry.py` tool for the dock icon on Linux (Wayland).
  FR : Bonne icône dans la barre des tâches Windows ; outil `tools/install_desktop_entry.py` pour l'icône du dock sous Linux (Wayland).
  TR: Windows görev çubuğunda doğru simge; Linux'ta (Wayland) dock simgesi için `tools/install_desktop_entry.py` aracı.
- EN: New dependency: PySide6-Essentials (Qt 6, LGPLv3). Test tool: pytest-qt.
  FR : Nouvelle dépendance : PySide6-Essentials (Qt 6, LGPLv3). Outil de test : pytest-qt.
  TR: Yeni bağımlılık: PySide6-Essentials (Qt 6, LGPLv3). Test aracı: pytest-qt.

## 0.1.0 (step 3 / étape 3 / 3. adım)

- EN: Application icons built from the untouched original logo: Windows `.ico` (16–256 px), Linux PNG (16–512 px), favicon (16, 32, 48 px), full-resolution square logo.
  FR : Icônes de l'application, fabriquées à partir du logo d'origine sans retouche : `.ico` pour Windows (16 à 256 px), PNG pour Linux (16 à 512 px), favicon (16, 32, 48 px), logo carré en pleine résolution.
  TR: Dokunulmamış özgün logodan üretilen uygulama simgeleri: Windows `.ico` (16–256 px), Linux PNG (16–512 px), favicon (16, 32, 48 px), tam çözünürlüklü kare logo.
- EN: `tools/make_icons.py` tool to rebuild the icons if the logo changes.
  FR : Outil `tools/make_icons.py` pour refabriquer les icônes si le logo change.
  TR: Logo değişirse simgeleri yeniden üretmek için `tools/make_icons.py` aracı.
- EN: Automatic icon tests (sizes, content identical to the logo).
  FR : Tests automatiques des icônes (tailles, contenu identique au logo).
  TR: Otomatik simge testleri (boyutlar, logoyla aynı içerik).
- EN: Version number moves from 0.1.0.dev0 to 0.1.0.
  FR : Le numéro de version passe de 0.1.0.dev0 à 0.1.0.
  TR: Sürüm numarası 0.1.0.dev0'dan 0.1.0'a geçer.

## Before 0.1.0 / Avant 0.1.0 / 0.1.0'dan önce

- EN: **Step 2**: Project skeleton, GPLv3-or-later license, README, `runecast --version` command, first automatic tests.
  FR : **Étape 2** : squelette du projet, licence GPLv3 ou ultérieure, README, commande `runecast --version`, premiers tests automatiques.
  TR: **2. adım**: Proje iskeleti, GPLv3 veya sonrası lisansı, README, `runecast --version` komutu, ilk otomatik testler.
- EN: **Step 1**: Repository layout and Git configuration.
  FR : **Étape 1** : organisation du dépôt et configuration Git.
  TR: **1. adım**: Depo düzeni ve Git yapılandırması.
