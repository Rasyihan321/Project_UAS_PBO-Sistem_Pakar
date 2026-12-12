"""
Modul Model Solusi Konkret: JurusanKuliah
Menerapkan Pewarisan (Inheritance) dari EntitasPakar dan Implementasi IDiagnosable.
Mendemonstrasikan Method Overriding secara spesifik.
"""

from typing import Any, Dict, List, Optional
from model.entitas_pakar import EntitasPakar


class JurusanKuliah(EntitasPakar):
    """
    Subclass JurusanKuliah mewarisi EntitasPakar.
    Mengkhususkan entitas program studi akademik pada perguruan tinggi.
    """

    def __init__(
        self,
        kode: str,
        nama: str,
        deskripsi: str = "",
        kurikulum_inti: Optional[List[str]] = None,
        akreditasi: str = "Unggul (A)",
        gelar: str = "S.Kom"
    ) -> None:
        super().__init__(kode=kode, nama=nama, deskripsi=deskripsi)
        self._kurikulum_inti: List[str] = kurikulum_inti if kurikulum_inti is not None else []
        self._akreditasi: str = str(akreditasi).strip()
        self._gelar: str = str(gelar).strip()
        self._tingkat_kesesuaian: str = "Belum Dihitung"

    @property
    def kurikulum_inti(self) -> List[str]:
        """Getter daftar kurikulum mata kuliah inti."""
        return self._kurikulum_inti

    @kurikulum_inti.setter
    def kurikulum_inti(self, daftar: List[str]) -> None:
        """Setter daftar kurikulum mata kuliah inti."""
        self._kurikulum_inti = [str(x).strip() for x in daftar]

    @property
    def akreditasi(self) -> str:
        """Getter peringkat akreditasi jurusan."""
        return self._akreditasi

    @akreditasi.setter
    def akreditasi(self, nilai: str) -> None:
        """Setter akreditasi jurusan."""
        self._akreditasi = str(nilai).strip()

    @property
    def gelar(self) -> str:
        """Getter gelar lulusan."""
        return self._gelar

    @gelar.setter
    def gelar(self, nilai: str) -> None:
        """Setter gelar lulusan."""
        self._gelar = str(nilai).strip()

    @property
    def tingkat_kesesuaian(self) -> str:
        """Getter label kesesuaian akademik hasil hitung_kepastian()."""
        return self._tingkat_kesesuaian

    def hitung_kepastian(self, nilai_cf: float) -> float:
        """
        [METHOD OVERRIDING 1] Menimpa method abstrak dari EntitasPakar.
        Khusus Jurusan Kuliah: menyimpan skor CF lalu menerjemahkannya menjadi
        tingkat kesesuaian akademik (skala 4 tingkat untuk calon mahasiswa).
        """
        self._skor_cf_terhitung = self._batasi_cf(nilai_cf)
        if self._skor_cf_terhitung >= 0.8:
            self._tingkat_kesesuaian = "Sangat Sesuai"
        elif self._skor_cf_terhitung >= 0.6:
            self._tingkat_kesesuaian = "Sesuai"
        elif self._skor_cf_terhitung >= 0.4:
            self._tingkat_kesesuaian = "Cukup Sesuai"
        else:
            self._tingkat_kesesuaian = "Kurang Sesuai"
        return self._skor_cf_terhitung

    def tampilkan_solusi(self) -> str:
        """
        [METHOD OVERRIDING 2] Menimpa method abstrak untuk mencetak
        detail rekomendasi Jurusan Kuliah beserta kurikulum dan akreditasi.
        """
        persen = round(self._skor_cf_terhitung * 100, 2)
        kurikulum_str = ", ".join(self._kurikulum_inti) if self._kurikulum_inti else "Umum"
        garis = "=" * 65
        output = [
            garis,
            f"🎓 REKOMENDASI JURUSAN : {self._nama} [{self._kode}]",
            f"📊 Derajat Keyakinan   : {persen}% (CF: {self._skor_cf_terhitung:.4f})",
            f"✅ Kesesuaian Akademik : {self._tingkat_kesesuaian}",
            f"🏅 Akreditasi / Gelar  : {self._akreditasi} | {self._gelar}",
            f"📝 Deskripsi Akademik  : {self._deskripsi}",
            f"📚 Mata Kuliah Inti    : {kurikulum_str}",
            garis
        ]
        return "\n".join(output)

    def ke_dict(self) -> Dict[str, Any]:
        """[METHOD OVERRIDING 3] Serialisasi objek JurusanKuliah ke dictionary."""
        return {
            "kode": self._kode,
            "nama": self._nama,
            "deskripsi": self._deskripsi,
            "kurikulum_inti": self._kurikulum_inti,
            "akreditasi": self._akreditasi,
            "gelar": self._gelar,
            "tipe": "JurusanKuliah"
        }

    @classmethod
    def dari_dict(cls, data: Dict[str, Any]) -> "JurusanKuliah":
        """Factory method memuat instance JurusanKuliah dari data dictionary."""
        return cls(
            kode=data.get("kode", ""),
            nama=data.get("nama", ""),
            deskripsi=data.get("deskripsi", ""),
            kurikulum_inti=data.get("kurikulum_inti", []),
            akreditasi=data.get("akreditasi", "Unggul (A)"),
            gelar=data.get("gelar", "S.Kom")
        )
