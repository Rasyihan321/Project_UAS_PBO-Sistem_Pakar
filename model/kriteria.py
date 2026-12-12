"""
Modul Model Kriteria (Indikator Minat, Nilai, dan Gaya Belajar)
Menerapkan Enkapsulasi penuh dan validasi rentang bobot Certainty Factor (0.0 - 1.0).
"""

from typing import Any, Dict


class Kriteria:
    """
    Kelas Kriteria merepresentasikan indikator minat, nilai mata pelajaran,
    atau gaya belajar yang menjadi premis fakta dalam sistem pakar.
    Menggunakan atribut private (__kode, __nama, dll.) dengan property getter/setter.
    """

    def __init__(
        self,
        kode: str,
        nama: str,
        kategori: str,
        bobot_pakar: float,
        pertanyaan: str = ""
    ) -> None:
        self.__kode: str = str(kode).strip().upper()
        self.__nama: str = str(nama).strip()
        self.__kategori: str = str(kategori).strip()
        self.__bobot_pakar: float = 0.0
        self.bobot_pakar = bobot_pakar  # Memanggil setter dengan validasi
        self.__pertanyaan: str = str(pertanyaan).strip()

    @property
    def kode(self) -> str:
        """Getter kode kriteria (misal: K01)."""
        return self.__kode

    @kode.setter
    def kode(self, nilai: str) -> None:
        """Setter kode kriteria."""
        if not nilai or not str(nilai).strip():
            raise ValueError("Kode kriteria tidak boleh kosong!")
        self.__kode = str(nilai).strip().upper()

    @property
    def nama(self) -> str:
        """Getter nama kriteria."""
        return self.__nama

    @nama.setter
    def nama(self, nilai: str) -> None:
        """Setter nama kriteria."""
        if not nilai or not str(nilai).strip():
            raise ValueError("Nama kriteria tidak boleh kosong!")
        self.__nama = str(nilai).strip()

    @property
    def kategori(self) -> str:
        """Getter kategori kriteria (Minat / Nilai / Gaya Belajar)."""
        return self.__kategori

    @kategori.setter
    def kategori(self, nilai: str) -> None:
        """Setter kategori kriteria."""
        self.__kategori = str(nilai).strip()

    @property
    def bobot_pakar(self) -> float:
        """Getter bobot pakar (CF Rule/Evidence default)."""
        return self.__bobot_pakar

    @bobot_pakar.setter
    def bobot_pakar(self, nilai: float) -> None:
        """
        Setter bobot pakar dengan validasi ketat Certainty Factor [0.0, 1.0].
        Mencegah manipulasi data nilai di luar batas probabilitas kepastian.
        """
        try:
            val = float(nilai)
        except (ValueError, TypeError):
            raise TypeError("Bobot pakar harus berupa angka numerik!")
        
        if not (0.0 <= val <= 1.0):
            raise ValueError(f"Bobot pakar harus berada dalam rentang 0.0 sampai 1.0, diterima: {val}")
        self.__bobot_pakar = round(val, 4)

    @property
    def pertanyaan(self) -> str:
        """Getter teks pertanyaan konsultasi."""
        return self.__pertanyaan

    @pertanyaan.setter
    def pertanyaan(self, nilai: str) -> None:
        """Setter teks pertanyaan konsultasi."""
        self.__pertanyaan = str(nilai).strip()

    def ke_dict(self) -> Dict[str, Any]:
        """Konversi objek Kriteria ke dictionary serializable."""
        return {
            "kode": self.__kode,
            "nama": self.__nama,
            "kategori": self.__kategori,
            "bobot_pakar": self.__bobot_pakar,
            "pertanyaan": self.__pertanyaan
        }

    @classmethod
    def dari_dict(cls, data: Dict[str, Any]) -> "Kriteria":
        """Factory method untuk membuat instance Kriteria dari dictionary."""
        return cls(
            kode=data.get("kode", ""),
            nama=data.get("nama", ""),
            kategori=data.get("kategori", "Umum"),
            bobot_pakar=float(data.get("bobot_pakar", 0.0)),
            pertanyaan=data.get("pertanyaan", "")
        )

    def __str__(self) -> str:
        return f"[{self.__kode}] {self.__nama} ({self.__kategori}, CF Pakar={self.__bobot_pakar})"

    def __repr__(self) -> str:
        return f"Kriteria(kode='{self.__kode}', nama='{self.__nama}', bobot={self.__bobot_pakar})"
