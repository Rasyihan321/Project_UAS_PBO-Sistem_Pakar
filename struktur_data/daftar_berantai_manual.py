"""
Modul DaftarBerantaiManual (Singly Linked List) Berbasis Objek Node
Digunakan untuk menyimpan riwayat hasil sesi konsultasi pakar.
Dikelola secara manual menggunakan relasi simpul (Node) tanpa list bawaan.
"""

from typing import Any, Callable, Iterator, List, Optional
from struktur_data.node import Node


class DaftarBerantaiManual:
    """
    Struktur Data Singly Linked List manual.
    Mendukung penambahan di akhir (append), pencarian, dan iterasi.
    """

    def __init__(self) -> None:
        self.__kepala: Optional[Node] = None
        self.__ekor: Optional[Node] = None
        self.__jumlah: int = 0

    @property
    def jumlah(self) -> int:
        """Mengembalikan jumlah elemen dalam linked list."""
        return self.__jumlah

    def apakah_kosong(self) -> bool:
        """Memeriksa apakah linked list kosong."""
        return self.__kepala is None

    def sisip_belakang(self, elemen: Any) -> None:
        """
        Menambahkan elemen di ujung akhir daftar (Append).
        Kompleksitas: O(1) karena menyimpan penunjuk ekor (tail).
        """
        node_baru = Node(data=elemen)
        if self.apakah_kosong():
            self.__kepala = node_baru
            self.__ekor = node_baru
        else:
            assert self.__ekor is not None
            self.__ekor.berikutnya = node_baru
            self.__ekor = node_baru
        self.__jumlah += 1

    def sisip_depan(self, elemen: Any) -> None:
        """
        Menambahkan elemen di awal daftar (Prepend).
        Kompleksitas: O(1).
        """
        node_baru = Node(data=elemen, berikutnya=self.__kepala)
        self.__kepala = node_baru
        if self.__ekor is None:
            self.__ekor = node_baru
        self.__jumlah += 1

    def ambil_semua(self) -> List[Any]:
        """Mengonversi isi linked list ke dalam list bawaan Python."""
        hasil = []
        saat_ini = self.__kepala
        while saat_ini is not None:
            hasil.append(saat_ini.data)
            saat_ini = saat_ini.berikutnya
        return hasil

    def cari(self, predikat: Callable[[Any], bool]) -> Optional[Any]:
        """Mencari elemen pertama yang memenuhi fungsi kriteria predikat."""
        saat_ini = self.__kepala
        while saat_ini is not None:
            if predikat(saat_ini.data):
                return saat_ini.data
            saat_ini = saat_ini.berikutnya
        return None

    def bersihkan(self) -> None:
        """Mengosongkan linked list."""
        self.__kepala = None
        self.__ekor = None
        self.__jumlah = 0

    def __len__(self) -> int:
        return self.__jumlah

    def __iter__(self) -> Iterator[Any]:
        """Generator untuk mendukung iterasi for loop (for item in daftar)."""
        saat_ini = self.__kepala
        while saat_ini is not None:
            yield saat_ini.data
            saat_ini = saat_ini.berikutnya

    def __repr__(self) -> str:
        return f"DaftarBerantaiManual(jumlah={self.__jumlah})"
