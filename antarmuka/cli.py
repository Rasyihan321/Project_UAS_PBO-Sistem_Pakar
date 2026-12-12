"""
Modul Antarmuka Pengguna Berbasis Konsol (CLI)
Memisahkan lapisan presentasi/UI dari logika mesin inferensi dan basis pengetahuan (SRP).
"""

from typing import Dict, List
from basis_pengetahuan.basis_pengetahuan import BasisPengetahuan
from mesin_inferensi.mesin_inferensi import MesinCertaintyFactor
from model.aturan import Aturan
from model.entitas_pakar import EntitasPakar
from model.jurusan_kuliah import JurusanKuliah
from model.kriteria import Kriteria
from model.peminatan_karier import PeminatanKarier


SKALA_CF: Dict[str, tuple[str, float]] = {
    "1": ("Tidak", 0.0),
    "2": ("Sedikit Yakin", 0.2),
    "3": ("Cukup Yakin", 0.4),
    "4": ("Yakin", 0.6),
    "5": ("Sangat Yakin", 0.8),
    "6": ("Pasti", 1.0),
}


class AntarmukaCLI:
    """Kelas antarmuka konsol untuk berinteraksi dengan Sistem Pakar."""

    def __init__(self, basis: BasisPengetahuan, mesin: MesinCertaintyFactor) -> None:
        self.__basis: BasisPengetahuan = basis
        self.__mesin: MesinCertaintyFactor = mesin

    @staticmethod
    def _garis(karakter: str = "=", panjang: int = 65) -> None:
        print(karakter * panjang)

    @staticmethod
    def _input_aman(prompt: str) -> str:
        try:
            return input(prompt).strip()
        except EOFError:
            raise SystemExit(0)

    def jalankan(self) -> None:
        """Loop utama menu aplikasi CLI."""
        while True:
            self._garis("=")
            print("  SISTEM PAKAR PEMILIHAN JURUSAN KULIAH & PEMINATAN KARIER IT")
            print("  Metode: Certainty Factor | Arsitektur OOP & Struktur Data")
            self._garis("=")
            print("1. Mulai Sesi Konsultasi / Diagnosis")
            print("2. Lihat Riwayat Hasil Konsultasi (Linked List)")
            print("3. Manajemen Basis Pengetahuan (Admin / Pakar)")
            print("0. Keluar")
            self._garis("-")

            pilihan = self._input_aman("Pilih menu [0-3]: ")
            if pilihan == "1":
                self.menu_konsultasi()
            elif pilihan == "2":
                self.menu_riwayat()
            elif pilihan == "3":
                self.menu_admin()
            elif pilihan == "0":
                print("\nTerima kasih telah menggunakan Sistem Pakar. Sampai jumpa!")
                break
            else:
                print("\n[!] Pilihan tidak valid. Silakan masukkan angka 0-3.")

    # =========================================================================
    # 1. SESI KONSULTASI & UNDO (STACK)
    # =========================================================================

    def menu_konsultasi(self) -> None:
        """Menjalankan sesi tanya-jawab interaktif dengan dukungan Undo (Stack)."""
        self._garis("=")
        print("  SESI KONSULTASI SISTEM PAKAR")
        self._garis("=")
        nama = self._input_aman("Masukkan Nama Anda (kosongkan untuk 'Pengguna'): ")
        if not nama:
            nama = "Pengguna"

        daftar_kriteria = self.__basis.ambil_semua_kriteria()
        if not daftar_kriteria:
            print("[!] Basis pengetahuan kriteria masih kosong.")
            return

        self.__mesin.mulai_sesi_baru()
        indeks = 0
        total = len(daftar_kriteria)

        print("\nPetunjuk Skala Keyakinan:")
        for k, (label, val) in SKALA_CF.items():
            print(f"  [{k}] {label} ({val})")
        print("  [U] Undo (kembali ke pertanyaan sebelumnya) | [Q] Batal\n")

        while indeks < total:
            kriteria = daftar_kriteria[indeks]
            print(f"[{indeks + 1}/{total}] ({kriteria.kode} - {kriteria.kategori})")
            teks_tanya = kriteria.pertanyaan or f"Apakah Anda memiliki kriteria: {kriteria.nama}?"
            print(f"  {teks_tanya}")
            jawab = self._input_aman("  Jawaban [1-6 / U / Q]: ").upper()

            if jawab == "Q":
                print("\n[!] Sesi konsultasi dibatalkan.")
                return
            elif jawab == "U":
                hasil_undo = self.__mesin.undo_jawaban()
                if hasil_undo is None:
                    print("  [!] Tidak ada jawaban sebelumnya untuk di-undo.\n")
                else:
                    indeks = max(0, indeks - 1)
                    print(f"  [<-] Undo berhasil untuk {hasil_undo[0]} (sebelumnya CF={hasil_undo[1]}).\n")
                continue
            elif jawab in SKALA_CF:
                label, nilai_cf = SKALA_CF[jawab]
                self.__mesin.catat_jawaban(kriteria.kode, nilai_cf)
                print(f"  [->] Tercatat: {label} (CF={nilai_cf})\n")
                indeks += 1
            else:
                print("  [!] Input tidak dikenali. Pilih 1-6, U, atau Q.\n")

        hasil_terurut = self.__mesin.proses_inferensi()
        self.__mesin.simpan_ke_riwayat(nama, hasil_terurut)
        self._tampilkan_hasil_diagnosis(nama, hasil_terurut)

    def _tampilkan_hasil_diagnosis(
        self, nama: str, hasil_terurut: List[EntitasPakar]
    ) -> None:
        """Menampilkan hasil rekomendasi teratas secara polimorfik."""
        self._garis("=")
        print(f"  HASIL REKOMENDASI UNTUK: {nama.upper()}")
        self._garis("=")

        jurusan = [e for e in hasil_terurut if isinstance(e, JurusanKuliah)]
        karier = [e for e in hasil_terurut if isinstance(e, PeminatanKarier)]

        print("\n>>> TOP REKOMENDASI JURUSAN KULIAH <<<")
        for entitas in jurusan[:2]:
            # Polimorfisme: memanggil tampilkan_solusi() milik JurusanKuliah
            print(entitas.tampilkan_solusi())

        print("\n>>> TOP REKOMENDASI PEMINATAN KARIER IT <<<")
        for entitas in karier[:2]:
            # Polimorfisme: memanggil tampilkan_solusi() milik PeminatanKarier
            print(entitas.tampilkan_solusi())

        print("\nRingkasan Semua Skor Certainty Factor:")
        for entitas in hasil_terurut:
            skor = getattr(entitas, "skor_cf_terhitung", 0.0)
            print(f"  - [{entitas.kode}] {entitas.nama:<35} : {skor * 100:6.2f}% (CF {skor:.4f})")
        print()

    # =========================================================================
    # 2. RIWAYAT KONSULTASI (LINKED LIST)
    # =========================================================================

    def menu_riwayat(self) -> None:
        """Menampilkan seluruh riwayat konsultasi dari DaftarBerantaiManual."""
        self._garis("=")
        print("  RIWAYAT HASIL KONSULTASI (LINKED LIST)")
        self._garis("=")
        semua = self.__mesin.ambil_semua_riwayat()
        if not semua:
            print("Belum ada riwayat konsultasi pada sesi program ini.\n")
            return

        for item in semua:
            top_jur = item.rekomendasi_jurusan[0] if item.rekomendasi_jurusan else ("-", "-", 0.0)
            top_kar = item.rekomendasi_karier[0] if item.rekomendasi_karier else ("-", "-", 0.0)
            print(
                f"#{item.id_sesi} | {item.waktu} | {item.nama_pengguna} | "
                f"Jurusan: {top_jur[1]} ({top_jur[2]*100:.1f}%) | "
                f"Karier: {top_kar[1]} ({top_kar[2]*100:.1f}%)"
            )
        print()

    # =========================================================================
    # 3. MANAJEMEN BASIS PENGETAHUAN (ADMIN / PAKAR)
    # =========================================================================

    def menu_admin(self) -> None:
        """Submenu CRUD Basis Pengetahuan dan demo Method Overloading."""
        while True:
            self._garis("-")
            print("  MANAJEMEN BASIS PENGETAHUAN (ADMIN / PAKAR)")
            self._garis("-")
            print("1. Tampilkan Semua Kriteria")
            print("2. Cari Kriteria (Method Overloading: Kode vs Kata Kunci + Bobot)")
            print("3. Tambah / Ubah / Hapus Kriteria")
            print("4. Tampilkan & Kelola Solusi (Jurusan & Karier)")
            print("5. Tampilkan & Kelola Aturan (Rules)")
            print("6. Simpan Basis Pengetahuan ke JSON")
            print("0. Kembali ke Menu Utama")

            pilih = self._input_aman("Pilih [0-6]: ")
            if pilih == "1":
                for k in self.__basis.ambil_semua_kriteria():
                    print(f"  {k}")
            elif pilih == "2":
                self._aksi_cari_kriteria()
            elif pilih == "3":
                self._aksi_crud_kriteria()
            elif pilih == "4":
                self._aksi_crud_solusi()
            elif pilih == "5":
                self._aksi_crud_aturan()
            elif pilih == "6":
                self.__basis.simpan_ke_json()
                print("[OK] Basis pengetahuan berhasil disimpan ke JSON.")
            elif pilih == "0":
                break
            else:
                print("[!] Pilihan tidak valid.")

    def _aksi_cari_kriteria(self) -> None:
        """Mendemonstrasikan pemanggilan Method Overloading cari_kriteria()."""
        print("\nMode Pencarian:")
        print("  1. Cari berdasarkan Kode (1 argumen)")
        print("  2. Cari berdasarkan Kata Kunci & Bobot Minimum (2 argumen)")
        mode = self._input_aman("Pilih [1-2]: ")

        if mode == "1":
            kode = self._input_aman("Masukkan kode kriteria (misal K01): ")
            hasil = self.__basis.cari_kriteria(kode)
            print(f"  Hasil: {hasil}" if hasil else "  [!] Kriteria tidak ditemukan.")
        elif mode == "2":
            kata = self._input_aman("Masukkan kata kunci nama/kategori: ")
            bobot_str = self._input_aman("Masukkan bobot pakar minimum (0.0 - 1.0): ")
            try:
                bobot = float(bobot_str)
            except ValueError:
                print("  [!] Bobot harus berupa angka.")
                return
            hasil_list = self.__basis.cari_kriteria(kata, bobot)
            if not hasil_list:
                print("  [!] Tidak ada kriteria yang cocok.")
            else:
                for k in hasil_list:
                    print(f"  - {k}")
        else:
            print("  [!] Mode tidak valid.")

    def _aksi_crud_kriteria(self) -> None:
        """Submenu tambah, ubah, dan hapus kriteria."""
        print("\nCRUD Kriteria: [1] Tambah  [2] Ubah  [3] Hapus  [0] Batal")
        aksi = self._input_aman("Pilih: ")
        try:
            if aksi == "1":
                kode = self._input_aman("Kode (misal K16): ")
                nama = self._input_aman("Nama kriteria: ")
                kategori = self._input_aman("Kategori (Minat/Nilai/Gaya Belajar): ")
                bobot = float(self._input_aman("Bobot pakar (0.0 - 1.0): "))
                tanya = self._input_aman("Teks pertanyaan: ")
                self.__basis.tambah_kriteria(Kriteria(kode, nama, kategori, bobot, tanya))
                print("[OK] Kriteria berhasil ditambahkan.")
            elif aksi == "2":
                kode = self._input_aman("Kode kriteria yang diubah: ")
                nama = self._input_aman("Nama baru (kosongkan jika tetap): ") or None
                kategori = self._input_aman("Kategori baru (kosongkan jika tetap): ") or None
                bobot_str = self._input_aman("Bobot baru 0.0-1.0 (kosongkan jika tetap): ")
                bobot = float(bobot_str) if bobot_str else None
                tanya = self._input_aman("Pertanyaan baru (kosongkan jika tetap): ") or None
                self.__basis.ubah_kriteria(kode, nama, kategori, bobot, tanya)
                print("[OK] Kriteria berhasil diperbarui.")
            elif aksi == "3":
                kode = self._input_aman("Kode kriteria yang dihapus: ")
                terhapus = self.__basis.hapus_kriteria(kode)
                print(f"[OK] Kriteria '{terhapus.kode}' berhasil dihapus.")
        except (ValueError, KeyError, TypeError) as err:
            print(f"[!] Gagal: {err}")

    def _aksi_crud_aturan(self) -> None:
        """Submenu lihat, tambah, ubah, dan hapus aturan pakar."""
        print("\nAturan: [1] Lihat Semua  [2] Tambah  [3] Ubah CF  [4] Hapus  [0] Batal")
        aksi = self._input_aman("Pilih: ")
        try:
            if aksi == "1":
                for a in self.__basis.ambil_semua_aturan():
                    print(f"  {a}")
            elif aksi == "2":
                sol = self._input_aman("Kode Solusi (misal JUR01 / KAR01): ")
                krit = self._input_aman("Kode Kriteria (misal K01): ")
                cf = float(self._input_aman("CF Pakar (0.0 - 1.0): "))
                self.__basis.tambah_aturan(Aturan(sol, krit, cf))
                print("[OK] Aturan berhasil ditambahkan.")
            elif aksi == "3":
                sol = self._input_aman("Kode Solusi: ")
                krit = self._input_aman("Kode Kriteria: ")
                cf = float(self._input_aman("CF Pakar baru (0.0 - 1.0): "))
                self.__basis.ubah_aturan(sol, krit, cf)
                print("[OK] CF aturan berhasil diperbarui.")
            elif aksi == "4":
                sol = self._input_aman("Kode Solusi: ")
                krit = self._input_aman("Kode Kriteria: ")
        except (ValueError, KeyError, TypeError) as err:
            print(f"[!] Gagal: {err}")

    @staticmethod
    def _pecah_daftar(teks: str) -> List[str]:
        """Mengubah input 'a, b, c' menjadi list ['a', 'b', 'c']."""
        return [x.strip() for x in teks.split(",") if x.strip()]

    def _aksi_crud_solusi(self) -> None:
        """Submenu lihat, tambah, ubah, dan hapus solusi (JurusanKuliah / PeminatanKarier)."""
        print("\nSolusi: [1] Lihat Semua  [2] Tambah  [3] Ubah  [4] Hapus  [0] Batal")
        aksi = self._input_aman("Pilih: ")
        try:
            if aksi == "1":
                for s in self.__basis.ambil_semua_solusi():
                    jenis = "Jurusan" if isinstance(s, JurusanKuliah) else "Karier"
                    print(f"  [{s.kode}] ({jenis}) {s.nama}")
            elif aksi == "2":
                jenis = self._input_aman("Jenis solusi [J] Jurusan / [K] Karier: ").upper()
                if jenis not in ("J", "K"):
                    print("[!] Jenis solusi tidak valid.")
                    return
                kode = self._input_aman("Kode (misal JUR06 / KAR06): ")
                nama = self._input_aman("Nama solusi: ")
                deskripsi = self._input_aman("Deskripsi: ")
                if not kode or not nama:
                    raise ValueError("Kode dan nama solusi tidak boleh kosong!")
                if jenis == "J":
                    kurikulum = self._pecah_daftar(self._input_aman("Mata kuliah inti (pisahkan koma): "))
                    akreditasi = self._input_aman("Akreditasi (kosongkan = Unggul (A)): ") or "Unggul (A)"
                    gelar = self._input_aman("Gelar lulusan (kosongkan = S.Kom): ") or "S.Kom"
                    entitas: EntitasPakar = JurusanKuliah(kode, nama, deskripsi, kurikulum, akreditasi, gelar)
                else:
                    prospek = self._input_aman("Prospek kerja: ")
                    sertifikasi = self._pecah_daftar(self._input_aman("Sertifikasi (pisahkan koma): "))
                    gaji = self._input_aman("Kisaran gaji awal: ")
                    langkah = self._pecah_daftar(self._input_aman("Langkah belajar (pisahkan koma): "))
                    entitas = PeminatanKarier(kode, nama, deskripsi, prospek, sertifikasi, gaji, langkah)
                self.__basis.tambah_solusi(entitas)
                print("[OK] Solusi berhasil ditambahkan. Tambahkan aturannya lewat menu 5.")
            elif aksi == "3":
                kode = self._input_aman("Kode solusi yang diubah: ")
                nama = self._input_aman("Nama baru (kosongkan jika tetap): ") or None
                deskripsi = self._input_aman("Deskripsi baru (kosongkan jika tetap): ") or None
                self.__basis.ubah_solusi(kode, nama, deskripsi)
                print("[OK] Solusi berhasil diperbarui.")
            elif aksi == "4":
                kode = self._input_aman("Kode solusi yang dihapus: ")
                terhapus = self.__basis.hapus_solusi(kode)
                print(f"[OK] Solusi '{terhapus.kode}' dan aturan terkaitnya berhasil dihapus.")
        except (ValueError, KeyError, TypeError) as err:
            print(f"[!] Gagal: {err}")
