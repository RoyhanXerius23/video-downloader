# Video Downloader

Aplikasi sederhana untuk mengunduh video (MP4) atau audio (MP3) dari YouTube, dibuat dengan Python dan `yt-dlp`. Tersedia versi command line dan versi GUI (tampilan jendela).

## Fitur
- Download video dalam format MP4
- Download audio dalam format MP3 (butuh ffmpeg)
- Tampilan GUI modern dengan progress bar

## Persyaratan
- [Python](https://www.python.org/downloads/) sudah terinstall
- [ffmpeg](https://ffmpeg.org/) (opsional, hanya dibutuhkan untuk konversi ke MP3 atau menggabungkan format video)

## Instalasi

1. Clone atau download repo ini
2. Install library yang dibutuhkan:
   ```
   pip install yt-dlp
   ```
3. (Opsional, untuk fitur MP3) Install ffmpeg lewat winget:
   ```
   winget install ffmpeg
   ```
   Setelah instalasi selesai, **tutup dan buka ulang terminal** agar sistem membaca ulang perubahan PATH.

## Cara Menjalankan

### Versi command line (`downloader.py`)
```
python downloader.py
```
Program akan meminta URL video, lalu langsung mengunduh dalam format video.

### Versi GUI (`downloader_gui.py`)
```
python downloader_gui.py
```
Tampilan jendela akan muncul. Tempel URL video, pilih format (Video MP4 / Audio MP3), lalu klik "Unduh Sekarang".

## Mengubah Menjadi Aplikasi `.exe` (Windows)

Agar bisa dijalankan tanpa membuka terminal setiap kali:

```
pip install pyinstaller
pyinstaller --onefile downloader.py
```
Untuk versi GUI (tanpa jendela cmd hitam di belakang):
```
pyinstaller --onefile --windowed downloader_gui.py
```
Hasil file `.exe` akan muncul di folder `dist/`.

## Catatan Troubleshooting

- **Error `ModuleNotFoundError: No module named 'yt_dlp'`**
  → Jalankan `pip install yt-dlp` terlebih dahulu.

- **Error `HTTP Error 403: Forbidden`**
  → Update yt-dlp ke versi terbaru: `pip install --upgrade yt-dlp`

- **Error `ffmpeg is not installed` / fitur MP3 gagal**
  → Install ffmpeg dengan `winget install ffmpeg`, lalu **tutup total** semua terminal dan aplikasi yang sedang berjalan, buka terminal baru, dan jalankan ulang programnya. Perubahan PATH sistem hanya terbaca oleh proses/terminal yang dibuka setelah instalasi selesai.

- **File hasil download tidak ditemukan di folder Downloads**
  → File tersimpan di folder tempat program dijalankan (working directory), bukan otomatis ke folder Downloads Windows. Gunakan `dir` untuk mengecek isi folder saat ini.

## Cara Menyimpan Perubahan ke GitHub

Setiap kali ada perubahan kode:
```
git add .
git commit -m "Deskripsi perubahan"
git push
```
