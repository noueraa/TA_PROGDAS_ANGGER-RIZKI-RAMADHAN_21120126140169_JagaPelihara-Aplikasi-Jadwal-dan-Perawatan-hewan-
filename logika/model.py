"""
MODUL 5 & 6: OOP I & II (Class, Inheritance, Abstraction, Polymorphism, Encapsulation).
"""

from abc import ABC, abstractmethod
from datetime import datetime

from .konfigurasi import FAKTOR_PAKAN


class PerawatanHewan(ABC):
    """Abstract Class (Abstraction) dengan modifier public, _protected, dan __private."""

    def __init__(self, kode: str, jenis_hewan: str, nama_hewan: str, aktivitas: str, berat_kg: float, prioritas: bool,
                 masuk_pada: datetime | None = None, keluar_pada: datetime | None = None) -> None:
        self.kode = kode                      # Public
        self.jenis_hewan = jenis_hewan        # Public
        self.nama_hewan = nama_hewan.strip()  # Public
        self.aktivitas = aktivitas            # Public
        self._prioritas = prioritas           # Protected
        self.masuk_pada = masuk_pada or datetime.now()
        self.keluar_pada = keluar_pada
        self.__berat_kg = 0.0                 # Private
        self.set_berat_kg(berat_kg)           # Encapsulation via Setter

    def is_prioritas(self) -> bool: return self._prioritas
    def get_berat_kg(self) -> float: return self.__berat_kg

    def set_berat_kg(self, nilai: float) -> None:
        if nilai <= 0:
            raise ValueError("Berat badan hewan tidak boleh <= 0.")
        self.__berat_kg = float(nilai)

    @abstractmethod
    def kategori_usia(self) -> str: pass
    @abstractmethod
    def hitung_pakan_gram(self) -> float: pass
    @abstractmethod
    def estimasi_biaya(self) -> float: pass


class HewanMuda(PerawatanHewan):
    """Inheritance & Polymorphism: hewan muda butuh porsi pakan/kg lebih tinggi."""
    def kategori_usia(self) -> str: return "Hewan Muda"

    def hitung_pakan_gram(self) -> float:
        if "Pakan" not in self.aktivitas: return 0.0
        return round(self.get_berat_kg() * 35.0 * FAKTOR_PAKAN.get(self.jenis_hewan, 1.0), 1)

    def estimasi_biaya(self) -> float:
        if "Vaksin" in self.aktivitas: return 85000.0
        return 15000.0 if "Vitamin" in self.aktivitas else 10000.0


class HewanDewasa(PerawatanHewan):
    """Inheritance & Polymorphism: fokus perawatan rutin seperti grooming & kebersihan."""
    def kategori_usia(self) -> str: return "Hewan Dewasa"

    def hitung_pakan_gram(self) -> float:
        if "Pakan" not in self.aktivitas: return 0.0
        return round(self.get_berat_kg() * 25.0 * FAKTOR_PAKAN.get(self.jenis_hewan, 1.0), 1)

    def estimasi_biaya(self) -> float:
        if "Grooming" in self.aktivitas: return 50000.0
        return 25000.0 if "Kuku" in self.aktivitas else 12000.0
