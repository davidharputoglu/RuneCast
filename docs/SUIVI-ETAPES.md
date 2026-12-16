# Suivi des étapes / Step tracking

Ce fichier indique, pour chaque étape du [plan](PLAN-V1.md), si les tests automatiques de GitHub sont passés, et si tu l'as testée toi-même sur tes deux PC.

Légende : ✅ validée · ⏳ test à faire · 🔄 en cours

Depuis le 31 octobre 2026, à ta demande, j'enchaîne les étapes sans attendre ton « OK » entre chacune, et je les envoie moi-même sur GitHub. Je m'arrête quand j'ai besoin de toi (prochain arrêt : étape 20, jeux de test). Pour récupérer les nouvelles étapes sur ton PC : `cd C:\ai\RuneCast` puis `git pull`.

| Étape | Description | Version | Tests GitHub | Ton test Windows 10 | Ton test Fedora 44 | Commit |
|---|---|---|---|---|---|---|
| 1 | Poste de travail (Git, uv, Python 3.13) et dépôt GitHub | — | ✅ | ✅ 18/10/2026 | ⏳ | `3dab253` |
| 2 | Squelette du projet : LICENSE, README, configuration, premiers tests | 0.1.0.dev0 | ✅ | ✅ 18/10/2026 | ⏳ | `7d73420` |
| 3 | Icônes (Windows, Linux, favicon) à partir du logo ; passage en 0.1.0 | 0.1.0 | ✅ | ✅ 18/10/2026 | ⏳ | `a6d820e` |
| 4 | Première fenêtre : icône, thème Turquoise, menus, « À propos » | 0.1.1 | ✅ | ✅ 18/10/2026 | ⏳ | `b581711` |
| 5 | Tests automatiques sur GitHub (Windows, Ubuntu, Fedora 44) — fin du jalon 1 | 0.1.2 | ✅ | ✅ 18/10/2026 | ⏳ | `e906322` |
| 6 | Dossiers de données, dossier personnalisé, mode portable, réglages, journal | 0.1.3 | ✅ | ✅ 18/10/2026 | ⏳ | `10f6316` |
| 7 | Langues de l'interface (FR, EN, AR en RTL), polices Noto | 0.1.4 | ✅ | ✅ 18/10/2026 | ⏳ | `a5bbca3` |
| 8 | 4 thèmes intégrés (Turquoise, Noir, Sombre, Clair) | 0.1.5 | ✅ | ✅ 18/10/2026 | ⏳ | `2535bba` |
| 9 | Éditeur de thèmes personnels (créer, enregistrer, importer, exporter, supprimer) ; cases à cocher lisibles | 0.1.6 | ✅ | ⏳ | ⏳ | `3428597` |
| 10 | Fenêtre principale complète (Paramètres, plein écran, journal, signaler un problème) ; fenêtre « Paramètres » | 0.1.7 | ✅ | ⏳ | ⏳ | `b97c466` |
| 11 | Protection des balises et variables Ren'Py (masquage, restauration, contrôle), environ 190 cas de test ; démonstration `runecast --protect` | 0.1.8 | ✅ | ⏳ | ⏳ | `63e18cb` |
| 12 | Cache et historique des traductions (SQLite) ; page « Cache des traductions » dans les Paramètres | 0.1.9 | ✅ | ⏳ | ⏳ | `27011fd` |
| 13 | Moteur local (modèles Argos avec CTranslate2) et gestionnaire de modèles : catalogue vérifié, téléchargement avec reprise, empreintes SHA-256, suppression, pack hors-ligne, « Essayer » | 0.1.10 | ✅ | ⏳ | ⏳ | `24ec9ff` |
| 14 | Banc d'essai vitesse et mémoire (`runecast --benchmark`, bouton « Mesurer la vitesse… ») ; réglages Performance | 0.1.11 | ✅ | ⏳ | ⏳ | `ac425c7`, `f8d9f7e` |
| 15 | Modèle étendu NLLB-200 (kazakh, ouzbek, turkmène, tatar, ouïghour en local), après acceptation de sa licence | 0.1.12 | ✅ | ⏳ | ⏳ | `7c53000`, `d1388fe` |
| 16 | Moteurs en ligne (Yandex gratuit et à clé, Google gratuit, DeepL, Google Cloud, Microsoft, LibreTranslate), ordre réglable, clés dans le trousseau, bouton « Tester », prix indicatifs | 0.1.13 | ✅ | ⏳ | ⏳ | `766a4b3`, `ae0af92` |
| 17 | Repli automatique (moteur suivant, puis local, par paquets) et mode 100 % local verrouillé ; page « Traduction » avec essai | 0.1.14 | ✅ | ⏳ | ⏳ | `84713a6` |
| 18 | Glossaires par jeu : tableau modifiable, import/export CSV, application forcée, rapport de contrôle ; menu Outils | 0.1.15 | ✅ | ⏳ | ⏳ | `eb0ebcb` |
| Correctif | Yandex gratuit : nouvelle méthode (service de traduction du navigateur Yandex), le widget gardé en second | 0.1.16 | ✅ | ⏳ | ⏳ | `b5584c7` |
| 19 | Assistant de premier lancement : langue, thème, mode en ligne ou local, modèle conseillé, résumé | 0.1.17 | ✅ | ⏳ | ⏳ | `732b5cf` |
| Avancé | Version de test « dev » : installateur Windows, .deb et .rpm fabriqués, installés et testés par GitHub, publiés dans Releases (avance une partie des étapes 35 à 42) | 0.1.18 | ✅ | ⏳ | ⏳ | `b36a7cf`, `397a733` |

