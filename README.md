<div align="center">

# 🔒 PY Encryptor 1.0 (Python Code Obfuscator)

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-blue?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![Repo Size](https://img.shields.io/github/repo-size/useripx/35-Encryption-Python?style=for-the-badge&color=blue)
![Version](https://img.shields.io/badge/Version-1.0-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-Free-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Selesai-brightgreen?style=for-the-badge)
![PyInstaller](https://img.shields.io/badge/Build-PyInstaller-orange?style=for-the-badge)
![Semester](https://img.shields.io/badge/Semester-1-blueviolet?style=for-the-badge)

**Aplikasi GUI untuk mengenkripsi/mengobfuskasi kode sumber Python (*source code*) menggunakan kompresi Zlib dan pengkodean Base64 agar sulit dibaca secara langsung (namun tetap bisa dieksekusi).**

*Dibuat oleh Yogi Ario Pratama — NPM: 2313020004 — Proyek Semester 1*

---

</div>

## 📖 Deskripsi

**Proyek 35 (PY Encryptor 1.0)** adalah utilitas keamanan kode sumber yang merubah baris kode Python yang rapi (*plaintext*) menjadi sebuah satu baris (*one-liner*) skrip terenkripsi yang membingungkan bagi mata manusia (obfuskasi), namun secara harfiah tetap dikenali dan dapat dijalankan secara normal oleh interpreter Python.

Teknik yang digunakan bertumpu pada algoritma kompresi data `zlib`, lalu diterjemahkan melalui `base64` string, dan akhirnya dibalik posisinya *(reversed string `[::-1]`)* agar pola dasarnya tidak mudah dikenali (obfuskasi). 

Skrip ini sangat berguna jika Anda ingin menyembunyikan logika fungsi-fungsi spesifik dalam kode Anda sebelum diserahkan kepada pihak klien/publik, menjadikannya cukup sulit direkayasa balik *(Reverse Engineering)* bagi pemula.

## ✨ Fitur Utama

- 🔐 **Obfuskasi Berlapis** — Menggunakan gabungan fungsi `zlib.compress`, `base64.b64encode`, serta pembalikan *string*.
- 🖥️ **GUI Interaktif (Tkinter)** — Punya dua kotak teks utama: `Input Python Code` dan `Encrypted Code`.
- ⌨️ **Efek Animasi Typewriter** — Saat hasil enkripsi ditampilkan ke dalam kotak *output*, teks akan muncul huruf demi huruf seakan-akan sedang diketik secara *real-time*.
- 🧹 **Tombol Clear** — Fitur sapu bersih teks untuk kemudahan memasukkan *source code* berikutnya tanpa perlu menghapus manual.
- 📦 **Standalone Executable** — Sudah diformat dalam bentuk build PyInstaller (lihat pada direktori `/dist/`).

## 📁 Struktur Proyek

```
35 ENcryption Python/
├── enkrip.py       # Source code GUI utama PY Encryptor 1.0
├── enk.py          # Salinan/versi backup dari skrip enkripsi
├── yes.py          # Contoh file berisikan hasil Python obfuskasi
├── enkrip.spec     # Konfigurasi build PyInstaller 
├── img.ico         # Icon antarmuka aplikasi
├── build/          # Direktori internal (build file temporary)
└── dist/           # Distribusi final (Executable .exe)
```

## 🚀 Cara Menjalankan

### Prasyarat

Seluruh modul yang digunakan (`zlib`, `base64`, `tkinter`) adalah bawaan *Standard Library* milik Python. Cukup pastikan Anda menginstal **Python 3.x**.

### Menjalankan Program (GUI)

Buka terminal pada folder proyek ini, dan jalankan:

```bash
python enkrip.py
```

### Panduan Penggunaan Aplikasi

1. Jendela GUI **PY Encryptor 1.0** akan terbuka.
2. Salin (*Copy*) program Python biasa (misal: perintah `print("Hello World!")`).
3. Tempel (*Paste*) ke dalam kotak **Input Python Code** (bagian atas).
4. Klik tombol **Encrypt**.
5. Tunggu proses efek ketikan animasi pada kotak **Encrypted Code**.
6. Blok teks pada kotak *Encrypted Code*, salin, lalu tempel ke sebuah file Python kosong yang baru (misalnya `test_enkrip.py`).
7. Saat Anda menjalankan `python test_enkrip.py`, program itu akan berfungsi persis sama seperti *source code* aslinya.

## 🛠️ Teknologi

| Komponen | Detail |
|----------|--------|
| Bahasa | Python 3.x |
| Kriptografi Ringan| `base64`, `zlib` |
| Eksekutor Kode | `exec()` & Lambda functions |
| GUI Framework | `tkinter` (Native) |
| Build Tool | PyInstaller |

---

## 👤 Author & Kontak

**Yogi Ario Pratama**

Jika Anda memiliki pertanyaan seputar kode ini atau ingin berdiskusi, silakan hubungi saya melalui WhatsApp:
📱 **[Chat via WhatsApp (wa.me/6281358113087)](https://wa.me/6281358113087)**

---

### 💖 Donasi

Dukungan Anda sangat berarti agar saya dapat terus semangat belajar dan mengembangkan proyek-proyek open-source lainnya. Jika berkenan memberikan donasi/apresiasi, Anda dapat menyalurkannya melalui:

💳 **Bank Seabank**

- No Rekening: **901497113744**
- Atas Nama: **Yogi Ario Pratama**

---

<div align="center">

*Proyek Mata Kuliah — Semester 1 — Teknik Informatika UNP*

</div>
