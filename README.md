# Smart-Face

Smart-Face adalah sistem keamanan dan pengamanan kamar pribadi berbasis Computer Vision lokal menggunakan kamera laptop. Sistem ini dapat mengenali wajah pemilik laptop (Owner) dan mendeteksi keberadaan wajah asing atau penyusup (Intruder) secara real-time tanpa menggunakan API eksternal.

## 🚀 Fitur Utama
- **Auto-Capture & Registrasi Lokal**: Jika foto owner belum ada, sistem otomatis membuka kamera untuk mengambil sampel wajah owner lewat tombol `SPASI`.
- **Real-Time Verification**: Memverifikasi wajah di depan laptop menggunakan perbandingan matematika vektor (*Cosine Distance*).
- **Intruder Alert & Evidence Capture**: Mengambil foto penyusup secara diam-diam dan menyimpannya ke dalam folder `intruders` jika wajah asing terdeteksi secara konsisten.
- **100% Offline & Ringan**: Berjalan sepenuhnya di lokal hardware tanpa bergantung pada koneksi internet atau API berbayar.

Aku coba muka ku sebagai owner dan boneka sebagai penyusup dan program dapat mengenali kedua nya dengan baik

## 🛠️ Prasyarat & Library yang Diperlukan

Pastikan kamu menggunakan environment Python yang tepat (disarankan menggunakan versi yang sinkron dengan path eksekusi laptopmu, misal Python 3.13).

Jalankan perintah berikut di Terminal / PowerShell untuk menginstal semua library pendukung:

```bash
pip install opencv-python deepface tf-keras
