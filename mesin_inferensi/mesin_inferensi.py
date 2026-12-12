"""
Modul Mesin Inferensi (Inference Engine)
Menerapkan:
- Abstraksi: MesinInferensi (Abstract Class)
- Polimorfisme: Dynamic Method Dispatch pada EntitasPakar (JurusanKuliah & PeminatanKarier)
- Metode Inferensi: Certainty Factor (CF)
- Struktur Data Manual:
  * TumpukanManual (Stack) untuk fitur Undo jawaban konsultasi
  * DaftarBerantaiManual (Linked List) untuk penyimpanan riwayat hasil konsultasi
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional, Tuple

from basis_pengetahuan.basis_pengetahuan import BasisPengetahuan
from model.entitas_pakar import EntitasPakar
from model.jurusan_kuliah import JurusanKuliah
from model.peminatan_karier import PeminatanKarier
from struktur_data.daftar_berantai_manual import DaftarBerantaiManual
from struktur_data.tumpukan_manual import TumpukanManual


@dataclass
class HasilKonsultasi:
    """Menyimpan ringkasan hasil satu sesi konsultasi pengguna."""

    id_sesi: int
    nama_pengguna: str
    waktu: str
    fakta_user: Dict[str, float]
    rekomendasi_jurusan: List[Tuple[str, str, float]] = field(default_factory=list)
    rekomendasi_karier: List[Tuple[str, str, float]] = field(default_factory=list)


class MesinInferensi(ABC):
    """
    Abstract Class MesinInferensi.
    Mendefinisikan kerangka kerja mesin inferensi sistem pakar.
    """

    def __init__(self, basis: BasisPengetahuan) -> None:
        self._basis: BasisPengetahuan = basis

    @property
    def basis(self) -> BasisPengetahuan:
        """Getter referensi BasisPengetahuan."""
        return self._basis

    @abstractmethod
    def proses_inferensi(self, fakta_user: Dict[str, float]) -> List[EntitasPakar]:
        """Menghitung skor kepastian seluruh entitas solusi berdasarkan fakta pengguna."""
        pass


class MesinCertaintyFactor(MesinInferensi):
    """
    Implementasi konkret MesinInferensi menggunakan metode Certainty Factor (CF).
    Mengelola Stack Undo (TumpukanManual) dan Riwayat Sesi (DaftarBerantaiManual).
    """

    def __init__(self, basis: BasisPengetahuan) -> None:
        super().__init__(basis)
        self.__fakta_aktif: Dict[str, float] = {}
        self.__tumpukan_undo: TumpukanManual = TumpukanManual()
        self.__riwayat_konsultasi: DaftarBerantaiManual = DaftarBerantaiManual()
        self.__penghitung_sesi: int = 0

    @property
    def fakta_aktif(self) -> Dict[str, float]:
        """Getter salinan fakta jawaban user pada sesi aktif."""
        return dict(self.__fakta_aktif)

    @property
    def jumlah_langkah_undo(self) -> int:
        """Mengembalikan jumlah jawaban yang dapat di-undo."""
        return self.__tumpukan_undo.ukuran

    @property
    def jumlah_riwayat(self) -> int:
        """Mengembalikan jumlah sesi konsultasi yang tersimpan di Linked List."""
        return self.__riwayat_konsultasi.jumlah

    def mulai_sesi_baru(self) -> None:
        """Mengatur ulang fakta aktif dan tumpukan Undo untuk sesi konsultasi baru."""
        self.__fakta_aktif.clear()
        self.__tumpukan_undo.bersihkan()

    def catat_jawaban(self, kode_kriteria: str, cf_user: float) -> None:
        """
        Mencatat jawaban pengguna ke dalam map fakta aktif
        dan mendorongnya ke TumpukanManual (Stack) untuk mendukung fitur Undo.
        """
        val = float(cf_user)
        if not (0.0 <= val <= 1.0):
            raise ValueError(f"Nilai CF user harus antara 0.0 - 1.0, diterima: {val}")

        kode_norm = kode_kriteria.strip().upper()
        self.__fakta_aktif[kode_norm] = round(val, 4)
        self.__tumpukan_undo.push((kode_norm, round(val, 4)))

    def undo_jawaban(self) -> Optional[Tuple[str, float]]:
        """
        Membatalkan jawaban terakhir menggunakan operasi Pop pada TumpukanManual (Stack).
        Mengembalikan tuple (kode_kriteria, cf_user_sebelumnya) atau None jika kosong.
        """
        if self.__tumpukan_undo.apakah_kosong():
            return None

        kode_kriteria, cf_lama = self.__tumpukan_undo.pop()
        self.__fakta_aktif.pop(kode_kriteria, None)
        return (kode_kriteria, cf_lama)

    @staticmethod
    def gabung_cf(cf1: float, cf2: float) -> float:
        """
        Rumus kombinasi Certainty Factor untuk dua bukti searah (positif):
        CF_combine = CF1 + CF2 * (1 - CF1)
        """
        return cf1 + cf2 * (1.0 - cf1)

    def proses_inferensi(self, fakta_user: Optional[Dict[str, float]] = None) -> List[EntitasPakar]:
        """
        Menghitung nilai Certainty Factor untuk setiap entitas solusi
        secara polimorfik (Dynamic Method Dispatch pada EntitasPakar).
        """
        fakta = fakta_user if fakta_user is not None else self.__fakta_aktif
        daftar_solusi = self._basis.ambil_semua_solusi()

        for entitas in daftar_solusi:
            aturan_terkait = self._basis.ambil_aturan_by_solusi(entitas.kode)
            cf_kombinasi = 0.0

            for aturan in aturan_terkait:
                cf_user = fakta.get(aturan.kode_kriteria, 0.0)
                if cf_user > 0.0:
                    cf_rule = aturan.cf_pakar * cf_user
                    if cf_kombinasi == 0.0:
                        cf_kombinasi = cf_rule
                    else:
                        cf_kombinasi = self.gabung_cf(cf_kombinasi, cf_rule)

            # Dynamic Method Dispatch: memanggil hitung_kepastian spesifik subclass
            entitas.hitung_kepastian(cf_kombinasi)

        daftar_solusi.sort(key=lambda e: getattr(e, "skor_cf_terhitung", 0.0), reverse=True)
        return daftar_solusi

    def simpan_ke_riwayat(
        self, nama_pengguna: str, hasil_terurut: List[EntitasPakar]
    ) -> HasilKonsultasi:
        """
        Menyimpan hasil akhir konsultasi ke DaftarBerantaiManual (Linked List).
        """
        self.__penghitung_sesi += 1
        jurusan_top: List[Tuple[str, str, float]] = []
        karier_top: List[Tuple[str, str, float]] = []

        for entitas in hasil_terurut:
            skor = getattr(entitas, "skor_cf_terhitung", 0.0)
            if isinstance(entitas, JurusanKuliah):
                jurusan_top.append((entitas.kode, entitas.nama, skor))
            elif isinstance(entitas, PeminatanKarier):
                karier_top.append((entitas.kode, entitas.nama, skor))

        catatan = HasilKonsultasi(
            id_sesi=self.__penghitung_sesi,
            nama_pengguna=nama_pengguna.strip() or "Pengguna",
            waktu=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            fakta_user=dict(self.__fakta_aktif),
            rekomendasi_jurusan=jurusan_top,
            rekomendasi_karier=karier_top,
        )
        self.__riwayat_konsultasi.sisip_belakang(catatan)
        return catatan

    def ambil_semua_riwayat(self) -> List[HasilKonsultasi]:
        """Mengembalikan seluruh riwayat sesi dari DaftarBerantaiManual."""
        return self.__riwayat_konsultasi.ambil_semua()

    def cari_riwayat_by_id(self, id_sesi: int) -> Optional[HasilKonsultasi]:
        """Mencari riwayat sesi berdasarkan ID menggunakan metode cari() Linked List."""
        return self.__riwayat_konsultasi.cari(lambda item: item.id_sesi == id_sesi)
