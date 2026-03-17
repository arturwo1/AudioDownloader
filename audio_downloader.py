import os
import yt_dlp
import tkinter as tk
from tkinter import messagebox, filedialog

# Папка для сохранения
DOWNLOAD_FOLDER = "C:\\Users\\artur\\Downloads"
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

def download_video():
  url = url_entry.get()
  if not url:
    messagebox.showwarning("Ошибка", "Введите ссылку на видео!")
    return

  ydl_opts = {
    "format": "bestaudio",
    "outtmpl": os.path.join(DOWNLOAD_FOLDER, "%(title)s.%(ext)s"),
    "postprocessors": [{
      "key": "FFmpegExtractAudio",
      "preferredcodec": "mp3",
      "preferredquality": "192",
    }],
  }

  try:
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
      info = ydl.extract_info(url)
      filename = f"{info['title']}.mp3"
      messagebox.showinfo("Готово!", f"Аудио скачано:\n{os.path.join(DOWNLOAD_FOLDER, filename)}")
  except Exception as e:
    messagebox.showerror("Ошибка", str(e))

def select_folder():
  global DOWNLOAD_FOLDER
  folder = filedialog.askdirectory()
  if folder:
    DOWNLOAD_FOLDER = folder

root = tk.Tk()
root.title("YouTube Audio Downloader")

tk.Label(root, text="Ссылка на YouTube:").pack(pady=5)
url_entry = tk.Entry(root, width=50)
url_entry.pack(pady=5)

tk.Button(root, text="Скачать аудио", command=download_video).pack(pady=10)
tk.Button(root, text="Выбрать папку для сохранения", command=select_folder).pack(pady=5)

root.mainloop()
