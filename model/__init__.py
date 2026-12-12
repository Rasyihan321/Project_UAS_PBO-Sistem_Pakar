"""
Inisialisasi package model
Mengekspor EntitasPakar, IDiagnosable, Kriteria, JurusanKuliah, PeminatanKarier, dan Aturan.
"""

from model.entitas_pakar import EntitasPakar, IDiagnosable
from model.kriteria import Kriteria
from model.jurusan_kuliah import JurusanKuliah
from model.peminatan_karier import PeminatanKarier
from model.aturan import Aturan

__all__ = [
    "EntitasPakar",
    "IDiagnosable",
    "Kriteria",
    "JurusanKuliah",
    "PeminatanKarier",
    "Aturan"
]
