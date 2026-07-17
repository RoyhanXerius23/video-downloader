import tkinter as tk
from tkinter import ttk, messagebox
import threading
import os
import yt_dlp

# ---------- Konfigurasi warna & font ----------
BG_COLOR = "#1e1e2e"
CARD_COLOR = "#282838"
ACCENT_COLOR = "#8b5cf6"
ACCENT_HOVER = "#7c3aed"
TEXT_COLOR = "#f4f4f5"
SUBTEXT_COLOR = "#a1a1aa"
SUCCESS_COLOR = "#22c55e"
ERROR_COLOR = "#ef4444"

FONT_TITLE = ("Segoe UI", 18, "bold")
FONT_LABEL = ("Segoe UI", 10)
FONT_BUTTON = ("Segoe UI", 11, "bold")
FONT_LOG = ("Consolas", 9)


class DownloaderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Video Downloader")
        self.root.geometry("520x480")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        self.download_mode = tk.StringVar(value="video")
        self.save_folder = os.path.join(os.path.expanduser("~"), "Downloads")

        self._build_ui()

    # ---------- UI ----------
    def _build_ui(self):
        # Header
        header = tk.Frame(self.root, bg=BG_COLOR)
        header.pack(fill="x", padx=24, pady=(24, 8))

        tk.Label(
            header, text="⬇  Video Downloader",
            font=FONT_TITLE, bg=BG_COLOR, fg=TEXT_COLOR
        ).pack(anchor="w")

        tk.Label(
            header, text="Tempel link video, pilih format, lalu unduh.",
            font=FONT_LABEL, bg=BG_COLOR, fg=SUBTEXT_COLOR
        ).pack(anchor="w", pady=(2, 0))

        # Card: input URL
        card = tk.Frame(self.root, bg=CARD_COLOR)
        card.pack(fill="x", padx=24, pady=12)

        tk.Label(
            card, text="URL Video", font=FONT_LABEL,
            bg=CARD_COLOR, fg=SUBTEXT_COLOR
        ).pack(anchor="w", padx=16, pady=(14, 4))

        self.url_entry = tk.Entry(
            card, font=("Segoe UI", 11), bg="#33334a", fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR, relief="flat"
        )
        self.url_entry.pack(fill="x", padx=16, ipady=8)

        # Pilihan format
        format_frame = tk.Frame(card, bg=CARD_COLOR)
        format_frame.pack(fill="x", padx=16, pady=(14, 16))

        tk.Radiobutton(
            format_frame, text="🎬 Video (MP4)", variable=self.download_mode,
            value="video", bg=CARD_COLOR, fg=TEXT_COLOR,
            selectcolor=CARD_COLOR, activebackground=CARD_COLOR,
            activeforeground=TEXT_COLOR, font=FONT_LABEL
        ).pack(side="left", padx=(0, 20))

        tk.Radiobutton(
            format_frame, text="🎵 Audio (MP3)", variable=self.download_mode,
            value="audio", bg=CARD_COLOR, fg=TEXT_COLOR,
            selectcolor=CARD_COLOR, activebackground=CARD_COLOR,
            activeforeground=TEXT_COLOR, font=FONT_LABEL
        ).pack(side="left")

        # Tombol download
        self.download_btn = tk.Button(
            self.root, text="Unduh Sekarang", font=FONT_BUTTON,
            bg=ACCENT_COLOR, fg="white", activebackground=ACCENT_HOVER,
            activeforeground="white", relief="flat", cursor="hand2",
            command=self.start_download
        )
        self.download_btn.pack(fill="x", padx=24, pady=(0, 12), ipady=10)

        # Progress bar
        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Purple.Horizontal.TProgressbar",
            troughcolor="#33334a", background=ACCENT_COLOR,
            thickness=10, borderwidth=0
        )
        self.progress = ttk.Progressbar(
            self.root, style="Purple.Horizontal.TProgressbar",
            length=100, mode="determinate"
        )
        self.progress.pack(fill="x", padx=24, pady=(0, 8))

        self.status_label = tk.Label(
            self.root, text="Siap mengunduh.", font=FONT_LABEL,
            bg=BG_COLOR, fg=SUBTEXT_COLOR
        )
        self.status_label.pack(anchor="w", padx=24)

        # Log area
        log_card = tk.Frame(self.root, bg=CARD_COLOR)
        log_card.pack(fill="both", expand=True, padx=24, pady=(12, 24))

        self.log_text = tk.Text(
            log_card, bg=CARD_COLOR, fg=SUBTEXT_COLOR, font=FONT_LOG,
            relief="flat", wrap="word", state="disabled", height=8
        )
        self.log_text.pack(fill="both", expand=True, padx=8, pady=8)

    # ---------- Logic ----------
    def log(self, message):
        self.log_text.configure(state="normal")
        self.log_text.insert("end", message + "\n")
        self.log_text.see("end")
        self.log_text.configure(state="disabled")

    def set_status(self, text, color=SUBTEXT_COLOR):
        self.status_label.configure(text=text, fg=color)

    def start_download(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showwarning("Peringatan", "Masukkan URL video dulu.")
            return

        self.download_btn.configure(state="disabled", text="Mengunduh...")
        self.progress["value"] = 0
        self.set_status("Memulai unduhan...", SUBTEXT_COLOR)

        thread = threading.Thread(target=self._download_worker, args=(url,), daemon=True)
        thread.start()

    def _download_worker(self, url):
        mode = self.download_mode.get()
        outtmpl = os.path.join(self.save_folder, "%(title)s.%(ext)s")

        ydl_opts = {
            "outtmpl": outtmpl,
            "progress_hooks": [self._progress_hook],
            "quiet": True,
            "no_warnings": True,
        }

        if mode == "audio":
            ydl_opts["format"] = "bestaudio/best"
            ydl_opts["postprocessors"] = [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }]
        else:
            ydl_opts["format"] = "bestvideo+bestaudio/best"
            ydl_opts["merge_output_format"] = "mp4"

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            self.root.after(0, self._download_done, True, "Selesai! File tersimpan di folder Downloads.")
        except Exception as e:
            self.root.after(0, self._download_done, False, f"Gagal: {e}")

    def _progress_hook(self, d):
        if d["status"] == "downloading":
            percent_str = d.get("_percent_str", "0%").strip().replace("%", "")
            try:
                percent = float(percent_str)
            except ValueError:
                percent = 0
            self.root.after(0, self._update_progress, percent, d.get("filename", ""))
        elif d["status"] == "finished":
            self.root.after(0, self.log, "Memproses file akhir...")

    def _update_progress(self, percent, filename):
        self.progress["value"] = percent
        self.set_status(f"Mengunduh... {percent:.0f}%", SUBTEXT_COLOR)

    def _download_done(self, success, message):
        self.download_btn.configure(state="normal", text="Unduh Sekarang")
        self.progress["value"] = 100 if success else 0
        self.log(message)
        self.set_status(message, SUCCESS_COLOR if success else ERROR_COLOR)


if __name__ == "__main__":
    root = tk.Tk()
    app = DownloaderApp(root)
    root.mainloop()
