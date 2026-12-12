"""
Unit & Integration Tests untuk Proyek Sistem Pakar PBO.
Menguji Struktur Data Manual, Model OOP (Abstraksi, Polimorfisme, Enkapsulasi),
Basis Pengetahuan (CRUD & Method Overloading), dan Mesin Inferensi Certainty Factor.
"""

import os
import tempfile
import unittest

from basis_pengetahuan.basis_pengetahuan import BasisPengetahuan
from mesin_inferensi.mesin_inferensi import MesinCertaintyFactor
from model.aturan import Aturan
from model.entitas_pakar import EntitasPakar, IDiagnosable
from model.jurusan_kuliah import JurusanKuliah
from model.kriteria import Kriteria
from model.peminatan_karier import PeminatanKarier
from struktur_data.daftar_berantai_manual import DaftarBerantaiManual
from struktur_data.tumpukan_manual import TumpukanManual


class TestStrukturDataManual(unittest.TestCase):
    def test_tumpukan_manual_lifo_dan_underflow(self) -> None:
        stack = TumpukanManual()
        self.assertTrue(stack.apakah_kosong())
        stack.push("A")
        stack.push("B")
        self.assertEqual(stack.ukuran, 2)
        self.assertEqual(stack.peek(), "B")
        self.assertEqual(stack.pop(), "B")
        self.assertEqual(stack.pop(), "A")
        self.assertTrue(stack.apakah_kosong())
        with self.assertRaises(IndexError):
            stack.pop()

    def test_daftar_berantai_manual_operasi(self) -> None:
        ll = DaftarBerantaiManual()
        ll.sisip_belakang("Sesi 1")
        ll.sisip_belakang("Sesi 2")
        ll.sisip_depan("Sesi 0")
        self.assertEqual(ll.jumlah, 3)
        self.assertEqual(ll.ambil_semua(), ["Sesi 0", "Sesi 1", "Sesi 2"])
        self.assertEqual(ll.cari(lambda x: "2" in x), "Sesi 2")
        self.assertIsNone(ll.cari(lambda x: "99" in x))


class TestModelOOP(unittest.TestCase):
    def test_polimorfisme_dan_abstraksi(self) -> None:
        jur = JurusanKuliah("JUR99", "Teknik Informatika", "Deskripsi", ["Algoritma"])
        kar = PeminatanKarier("KAR99", "Backend Dev", "Deskripsi", "Startup", ["AWS"], "8jt", ["Python"])

        koleksi: list[EntitasPakar] = [jur, kar]
        for entitas in koleksi:
            self.assertIsInstance(entitas, IDiagnosable)
            skor = entitas.hitung_kepastian(0.8765)
            self.assertAlmostEqual(skor, 0.8765)
            teks = entitas.tampilkan_solusi()
            self.assertIn(entitas.kode, teks)

    def test_realization_interface_dan_overriding_spesifik(self) -> None:
        self.assertTrue(issubclass(EntitasPakar, IDiagnosable))
        with self.assertRaises(TypeError):
            EntitasPakar("X01", "Abstrak")

        jur = JurusanKuliah("JUR99", "Teknik Informatika")
        kar = PeminatanKarier("KAR99", "Backend Dev")
        self.assertEqual(jur.hitung_kepastian(0.7), kar.hitung_kepastian(0.7))
        self.assertEqual(jur.tingkat_kesesuaian, "Sesuai")
        self.assertEqual(kar.tingkat_kesiapan, "Potensial, perlu penguatan skill")
        jur.hitung_kepastian(0.45)
        kar.hitung_kepastian(0.45)
        self.assertEqual(jur.tingkat_kesesuaian, "Cukup Sesuai")
        self.assertEqual(kar.tingkat_kesiapan, "Tahap Eksplorasi")

    def test_validasi_enkapsulasi_cf(self) -> None:
        with self.assertRaises(ValueError):
            Kriteria("K99", "Tes", "Minat", 1.5, "Tanya?")
        with self.assertRaises(ValueError):
            Aturan("JUR01", "K01", -0.2)


class TestBasisPengetahuanDanMesin(unittest.TestCase):
    def setUp(self) -> None:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.path_json = os.path.join(base_dir, "data", "basis_pengetahuan.json")
        self.basis = BasisPengetahuan(path_json=self.path_json)
        self.mesin = MesinCertaintyFactor(basis=self.basis)

    def test_muat_data_dan_method_overloading(self) -> None:
        self.assertEqual(len(self.basis.ambil_semua_kriteria()), 15)
        self.assertEqual(len(self.basis.ambil_semua_solusi()), 10)
        self.assertEqual(len(self.basis.ambil_semua_aturan()), 35)

        # Overload 1: cari_kriteria(kode)
        k1 = self.basis.cari_kriteria("K01")
        self.assertIsNotNone(k1)
        self.assertEqual(k1.kode, "K01")

        # Overload 2: cari_kriteria(kata_kunci, bobot_min)
        hasil_minat = self.basis.cari_kriteria("Minat", 0.85)
        self.assertTrue(len(hasil_minat) >= 1)
        for item in hasil_minat:
            self.assertGreaterEqual(item.bobot_pakar, 0.85)

    def test_crud_dan_simpan_json(self) -> None:
        krit_baru = Kriteria("K99", "Uji Coba", "Minat", 0.7, "Pertanyaan uji?")
        self.basis.tambah_kriteria(krit_baru)
        self.assertIsNotNone(self.basis.cari_kriteria("K99"))

        self.basis.ubah_kriteria("K99", bobot_pakar=0.9)
        self.assertAlmostEqual(self.basis.cari_kriteria("K99").bobot_pakar, 0.9)

        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tmp:
            tmp_path = tmp.name
        try:
            self.basis.simpan_ke_json(tmp_path)
            basis_muat = BasisPengetahuan(path_json=tmp_path)
            self.assertIsNotNone(basis_muat.cari_kriteria("K99"))
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)

        self.basis.hapus_kriteria("K99")
        self.assertIsNone(self.basis.cari_kriteria("K99"))

    def test_inferensi_cf_undo_dan_riwayat(self) -> None:
        self.mesin.mulai_sesi_baru()
        self.mesin.catat_jawaban("K01", 1.0)
        self.mesin.catat_jawaban("K02", 0.8)
        self.assertEqual(self.mesin.jumlah_langkah_undo, 2)

        # Undo K02
        batal = self.mesin.undo_jawaban()
        self.assertEqual(batal, ("K02", 0.8))
        self.assertNotIn("K02", self.mesin.fakta_aktif)

        self.mesin.catat_jawaban("K06", 0.8)
        hasil = self.mesin.proses_inferensi()
        self.assertTrue(len(hasil) == 10)
        self.assertGreater(hasil[0].skor_cf_terhitung, 0.0)

        catatan = self.mesin.simpan_ke_riwayat("Andi", hasil)
        self.assertEqual(self.mesin.jumlah_riwayat, 1)
        self.assertEqual(self.mesin.cari_riwayat_by_id(catatan.id_sesi).nama_pengguna, "Andi")


if __name__ == "__main__":
    unittest.main()
