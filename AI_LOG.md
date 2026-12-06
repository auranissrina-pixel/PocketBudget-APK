# Log Penggunaan AI - PocketBudget

Catatan ini berisi ringkasan bagian mana saja yang dibantu oleh AI (Gemini) saat saya mengerjakan aplikasi PocketBudget, mulai dari bikin kode sampai jadi file APK.

- **Aplikasi:** PocketBudget (Pencatat Keuangan Harian)
- **Tools AI:** Google Gemini

---

## Catatan Pengerjaan dengan AI

### 1. Bikin Tampilan Awal & Logika Saldo
- **Yang ditanyakan ke AI:** Cara bikin tampilan input pemasukan dan pengeluaran pakai Python Flet, sekaligus aturan kalau sisa saldo di bawah Rp 100.000 transaksinya otomatis ditolak (batas darurat).
- **Hasil dari AI:** Dikasih contoh kerangka kodingan `TextField` untuk input, tombol simpan, dan pengecekan `if` untuk batas saldo minimal.
- **Yang saya ubah sendiri:** Saya rapikan ukuran tombol dan teksnya biar pas waktu dibuka di layar HP, terus saya tambahin format tulisan `Rp` dan fitur tombol Reset saldo.

### 2. Perbaikan Error & Penyimpanan Data JSON
- **Yang ditanyakan ke AI:** Kode sempat error waktu dijalankan di versi Flet terbaru, dan data transaksi hilang tiap kali aplikasi ditutup.
- **Hasil dari AI:** AI ngasih tahu kalau `ft.app` harus diganti jadi `ft.run`, terus penyimpanan `client_storage` disarankan ganti pakai file `data.json` biasa biar lebih aman.
- **Yang saya ubah sendiri:** Saya coba jalankan ulang kodenya di laptop, benerin beberapa bagian yang masih nyangkut, lalu saya push perubahannya ke GitHub.

### 3. Setting GitHub Actions untuk Build APK
- **Yang ditanyakan ke AI:** Cara ubah file Python ini jadi file `.apk` Android lewat GitHub tanpa harus install Android Studio yang berat di laptop.
- **Hasil dari AI:** Dikasih contoh file `.yml` untuk GitHub Actions pakai perintah `flet build apk` dan penyesuaian versi Flutter di dalamnya.
- **Yang saya ubah sendiri:** Saya coba run berkali-kali di tab Actions GitHub sampai akhirnya centang hijau dan file `app-release.apk` berhasil di-download terus saya install di HP.

### 4. Bikin Flowchart & Dokumentasi
- **Yang ditanyakan ke AI:** Urutan alur program dari mulai sampai selesai untuk digambar jadi flowchart.
- **Hasil dari AI:** Dikasih urutan langkah-langkah percabangan (cek tombol reset, cek angka valid, cek pemasukan/pengeluaran, dan cek batas Rp 100.000).
- **Yang saya ubah sendiri:** Saya gambar ulang diagramnya satu per satu di website draw.io (`app.diagrams.net`) lalu saya simpan jadi gambar `flowchart.png`.

---

## Kesimpulan
Bantuan AI lumayan menghemat waktu pas lagi nyari penyebab error di Flet dan waktu setting GitHub Actions buat build APK. Untuk penyesuaian tampilan, tes jalanin aplikasi di HP, dan gambar diagramnya tetap saya kerjakan dan cek ulang sendiri.
