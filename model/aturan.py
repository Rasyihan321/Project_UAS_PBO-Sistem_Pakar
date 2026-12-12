"""
Modul Model Aturan (Rule Model)
Mewakili aturan pakar: JIKA Kriteria (Premis) MAKA Solusi (Konklusi) dengan Bobot CF Pakar.
Menerapkan Enkapsulasi dan Validasi CF (0.0 - 1.0).
"""

from typing import Any, Dict


class Aturan:
    """
    Kelas Aturan menghubungkan kode kriteria premis dengan kode solusi,
    serta memuat derajat keyakinan pakar (CF Rule / Expert CF).
    """

    def __init__(self, kode_solusi: str, kode_kriteria: str, cf_pakar: float) -> None:
        self.__kode_solusi: str = str(kode_solusi).strip().upper()
        self.__kode_kriteria: str = str(kode_kriteria).strip().upper()
        self.__cf_pakar: float = 0.0
        self.cf_pakar = cf_pakar  # Validasi setter

    @property
    def kode_solusi(self) -> str:
        """Getter kode solusi konklusi (misal: JUR01 atau KAR01)."""
        return self.__kode_solusi

    @kode_solusi.setter
    def kode_solusi(self, nilai: str) -> None:
        """Setter kode solusi."""
        if not nilai or not str(nilai).strip():
            raise ValueError("Kode solusi tidak boleh kosong!")
        self.__kode_solusi = str(nilai).strip().upper()

    @property
    def kode_kriteria(self) -> str:
        """Getter kode kriteria premis (misal: K01)."""
        return self.__kode_kriteria

    @kode_kriteria.setter
    def kode_kriteria(self, nilai: str) -> None:
        """Setter kode kriteria."""
        if not nilai or not str(nilai).strip():
            raise ValueError("Kode kriteria tidak boleh kosong!")
        self.__kode_kriteria = str(nilai).strip().upper()

    @property
    def cf_pakar(self) -> float:
        """Getter nilai CF Pakar untuk aturan ini."""
        return self.__cf_pakar

    @cf_pakar.setter
    def cf_pakar(self, nilai: float) -> None:
        """Setter bobot CF pakar dengan validasi rentang [0.0, 1.0]."""
        try:
            val = float(nilai)
        except (ValueError, TypeError):
            raise TypeError("Nilai CF pakar harus berupa angka numerik!")
        
        if not (0.0 <= val <= 1.0):
            raise ValueError(f"Nilai CF pakar harus dalam rentang 0.0 - 1.0, diterima: {val}")
        self.__cf_pakar = round(val, 4)

    def ke_dict(self) -> Dict[str, Any]:
        """Konversi objek Aturan ke format dictionary."""
        return {
            "kode_solusi": self.__kode_solusi,
            "kode_kriteria": self.__kode_kriteria,
            "cf_pakar": self.__cf_pakar
        }

    @classmethod
    def dari_dict(cls, data: Dict[str, Any]) -> "Aturan":
        """Factory method memuat instance Aturan dari dictionary."""
        return cls(
            kode_solusi=data.get("kode_solusi", ""),
            kode_kriteria=data.get("kode_kriteria", ""),
            cf_pakar=float(data.get("cf_pakar", 0.0))
        )

    def __str__(self) -> str:
        return f"IF {self.__kode_kriteria} THEN {self.__kode_solusi} (CF Pakar={self.__cf_pakar})"

    def __repr__(self) -> str:
        return f"Aturan({self.__kode_kriteria} -> {self.__kode_solusi}, cf={self.__cf_pakar})"
