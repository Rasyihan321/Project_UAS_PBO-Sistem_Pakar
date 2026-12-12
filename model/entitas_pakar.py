"""
Modul Abstraksi dan Interface (Kontrak Perilaku)
Menerapkan Abstraction OOP sesuai Modul Pertemuan 11.
- IDiagnosable (Interface via abc.ABC, hanya berisi method abstrak tanpa atribut/state):
  kontrak objek yang dapat didiagnosis/dihitung kepastiannya.
- EntitasPakar (Abstract Class via abc.ABC): mengimplementasikan (realization) IDiagnosable
  secara eksplisit dan menjadi kelas dasar entitas sistem pakar dengan enkapsulasi.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict


class IDiagnosable(ABC):
    """
    Interface IDiagnosable.
    Mendefinisikan kontrak perilaku bahwa setiap entitas diagnosis
    harus mampu menghitung nilai kepastian dan menampilkan ringkasan solusi.
    Kelas ini tidak memiliki atribut maupun implementasi (murni kontrak).
    """

    @abstractmethod
    def hitung_kepastian(self, nilai_cf: float) -> float:
        """Menghitung atau memperbarui nilai kepastian tertentu."""

    @abstractmethod
    def tampilkan_solusi(self) -> str:
        """Mengembalikan teks representasi solusi lengkap."""

    @abstractmethod
    def ke_dict(self) -> Dict[str, Any]:
        """Mengonversi entitas ke representasi dictionary."""


class EntitasPakar(IDiagnosable):
    """
    Abstract Class EntitasPakar (realization dari interface IDiagnosable).
    Menyediakan atribut umum untuk entitas dalam sistem pakar (Kode, Nama, Deskripsi,
    Skor CF) serta mendefinisikan method abstrak yang wajib diimplementasikan oleh subclass.
    """

    def __init__(self, kode: str, nama: str, deskripsi: str = "") -> None:
        self._kode: str = str(kode).strip().upper()
        self._nama: str = str(nama).strip()
        self._deskripsi: str = str(deskripsi).strip()
        self._skor_cf_terhitung: float = 0.0

    @property
    def skor_cf_terhitung(self) -> float:
        """Getter skor Certainty Factor yang telah dihitung oleh mesin inferensi."""
        return self._skor_cf_terhitung

    @staticmethod
    def _batasi_cf(nilai_cf: float) -> float:
        """Membatasi nilai CF ke rentang 0.0 - 1.0 dan membulatkan 4 desimal."""
        return round(max(0.0, min(1.0, float(nilai_cf))), 4)

    @property
    def kode(self) -> str:
        """Getter kode entitas pakar."""
        return self._kode

    @kode.setter
    def kode(self, nilai: str) -> None:
        """Setter kode entitas pakar dengan validasi tidak boleh kosong."""
        if not nilai or not str(nilai).strip():
            raise ValueError("Kode entitas tidak boleh kosong!")
        self._kode = str(nilai).strip().upper()

    @property
    def nama(self) -> str:
        """Getter nama entitas pakar."""
        return self._nama

    @nama.setter
    def nama(self, nilai: str) -> None:
        """Setter nama entitas pakar dengan validasi tidak boleh kosong."""
        if not nilai or not str(nilai).strip():
            raise ValueError("Nama entitas tidak boleh kosong!")
        self._nama = str(nilai).strip()

    @property
    def deskripsi(self) -> str:
        """Getter deskripsi entitas."""
        return self._deskripsi

    @deskripsi.setter
    def deskripsi(self, nilai: str) -> None:
        """Setter deskripsi entitas."""
        self._deskripsi = str(nilai).strip()

    @abstractmethod
    def hitung_kepastian(self, nilai_cf: float) -> float:
        """
        Metode Abstrak: Wajib dioverride oleh kelas konkret
        untuk menghitung skor kepastian akhir entitas.
        """
        pass

    @abstractmethod
    def tampilkan_solusi(self) -> str:
        """
        Metode Abstrak: Wajib dioverride oleh kelas konkret
        untuk menghasilkan format luaran solusi yang spesifik.
        """
        pass

    @abstractmethod
    def ke_dict(self) -> Dict[str, Any]:
        """
        Metode Abstrak: Serialisasi objek ke dictionary.
        """
        pass

    def __str__(self) -> str:
        """Representasi string umum entitas."""
        return f"[{self._kode}] {self._nama}"
