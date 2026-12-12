"""
Modul Model Solusi Konkret: PeminatanKarier
Menerapkan Pewarisan (Inheritance) dari EntitasPakar dan Implementasi IDiagnosable.
Mendemonstrasikan Method Overriding secara spesifik.
"""

from typing import Any, Dict, List, Optional
from model.entitas_pakar import EntitasPakar


class PeminatanKarier(EntitasPakar):
    """
    Subclass PeminatanKarier mewarisi EntitasPakar.
    Mengkhususkan entitas profesi industri teknologi informasi,
    lengkap dengan prospek, kisaran gaji, dan langkah belajar (road map).
    """

    def __init__(
        self,
        kode: str,
        nama: str,
        deskripsi: str = "",
        prospek_kerja: str = "",
        sertifikasi_rekomendasi: Optional[List[str]] = None,
        kisaran_gaji_entry: str = "",
        langkah_belajar: Optional[List[str]] = None
    ) -> None:
        super().__init__(kode=kode, nama=nama, deskripsi=deskripsi)
        self._prospek_kerja: str = str(prospek_kerja).strip()
        self._sertifikasi_rekomendasi: List[str] = sertifikasi_rekomendasi if sertifikasi_rekomendasi is not None else []
        self._kisaran_gaji_entry: str = str(kisaran_gaji_entry).strip()
        self._langkah_belajar: List[str] = langkah_belajar if langkah_belajar is not None else []
        self._tingkat_kesiapan: str = "Belum Dihitung"

    @property
    def prospek_kerja(self) -> str:
        """Getter prospek industri kerja."""
        return self._prospek_kerja

    @prospek_kerja.setter
    def prospek_kerja(self, nilai: str) -> None:
        """Setter prospek industri kerja."""
        self._prospek_kerja = str(nilai).strip()

    @property
    def sertifikasi_rekomendasi(self) -> List[str]:
        """Getter daftar sertifikasi profesional yang direkomendasikan."""
        return self._sertifikasi_rekomendasi

    @sertifikasi_rekomendasi.setter
    def sertifikasi_rekomendasi(self, daftar: List[str]) -> None:
        """Setter sertifikasi rekomendasi."""
        self._sertifikasi_rekomendasi = [str(x).strip() for x in daftar]

    @property
    def kisaran_gaji_entry(self) -> str:
        """Getter kisaran gaji fresh graduate."""
        return self._kisaran_gaji_entry

    @kisaran_gaji_entry.setter
    def kisaran_gaji_entry(self, nilai: str) -> None:
        """Setter kisaran gaji entry level."""
        self._kisaran_gaji_entry = str(nilai).strip()

    @property
    def langkah_belajar(self) -> List[str]:
        """Getter langkah belajar bertahap (roadmap)."""
        return self._langkah_belajar

    @langkah_belajar.setter
    def langkah_belajar(self, daftar: List[str]) -> None:
        """Setter langkah belajar bertahap."""
        self._langkah_belajar = [str(x).strip() for x in daftar]

    @property
    def tingkat_kesiapan(self) -> str:
        """Getter label kesiapan karier hasil hitung_kepastian()."""
        return self._tingkat_kesiapan

    def hitung_kepastian(self, nilai_cf: float) -> float:
        """
        [METHOD OVERRIDING 1] Menimpa method abstrak dari EntitasPakar.
        Khusus Peminatan Karier: menyimpan skor CF lalu menentukan tingkat
        kesiapan karier (skala 3 tingkat dengan ambang berbeda dari JurusanKuliah).
        """
        self._skor_cf_terhitung = self._batasi_cf(nilai_cf)
        if self._skor_cf_terhitung >= 0.75:
            self._tingkat_kesiapan = "Siap Didalami"
        elif self._skor_cf_terhitung >= 0.5:
            self._tingkat_kesiapan = "Potensial, perlu penguatan skill"
        else:
            self._tingkat_kesiapan = "Tahap Eksplorasi"
        return self._skor_cf_terhitung

    def tampilkan_solusi(self) -> str:
        """
        [METHOD OVERRIDING 2] Menimpa method abstrak untuk mencetak
        detail rekomendasi Jalur Karier IT beserta prospek kerja, gaji,
        sertifikasi industri, dan tahapan belajar praktis.
        """
        persen = round(self._skor_cf_terhitung * 100, 2)
        sertif_str = ", ".join(self._sertifikasi_rekomendasi) if self._sertifikasi_rekomendasi else "Sertifikasi Industri Terkait"
        garis = "=" * 65
        output = [
            garis,
            f"💼 REKOMENDASI KARIER IT: {self._nama} [{self._kode}]",
            f"📊 Derajat Keyakinan   : {persen}% (CF: {self._skor_cf_terhitung:.4f})",
            f"🧭 Tingkat Kesiapan    : {self._tingkat_kesiapan}",
            f"💰 Kisaran Gaji Awal   : {self._kisaran_gaji_entry}",
            f"📈 Prospek Karier      : {self._prospek_kerja}",
            f"📜 Sertifikasi Diakui  : {sertif_str}",
            f"📖 Deskripsi Peran     : {self._deskripsi}",
            "🚀 Rencana Langkah Belajar Strategis:"
        ]
        if self._langkah_belajar:
            for i, langkah in enumerate(self._langkah_belajar, 1):
                output.append(f"   {i}. {langkah}")
        else:
            output.append("   - Pelajari dasar teori dan portofolio industri.")
        output.append(garis)
        return "\n".join(output)

    def ke_dict(self) -> Dict[str, Any]:
        """[METHOD OVERRIDING 3] Serialisasi objek PeminatanKarier ke dictionary."""
        return {
            "kode": self._kode,
            "nama": self._nama,
            "deskripsi": self._deskripsi,
            "prospek_kerja": self._prospek_kerja,
            "sertifikasi_rekomendasi": self._sertifikasi_rekomendasi,
            "kisaran_gaji_entry": self._kisaran_gaji_entry,
            "langkah_belajar": self._langkah_belajar,
            "tipe": "PeminatanKarier"
        }

    @classmethod
    def dari_dict(cls, data: Dict[str, Any]) -> "PeminatanKarier":
        """Factory method memuat instance PeminatanKarier dari dictionary."""
        return cls(
            kode=data.get("kode", ""),
            nama=data.get("nama", ""),
            deskripsi=data.get("deskripsi", ""),
            prospek_kerja=data.get("prospek_kerja", ""),
            sertifikasi_rekomendasi=data.get("sertifikasi_rekomendasi", []),
            kisaran_gaji_entry=data.get("kisaran_gaji_entry", ""),
            langkah_belajar=data.get("langkah_belajar", [])
        )
