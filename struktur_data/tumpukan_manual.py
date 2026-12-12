"""
Modul TumpukanManual (Stack) Berbasis Objek Node
Digunakan untuk navigasi Undo jawaban konsultasi pengguna.
Menerapkan prinsip LIFO (Last-In-First-Out) murni tanpa list bawaan Python.
"""

from typing import Any, Iterator, Optional
from struktur_data.node import Node


class TumpukanManual:
    """
    Struktur Data Stack (Tumpukan) manual berbasis singly-linked node.
    Memenuhi spesifikasi OOP Struktur Data Mandiri untuk fitur Undo.
    """

    def __init__(self) -> None:
        self.__puncak: Optional[Node] = None
        self.__ukuran: int = 0

    @property
    def ukuran(self) -> int:
        """Mengembalikan jumlah elemen dalam tumpukan."""
        return self.__ukuran

    def apakah_kosong(self) -> bool:
        """Memeriksa apakah tumpukan dalam keadaan kosong."""
        return self.__puncak is None

    def push(self, elemen: Any) -> None:
        """
        Menambahkan elemen baru ke puncak tumpukan (Push).
        Kompleksitas: O(1).
        """
        node_baru = Node(data=elemen, berikutnya=self.__puncak)
        self.__puncak = node_baru
        self.__ukuran += 1

    def pop(self) -> Any:
        """
        Mengambil dan menghapus elemen dari puncak tumpukan (Pop).
        Kompleksitas: O(1).
        Membangkitkan IndexError jika tumpukan kosong.
        """
        if self.apakah_kosong():
            raise IndexError("Operasi Pop gagal: Tumpukan kosong (Stack Underflow)!")
        
        node_terambil = self.__puncak
        assert node_terambil is not None
        self.__puncak = node_terambil.berikutnya
        self.__ukuran -= 1
        return node_terambil.data

    def peek(self) -> Any:
        """
        Melihat elemen pada puncak tumpukan tanpa menghapusnya (Peek).
        Kompleksitas: O(1).
        Membangkitkan IndexError jika tumpukan kosong.
        """
        if self.apakah_kosong():
            raise IndexError("Operasi Peek gagal: Tumpukan kosong!")
        assert self.__puncak is not None
        return self.__puncak.data

    def bersihkan(self) -> None:
        """Mengosongkan seluruh isi tumpukan."""
        self.__puncak = None
        self.__ukuran = 0

    def __len__(self) -> int:
        return self.__ukuran

    def __iter__(self) -> Iterator[Any]:
        """Iterasi elemen dari puncak ke dasar."""
        saat_ini = self.__puncak
        while saat_ini is not None:
            yield saat_ini.data
            saat_ini = saat_ini.berikutnya

    def __repr__(self) -> str:
        return f"TumpukanManual(ukuran={self.__ukuran}, teratas={self.peek() if not self.apakah_kosong() else None})"