Numéros de version : les deux premiers chiffres (« 0.1 ») sont décidés par David ; le dernier augmente à chaque étape validée ou correctif. Les étapes 5 à 8 avaient été numérotées 0.2.x par erreur et ont été corrigées (voir CHANGELOG.md).

Les étapes suivantes seront ajoutées au fur et à mesure.

Depuis l'étape 5, GitHub teste aussi automatiquement chaque envoi sous Fedora 44 (sans écran). Les tests manuels ci-dessous restent utiles pour vérifier l'affichage réel : fenêtre, icône dans le dock, menus.

## Tests Fedora à rattraper

Quand ton PC Fedora 44 sera disponible, ouvre le Terminal et tape :

```bash
sudo dnf install git uv python3.13
mkdir -p ~/ai
cd ~/ai
git clone https://github.com/davidharputoglu/RuneCast.git
cd RuneCast
git --version
uv --version
uv run python --version
uv run pytest
uv run runecast --version
xdg-open assets/icons/png/runecast-256.png
uv run python tools/install_desktop_entry.py
uv run runecast --paths
uv run runecast
```

Avant la première commande `uv run runecast`, si Qt se plaint de « xcb-cursor », installe aussi : `sudo dnf install xcb-util-cursor`.

Si le dossier `~/ai/RuneCast` existe déjà, remplace les lignes `mkdir`, `cd ~/ai` et `git clone` par :

```bash
cd ~/ai/RuneCast
git pull
```

Résultat attendu :

