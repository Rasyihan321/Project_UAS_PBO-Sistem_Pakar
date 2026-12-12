"""
Modul Basis Pengetahuan (Knowledge Base)
Mengelola koleksi Kriteria, Solusi (JurusanKuliah & PeminatanKarier), dan Aturan (Rules).
Menerapkan:
- Built-in Collections: Dict (Map) & List
- Polimorfisme Koleksi: Dict[str, EntitasPakar] menampung JurusanKuliah dan PeminatanKarier
- Method Overloading: cari_kriteria(kode) vs cari_kriteria(kata_kunci, bobot_min)
- Persistensi JSON (muat_dari_json & simpan_ke_json)
"""

import json
import os
from typing import Dict, List, Optional, Union, overload

from model.aturan import Aturan
from model.entitas_pakar import EntitasPakar
from model.jurusan_kuliah import JurusanKuliah
from model.kriteria import Kriteria
from model.peminatan_karier import PeminatanKarier


class BasisPengetahuan:
    """
    Kelas pengelola basis pengetahuan sistem pakar.
    Menyediakan operasi CRUD untuk Kriteria, Solusi, dan Aturan,
    serta persistensi ke berkas JSON.
    """

    def __init__(self, path_json: str = "data/basis_pengetahuan.json") -> None:
        self.__path_json: str = path_json
        self.__peta_kriteria: Dict[str, Kriteria] = {}
        self.__peta_solusi: Dict[str, EntitasPakar] = {}
        self.__daftar_aturan: List[Aturan] = []

        if os.path.exists(self.__path_json):
            self.muat_dari_json()

    @property
    def path_json(self) -> str:
        """Getter lokasi berkas JSON basis pengetahuan."""
        return self.__path_json

    @property
    def peta_kriteria(self) -> Dict[str, Kriteria]:
        """Getter salinan dictionary kriteria."""
        return dict(self.__peta_kriteria)

    @property
    def peta_solusi(self) -> Dict[str, EntitasPakar]:
        """Getter salinan dictionary entitas solusi (polimorfik EntitasPakar)."""
        return dict(self.__peta_solusi)

    @property
    def daftar_aturan(self) -> List[Aturan]:
        """Getter salinan list aturan."""
        return list(self.__daftar_aturan)

    # =========================================================================
    # PERSISTENSI JSON
    # =========================================================================

    def muat_dari_json(self, path_file: Optional[str] = None) -> None:
        """Memuat kriteria, jurusan, karier, dan aturan dari file JSON."""
        target = path_file or self.__path_json
        with open(target, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.__peta_kriteria.clear()
        self.__peta_solusi.clear()
        self.__daftar_aturan.clear()

        for item in data.get("kriteria", []):
            k = Kriteria.dari_dict(item)
            self.__peta_kriteria[k.kode] = k

        for item in data.get("jurusan", []):
            j = JurusanKuliah.dari_dict(item)
            self.__peta_solusi[j.kode] = j

        for item in data.get("karier", []):
            kr = PeminatanKarier.dari_dict(item)
            self.__peta_solusi[kr.kode] = kr

        for item in data.get("aturan", []):
            a = Aturan.dari_dict(item)
            self.__daftar_aturan.append(a)

    def simpan_ke_json(self, path_file: Optional[str] = None) -> None:
        """Menyimpan seluruh basis pengetahuan saat ini ke file JSON."""
        target = path_file or self.__path_json
        os.makedirs(os.path.dirname(target) or ".", exist_ok=True)

        jurusan_list = []
        karier_list = []
        for entitas in self.__peta_solusi.values():
            if isinstance(entitas, JurusanKuliah):
                jurusan_list.append(entitas.ke_dict())
            elif isinstance(entitas, PeminatanKarier):
                karier_list.append(entitas.ke_dict())

        payload = {
            "kriteria": [k.ke_dict() for k in self.__peta_kriteria.values()],
            "jurusan": jurusan_list,
            "karier": karier_list,
            "aturan": [a.ke_dict() for a in self.__daftar_aturan],
        }

        with open(target, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)

    # =========================================================================
    # METHOD OVERLOADING: cari_kriteria
    # =========================================================================

    @overload
    def cari_kriteria(self, kode: str) -> Optional[Kriteria]:
        ...

    @overload
    def cari_kriteria(self, kata_kunci: str, bobot_min: float) -> List[Kriteria]:
        ...

    def cari_kriteria(
        self, kata_atau_kode: str, bobot_min: Optional[float] = None
    ) -> Union[Optional[Kriteria], List[Kriteria]]:
        """
        [METHOD OVERLOADING]
        - 1 parameter: cari_kriteria(kode) -> mencari satu Kriteria berdasarkan kode persis.
        - 2 parameter: cari_kriteria(kata_kunci, bobot_min) -> mencari daftar Kriteria
          yang nama/kategorinya mengandung kata_kunci dan bobot_pakar >= bobot_min.
        """
        kunci = str(kata_atau_kode).strip()
        if bobot_min is None:
            return self.__peta_kriteria.get(kunci.upper())

        batas_bobot = float(bobot_min)
        kunci_lower = kunci.lower()
        hasil: List[Kriteria] = []
        for kriteria in self.__peta_kriteria.values():
            cocok_teks = (
                kunci_lower in kriteria.nama.lower()
                or kunci_lower in kriteria.kategori.lower()
                or kunci_lower in kriteria.kode.lower()
            )
            if cocok_teks and kriteria.bobot_pakar >= batas_bobot:
                hasil.append(kriteria)
        return hasil

    # =========================================================================
    # CRUD KRITERIA
    # =========================================================================

    def ambil_semua_kriteria(self) -> List[Kriteria]:
        """Mengembalikan daftar seluruh objek Kriteria."""
        return list(self.__peta_kriteria.values())

    def tambah_kriteria(self, kriteria: Kriteria) -> None:
        """Menambahkan kriteria baru ke basis pengetahuan."""
        if kriteria.kode in self.__peta_kriteria:
            raise ValueError(f"Kriteria dengan kode '{kriteria.kode}' sudah ada!")
        self.__peta_kriteria[kriteria.kode] = kriteria

    def ubah_kriteria(
        self,
        kode: str,
        nama: Optional[str] = None,
        kategori: Optional[str] = None,
        bobot_pakar: Optional[float] = None,
        pertanyaan: Optional[str] = None,
    ) -> Kriteria:
        """Memperbarui atribut kriteria yang sudah ada."""
        kode_norm = kode.strip().upper()
        if kode_norm not in self.__peta_kriteria:
            raise KeyError(f"Kriteria '{kode_norm}' tidak ditemukan!")

        k = self.__peta_kriteria[kode_norm]
        if nama is not None:
            k.nama = nama
        if kategori is not None:
            k.kategori = kategori
        if bobot_pakar is not None:
            k.bobot_pakar = bobot_pakar
        if pertanyaan is not None:
            k.pertanyaan = pertanyaan
        return k

    def hapus_kriteria(self, kode: str) -> Kriteria:
        """Menghapus kriteria beserta aturan yang merujuk ke kriteria tersebut."""
        kode_norm = kode.strip().upper()
        if kode_norm not in self.__peta_kriteria:
            raise KeyError(f"Kriteria '{kode_norm}' tidak ditemukan!")

        terhapus = self.__peta_kriteria.pop(kode_norm)
        self.__daftar_aturan = [
            a for a in self.__daftar_aturan if a.kode_kriteria != kode_norm
        ]
        return terhapus

    # =========================================================================
    # CRUD SOLUSI (JurusanKuliah & PeminatanKarier - Polimorfik EntitasPakar)
    # =========================================================================

    def ambil_semua_solusi(self) -> List[EntitasPakar]:
        """Mengembalikan daftar seluruh entitas solusi (Jurusan & Karier)."""
        return list(self.__peta_solusi.values())

    def cari_solusi(self, kode: str) -> Optional[EntitasPakar]:
        """Mencari entitas solusi berdasarkan kode."""
        return self.__peta_solusi.get(kode.strip().upper())

    def tambah_solusi(self, entitas: EntitasPakar) -> None:
        """Menambahkan objek JurusanKuliah atau PeminatanKarier."""
        if entitas.kode in self.__peta_solusi:
            raise ValueError(f"Solusi dengan kode '{entitas.kode}' sudah ada!")
        self.__peta_solusi[entitas.kode] = entitas

    def ubah_solusi(
        self,
        kode: str,
        nama: Optional[str] = None,
        deskripsi: Optional[str] = None,
    ) -> EntitasPakar:
        """Memperbarui nama dan/atau deskripsi entitas solusi."""
        kode_norm = kode.strip().upper()
        if kode_norm not in self.__peta_solusi:
            raise KeyError(f"Solusi '{kode_norm}' tidak ditemukan!")

        entitas = self.__peta_solusi[kode_norm]
        if nama is not None:
            entitas.nama = nama
        if deskripsi is not None:
            entitas.deskripsi = deskripsi
        return entitas

    def hapus_solusi(self, kode: str) -> EntitasPakar:
        """Menghapus entitas solusi beserta seluruh aturan terkait."""
        kode_norm = kode.strip().upper()
        if kode_norm not in self.__peta_solusi:
            raise KeyError(f"Solusi '{kode_norm}' tidak ditemukan!")

        terhapus = self.__peta_solusi.pop(kode_norm)
        self.__daftar_aturan = [
            a for a in self.__daftar_aturan if a.kode_solusi != kode_norm
        ]
        return terhapus

    # =========================================================================
    # CRUD ATURAN (RULES)
    # =========================================================================

    def ambil_semua_aturan(self) -> List[Aturan]:
        """Mengembalikan daftar seluruh aturan pakar."""
        return list(self.__daftar_aturan)

    def ambil_aturan_by_solusi(self, kode_solusi: str) -> List[Aturan]:
        """Mengembalikan daftar aturan untuk satu kode solusi tertentu."""
        kode_norm = kode_solusi.strip().upper()
        return [a for a in self.__daftar_aturan if a.kode_solusi == kode_norm]

    def tambah_aturan(self, aturan: Aturan) -> None:
        """Menambahkan aturan baru setelah memvalidasi keberadaan kode solusi dan kriteria."""
        if aturan.kode_solusi not in self.__peta_solusi:
            raise KeyError(f"Kode solusi '{aturan.kode_solusi}' tidak terdaftar!")
        if aturan.kode_kriteria not in self.__peta_kriteria:
            raise KeyError(f"Kode kriteria '{aturan.kode_kriteria}' tidak terdaftar!")

        for a in self.__daftar_aturan:
            if (
                a.kode_solusi == aturan.kode_solusi
                and a.kode_kriteria == aturan.kode_kriteria
            ):
                raise ValueError(
                    f"Aturan ({aturan.kode_kriteria} -> {aturan.kode_solusi}) sudah ada!"
                )
        self.__daftar_aturan.append(aturan)

    def ubah_aturan(
        self, kode_solusi: str, kode_kriteria: str, cf_pakar_baru: float
    ) -> Aturan:
        """Memperbarui nilai bobot CF Pakar pada aturan tertentu."""
        sol = kode_solusi.strip().upper()
        krit = kode_kriteria.strip().upper()
        for a in self.__daftar_aturan:
            if a.kode_solusi == sol and a.kode_kriteria == krit:
                a.cf_pakar = cf_pakar_baru
                return a
        raise KeyError(f"Aturan ({krit} -> {sol}) tidak ditemukan!")

    def hapus_aturan(self, kode_solusi: str, kode_kriteria: str) -> Aturan:
        """Menghapus aturan berdasarkan pasangan kode_solusi dan kode_kriteria."""
        sol = kode_solusi.strip().upper()
        krit = kode_kriteria.strip().upper()
        for idx, a in enumerate(self.__daftar_aturan):
            if a.kode_solusi == sol and a.kode_kriteria == krit:
                return self.__daftar_aturan.pop(idx)
        raise KeyError(f"Aturan ({krit} -> {sol}) tidak ditemukan!")
