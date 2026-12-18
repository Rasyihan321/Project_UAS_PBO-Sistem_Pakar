# Sistem Pakar Pemilihan Jurusan Kuliah dan Peminatan Karier IT

Proyek UAS gabungan mata kuliah Pemrograman Berbasis Objek dan Sistem Pakar, kelas 5F Informatika, Universitas Muhammadiyah Makassar.

Anggota kelompok:

- Andi Rasyihan Jawahir (105841111524)
- Muhammad Rafly Aprial Ridho (105841120324)
- Muhamad Pasyafatir Adiyat (105841119024)
- Ahmad Ali Dwil Zaydi (105841120224)
- Emil Rahmat (105841119124)

Aplikasi ini berjalan di terminal. Pengguna menjawab 15 pertanyaan dengan skala keyakinan 1 sampai 6, lalu sistem menghitung rekomendasi jurusan kuliah dan peminatan karier IT dengan metode Certainty Factor.

## Menjalankan program

Butuh Python 3.10 atau lebih baru. Program hanya memakai library bawaan Python.

```
python main.py
```

Menjalankan unit test:

```
python -m unittest discover -s tests -v
```

## Struktur folder

```
main.py               titik masuk program
antarmuka/            menu CLI (konsultasi, riwayat, admin)
basis_pengetahuan/    penyimpanan kriteria, solusi, aturan, dan CRUD
data/                 basis_pengetahuan.json
mesin_inferensi/      MesinInferensi (abstrak) dan MesinCertaintyFactor
model/                IDiagnosable, EntitasPakar, JurusanKuliah, PeminatanKarier, Kriteria, Aturan
struktur_data/        Node, TumpukanManual (stack), DaftarBerantaiManual (linked list)
tests/                unit test
```

Laporan desain ada di `Laporan_Project_UAS_Sistem_Pakar.pdf`, dan naskah video demo ada di `Naskah_Video_Demo_Sistem_Pakar_2_Orang.pdf`.
