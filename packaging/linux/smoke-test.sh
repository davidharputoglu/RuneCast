#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-or-later
# RuneCast — Copyright (C) 2026 HARPUTOGLU David
# Created by HARPUTOGLU David, assisted by AI / Créé par HARPUTOGLU David, aidé par l'IA /
# HARPUTOGLU David tarafından yapay zekâ yardımıyla oluşturuldu
#
# EN : Checks an installed RuneCast (.deb or .rpm), used by GitHub after each
#      test installation: 1. every library RuneCast needs is present on the
#      system; 2. the start-up test passes, on a virtual screen (Xvfb) when
#      available, otherwise without a screen.
#      Usage: sh packaging/linux/smoke-test.sh [REPORT_FILE]
# FR : Vérifie un RuneCast installé (.deb ou .rpm), utilisé par GitHub après
#      chaque installation de test : 1. toutes les bibliothèques dont RuneCast
#      a besoin sont présentes sur le système ; 2. le test de démarrage passe,
#      sur un écran virtuel (Xvfb) s'il existe, sinon sans écran.
# TR : Kurulu bir RuneCast'i (.deb veya .rpm) denetler; GitHub her deneme
#      kurulumundan sonra kullanır: 1. RuneCast'in ihtiyaç duyduğu tüm
#      kitaplıklar sistemde vardır; 2. başlatma testi, varsa sanal bir ekranda
#      (Xvfb), yoksa ekransız olarak geçer.
set -u
report=${1:-smoke.txt}
app=/opt/runecast
export LANG=C.UTF-8

# EN : 1. libraries / FR : 1. bibliothèques / TR : 1. kitaplıklar
if ! command -v ldd >/dev/null 2>&1; then
    echo "ldd introuvable / ldd not found / ldd bulunamadı"
    exit 1
fi
missing=$(find "$app" -type f -name '*.so*' | while read -r file; do
    LD_LIBRARY_PATH="$app/_internal:$app/_internal/PySide6/Qt/lib" ldd "$file" 2>/dev/null \
        | grep "not found" | sed "s|^|$file: |"
done)
if [ -n "$missing" ]; then
    echo "Bibliothèques manquantes / Missing libraries / Eksik kitaplıklar:"
    echo "$missing"
    exit 1
fi
echo "OK : toutes les bibliothèques sont présentes / all libraries present / tüm kitaplıklar mevcut"

# EN : 2. start-up test / FR : 2. test de démarrage / TR : 2. başlatma testi
if command -v Xvfb >/dev/null 2>&1; then
    Xvfb :99 -screen 0 1280x800x24 >/dev/null 2>&1 &
    screen=$!
    sleep 3
    if DISPLAY=:99 runecast --smoke-test "$report"; then status=0; else status=$?; fi
    kill "$screen" 2>/dev/null
else
    if QT_QPA_PLATFORM=offscreen runecast --smoke-test "$report"; then status=0; else status=$?; fi
fi
exit "$status"
