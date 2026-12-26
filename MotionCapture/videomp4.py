
import yt_dlp

url = "https://www.youtube.com/watch?v=eO19UTm93GQ"

options = {
    'format': 'bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080][ext=mp4]/best[height<=1080]',
    'merge_output_format': 'mp4',
    'outtmpl': '%(title)s.%(ext)s'
}

with yt_dlp.YoutubeDL(options) as ydl:
    ydl.download([url])

print("Download complete.")
