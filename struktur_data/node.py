"""
Modul Node Struktur Data Manual
Digunakan oleh TumpukanManual (Stack) dan DaftarBerantaiManual (Linked List).
"""

from typing import Any, Optional


class Node:
    """
    Kelas Node dasar untuk representasi simpul pada struktur data berantai.
    Menggunakan enkapsulasi untuk data dan penunjuk simpul berikutnya.
    """

    def __init__(self, data: Any, berikutnya: Optional["Node"] = None) -> None:
        self.__data: Any = data
        self.__berikutnya: Optional["Node"] = berikutnya

    @property
    def data(self) -> Any:
        """Getter data simpul."""
        return self.__data

    @data.setter
    def data(self, nilai: Any) -> None:
        """Setter data simpul."""
        self.__data = nilai

    @property
    def berikutnya(self) -> Optional["Node"]:
        """Getter referensi ke simpul berikutnya."""
        return self.__berikutnya

    @berikutnya.setter
    def berikutnya(self, node: Optional["Node"]) -> None:
        """Setter referensi ke simpul berikutnya."""
        self.__berikutnya = node

    def __repr__(self) -> str:
        return f"Node(data={self.__data})"
