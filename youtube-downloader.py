
import yt_dlp

url = input("Enter YouTube video URL: ")

options = {
    'format': 'best[ext=mp4]/best',
    'outtmpl': '%(title)s.%(ext)s',
    'noplaylist': True
}

try:
    with yt_dlp.YoutubeDL(options) as downloader:
        downloader.download([url])

    print("Video downloaded successfully!")

except Exception as e:
    print("Download failed:", e)