- **Étape 1** : `uv run python --version` affiche Python 3.13.x.
- **Étape 2** : `uv run runecast --version` affiche « Créé par HARPUTOGLU David, aidé par l'IA ».
- **Étape 3** : `xdg-open` ouvre l'icône 256 px, identique à celle de Windows.
- **Toutes les étapes** : `uv run pytest` se termine par « passed », sans « failed ».
- **Version de test (0.1.18)** : sur la page GitHub du projet, Releases → « dev ». Windows : télécharge `RuneCast-…-Setup.exe` et ouvre-le (si Windows affiche « Windows a protégé votre ordinateur » : Informations complémentaires → Exécuter quand même). RuneCast apparaît dans le menu Démarrer ; Aide → À propos affiche « 0.1.18 (dev N) ». Fedora : télécharge le `.rpm`, puis `sudo dnf install ./runecast-…x86_64.rpm` dans le dossier de téléchargement ; RuneCast apparaît dans les applications, avec son icône. Tes réglages déjà faits depuis le code source sont repris. Plus tard, installe la version suivante par-dessus : le numéro « dev » change, tes réglages restent. Désinstaller : Paramètres → Applications (Windows), `sudo dnf remove runecast` (Fedora).
- **Étape 19** : Aide → Assistant de premier lancement… Page 1, choisis « English » : l'assistant passe aussitôt en anglais (et la fenêtre derrière aussi). Reviens à « Français ». Page 2, clique sur chaque thème : les couleurs changent aussitôt. Page 3, choisis « 100 % local ». Page 4, la langue proposée est Français : si le modèle English → Français n'est pas encore installé, « Télécharger maintenant » le télécharge (essaie aussi « Annuler » pendant le téléchargement). Choisis ensuite « Қазақ тілі » : c'est NLLB-200 qui est conseillé, et sa licence s'affiche avant tout téléchargement. Page 5, le résumé indique le mode et si le modèle est installé ; « Terminer », puis Fichier → Paramètres… → Traduction : le mode « 100 % local » est bien coché. Remets « En ligne » si tu préfères. Pour voir l'assistant s'ouvrir tout seul comme chez un nouvel utilisateur, il faudrait un profil vierge : inutile de supprimer tes réglages, le menu Aide suffit.
- **Étape 18** : Outils → Glossaires… → « Nouveau… » (nom : « Essai »), langues English → Français. « Ajouter un terme » : Tom → Thomas, puis « Enregistrer ». Dans « Contrôle », écris plusieurs phrases avec Tom (« Tom opens the door. », « Where is Tom? », « I told Tom about it. »), puis « Traduire et contrôler » : « Thomas » apparaît identique dans chaque traduction, et le rapport dit « tous les termes imposés sont respectés ». Essaie aussi « Exporter en CSV… » puis ouvre le fichier dans Excel ou LibreOffice.
- **Étape 17** : Paramètres → Traduction. (1) Mode « En ligne » : clique sur « Exemple » (128 lignes), puis « Traduire », et **coupe le Wi-Fi pendant que la barre avance** : la colonne « Moteur » passe de « Google » à « Local (Argos) » (il faut avoir installé English → Français à l'étape 13), et le résumé indique « Google mis de côté (pas de connexion à internet) ». (2) Mode « 100 % local », Wi-Fi allumé : « Traduire » ; toutes les lignes indiquent « Local ». Pour vérifier qu'aucune connexion n'est faite : sous Windows, ouvre le Moniteur de ressources (touche Windows, tape `resmon`), onglet Réseau, et regarde « python.exe » pendant l'essai ; sous Fedora, tape `ss -tp | grep python` dans un terminal pendant l'essai : aucune connexion ne doit apparaître.
- **Étape 16** : Paramètres → Moteurs en ligne. Choisis « Google (gratuit, non officiel) » puis « Tester » : « Ça marche : « Bonjour, comment vas-tu aujourd'hui ? » ». Fais de même avec « Yandex (gratuit, non officiel) » **depuis chez toi** : sur les serveurs de GitHub, Yandex a répondu « limite atteinte » (voir ci-dessous) ; dis-moi ce que tu obtiens. Si tu as une clé (DeepL Free par exemple), coche le moteur, colle la clé, « Tester », puis « OK » : la clé va dans le trousseau de Windows ou de Fedora, pas dans un fichier.
- **Étape 15** : Paramètres → Modèles de traduction → « Modèle étendu NLLB-200 » → « Télécharger… ». La fenêtre de licence s'ouvre : le bouton « Accepter et télécharger » reste grisé tant que la case n'est pas cochée. Coche-la, télécharge (environ 600 Mo), puis dans « Essayer » choisis English → Қазақ тілі, écris « Hello, how are you today? » et clique sur « Traduire » : « Сәлем, бүгін қалайсыз? » s'affiche (Wi-Fi coupé si tu veux).
- **Étape 14** : après avoir installé « English → Français » (étape 13), tape `uv run runecast --benchmark en fr`. Le tableau des vitesses s'affiche, puis « Conseillé » et « Mémoire stable : oui ». Le rapport est enregistré dans le dossier du journal : envoie-le-moi pour que je règle les valeurs par défaut sur tes vrais PC. Même chose dans Paramètres → Modèles de traduction → Performance → « Mesurer la vitesse… ».
- **Étape 13** : Fichier → Paramètres… → Modèles de traduction. Tape « Français » dans la recherche, choisis « English → Français », clique sur « Télécharger et installer » (environ 107 Mo, la barre de progression avance). Ensuite, **coupe le Wi-Fi**, écris « Hello, how are you? » dans « Essayer », clique sur « Traduire » : la traduction française s'affiche. Rallume le Wi-Fi.
- **Étape 12** : Fichier → Paramètres… → Cache des traductions : la page affiche « Phrases en mémoire : 0 » (le cache se remplira avec les premières traductions, à partir de l'étape 13). Le test « une phrase identique n'est pas retraduite » est fait automatiquement par `uv run pytest`.
- **Étape 11** : `uv run runecast --protect "{b}Bonjour{/b} [player] !"` affiche `[0]Bonjour[1] [2] !`, la liste des éléments protégés et « Contrôle du retour : OK ».
- **Étape 10** : Fichier → Paramètres… (ou Ctrl+virgule) ouvre la fenêtre « Paramètres » ; changer le thème puis « Appliquer » le change aussitôt ; « Annuler » ne change rien ; Affichage → Plein écran (F11) ; Aide → Ouvrir le dossier du journal ouvre le dossier ; Aide → Signaler un problème… ouvre la page GitHub.
- **Étape 9** : Affichage → Thème → Gérer les thèmes… → Dupliquer, changer une couleur, Enregistrer, Utiliser ce thème ; après avoir fermé et relancé `uv run runecast`, le thème personnel est toujours appliqué.
- **Étape 8** : Affichage → Thème → Noir, Sombre, Clair puis Turquoise : les couleurs changent aussitôt.
- **Étape 7** : Affichage → Langue de l'interface → English puis العربية : l'interface change aussitôt, et passe de droite à gauche en arabe.
- **Étape 6** : `uv run runecast --paths` affiche `~/.config/runecast`, `~/.local/share/runecast`, `~/.cache/runecast` et `~/.local/state/runecast/log` ; Aide → Dossiers de RuneCast… montre les mêmes dossiers.
- **Étape 4** : `uv run runecast --version` affiche la version en cours ; `uv run runecast` ouvre la fenêtre turquoise avec ton icône dans le dock ; les menus Fichier → Quitter et Aide → À propos fonctionnent.

## Mesures du banc d'essai (étape 14)

| Machine | Cœurs physiques | Réglage | Phrases par seconde (anglais → français) | Mémoire au plus haut | Mémoire stable |
|---|---|---|---|---|---|
| GitHub (Ubuntu, 31/10/2026) | 2 | 1 cœur, rapide | 44,9 | 192 Mo | oui |
| GitHub | 2 | 1 cœur, équilibrée | 29,8 | 217 Mo | oui |
| GitHub | 2 | 2 cœurs, rapide | 84,1 | 311 Mo | oui |
| GitHub | 2 | **2 cœurs, équilibrée (conseillé)** | **53,2** | **372 Mo** | oui (+0 Mo en 3 tours) |
| GitHub | 2 | 2 cœurs, précise | 30,9 | 421 Mo | oui |
| Ton PC Windows 10 | ⏳ | | | | |
| Ton PC Fedora 44 | ⏳ | | | | |

Réglages par défaut retenus : traduction « équilibrée » (largeur 2), cœurs automatiques (la moitié des cœurs logiques, entre 1 et 4), lots de 32 phrases. Mémoire de RuneCast avec un modèle chargé : moins de 400 Mo, très loin des 8 Go.

## Essai réel des moteurs gratuits (étape 16)

Fait par GitHub le 31/10/2026 (test « Moteurs en ligne ») : deux phrases, dont une avec balises et variables, vers le français, le turc, le kazakh et l'arabe.

| Moteur | Résultat |
|---|---|
| Google gratuit | ✅ Fonctionne. Balises et variables intactes : « {b}Bienvenue{/b}, [player] ! Vous avez %d pièces. », « {b}Hoş geldiniz{/b}, [player]! %d jetonunuz var. », « {b}Қош келдіңіз{/b}, [player]! Сізде %d тиын бар. » |
| Yandex gratuit, ancienne méthode (widget de LocoAI) | ❌ « 429 : limite atteinte » dès la première demande (31/10/2026). Même problème signalé en 2026 par d'autres logiciels. Gardée en second recours |
| Yandex gratuit, nouvelle méthode (service du navigateur Yandex, version 0.1.16) | ✅ Fonctionne (31/10/2026, 119 langues). Balises et variables intactes : « {b}Accueil{/b}, [player]! Vous avez %d pièces de monnaie. », « {b}Hoş geldiniz{/b}, [player]! %d jetonunuz var. », « {b}Қош келдіңіз{/b}, [player]! Сізде %d монеталар бар. », « {b}Добро пожаловать{/b}, [player]! У вас %d монет. » |
