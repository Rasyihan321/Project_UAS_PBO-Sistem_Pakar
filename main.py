"""
Entry Point Aplikasi Sistem Pakar Pemilihan Jurusan Kuliah & Peminatan Karier IT.
"""

import os
from antarmuka.cli import AntarmukaCLI
from basis_pengetahuan.basis_pengetahuan import BasisPengetahuan
from mesin_inferensi.mesin_inferensi import MesinCertaintyFactor


def main() -> None:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    path_json = os.path.join(base_dir, "data", "basis_pengetahuan.json")

    basis = BasisPengetahuan(path_json=path_json)
    mesin = MesinCertaintyFactor(basis=basis)
    cli = AntarmukaCLI(basis=basis, mesin=mesin)
    cli.jalankan()


if __name__ == "__main__":
    main()
