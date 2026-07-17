import yt_dlp

url = input("Masukkan URL video: ")
with yt_dlp.YoutubeDL() as ydl:
    ydl.download([url])    