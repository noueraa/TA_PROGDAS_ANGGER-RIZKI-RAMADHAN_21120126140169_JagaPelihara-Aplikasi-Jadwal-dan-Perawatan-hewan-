"""
MODUL 7: Struktur data Stack (LIFO) & Queue (FIFO).
"""

from .model import PerawatanHewan


class QueuePerawatan:
    """Queue (FIFO): jadwal perawatan yang masuk duluan dikerjakan lebih dulu."""
    def __init__(self) -> None: self.__antrean: list[PerawatanHewan] = []
    def enqueue(self, item: PerawatanHewan) -> None: self.__antrean.append(item)
    def masukkan_terdepan(self, item: PerawatanHewan) -> None: self.__antrean.insert(0, item)
    def dequeue(self) -> PerawatanHewan | None: return None if not self.__antrean else self.__antrean.pop(0)
    def semua(self) -> list[PerawatanHewan]: return list(self.__antrean)
    def ganti(self, kode: str, item: PerawatanHewan) -> PerawatanHewan | None:
        for indeks, jadwal in enumerate(self.__antrean):
            if jadwal.kode == kode:
                lama = self.__antrean[indeks]
                self.__antrean[indeks] = item
                return lama
        return None


class StackRiwayat:
    """Stack (LIFO): menyimpan riwayat aksi terakhir untuk fitur Undo."""
    def __init__(self) -> None: self.__tumpukan: list[dict] = []
    def push(self, aksi: dict) -> None: self.__tumpukan.append(aksi)
    def pop(self) -> dict | None: return None if not self.__tumpukan else self.__tumpukan.pop()
    def lihat(self) -> dict | None: return self.__tumpukan[-1] if self.__tumpukan else None
