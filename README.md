# PocketBudget

Aplikasi catatan keuangan harian sederhana untuk Android yang dibuat pakai Python dan Flet. Di aplikasi ini ada aturan batas saldo darurat minimal Rp 100.000 supaya uang simpanan tidak terpakai untuk pengeluaran biasa.

## Fitur
- **Input Pemasukan & Pengeluaran:** Bisa catat uang masuk dan uang keluar lengkap dengan keterangannya.
- **Batas Saldo Darurat (Rp 100.000):** Kalau sisa saldo setelah dikurangi pengeluaran kurang dari Rp 100.000, transaksi otomatis ditolak.
- **Simpan Otomatis (JSON):** Data saldo dan riwayat transaksi tersimpan di file lokal, jadi tidak hilang waktu aplikasi ditutup.
- **Tombol Reset:** Untuk hapus semua riwayat transaksi dan kembalikan saldo ke Rp 0.

## Alat & Bahasa yang Dipakai
- Python
- Flet (`>=0.27.6`)
- Penyimpanan file JSON
- GitHub Actions (untuk build file `.apk`)

## Lampiran & Dokumentasi

### Tampilan Aplikasi
![Tampilan Aplikasi](docs/tampilan_app.png.jpeg)

### Flowchart Program
![Flowchart](docs/Flowchart.drawio.png)

### Bukti Collaborator
![Bukti Collaborator](docs/Screenshot%20(664).png)

## Cara Menjalankan di Laptop
1. Install library Flet dulu lewat terminal:
   ```bash
   pip install flet
