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

"""Background work / Travaux en arrière-plan / Arka plan işleri.

EN : Long work (downloading a model, translating…) runs in a separate
     thread: the window stays smooth and never freezes. The work can report
     its progress and be cancelled.
FR : Les travaux longs (télécharger un modèle, traduire…) tournent dans un
     fil d'exécution séparé : la fenêtre reste fluide et ne se fige jamais.
     Le travail peut donner sa progression et être annulé.
TR : Uzun işler (bir model indirme, çeviri…) ayrı bir iş parçacığında çalışır: pencere akıcı
     kalır ve asla donmaz. İş ilerlemesini bildirebilir ve iptal edilebilir.
"""

import gc
import logging
import threading
from collections.abc import Callable
from typing import Any

from PySide6.QtCore import QObject, QThread, Signal

logger = logging.getLogger(__name__)

# EN : A job receives two functions: progress(done, total) and cancelled() → bool.
# FR : Un travail reçoit deux fonctions : progression(fait, total) et annulé() → bool.
# TR : Bir iş iki işlev alır: progress(done, total) ve cancelled() → bool.
Work = Callable[[Callable[[int, int], None], Callable[[], bool]], Any]


class TaskThread(QThread):
    """A background job / Un travail en arrière-plan / Bir arka plan işi."""

    # EN : progress (done, total).
    # FR : progression (fait, total).
    # TR : ilerleme (yapılan, toplam).
    progress = Signal(int, int)
    # EN : finished successfully (result).
    # FR : terminé avec succès (résultat).
    # TR : başarıyla bitti (sonuç).
    succeeded = Signal(object)
    # EN : failure (the error). FR : échec (l'erreur). TR : başarısızlık (hata).
    failed = Signal(object)

    def __init__(self, work: Work, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self.work = work
        self._cancel = threading.Event()

    def run(self) -> None:
        try:
            result = self.work(self.progress.emit, self._cancel.is_set)
        except Exception as error:  # noqa: BLE001 (any error is reported / toute erreur est remontée / her hata bildirilir)
            logger.warning("Travail en échec / Job failed: %s", error)
            self.failed.emit(error)
        else:
            self.succeeded.emit(result)

    def start(self, *args) -> None:
        """EN : start the job, after freeing the memory waiting to be freed.
        FR : lance le travail, après avoir libéré la mémoire en attente.
        TR : bekleyen belleği boşalttıktan sonra işi başlat.

        EN : Python frees some objects at any moment, possibly from the job's
             thread. Doing it now, in the window's thread, avoids destroying a
             closed window from the background thread (risk of a crash on
             Windows).
        FR : Python libère certains objets à n'importe quel moment, parfois
             depuis le fil du travail. Le faire maintenant, dans le fil des
             fenêtres, évite de détruire une fenêtre fermée depuis le fil
             d'arrière-plan (risque de plantage sous Windows).
        TR : Python bazı nesneleri herhangi bir anda, bazen işin iş
             parçacığından serbest bırakır. Bunu şimdi, pencerelerin iş
             parçacığında yapmak, kapatılmış bir pencerenin arka plan iş
             parçacığından yok edilmesini önler (Windows'ta çökme riski).
        """
        gc.collect()
        super().start(*args)

    def cancel(self) -> None:
        """EN : ask to stop (the job stops at its next checkpoint).

        FR : demande l'arrêt (le travail s'arrête au prochain point de contrôle).

        TR : durmasını iste (iş bir sonraki denetim noktasında durur).
        """
        self._cancel.set()
