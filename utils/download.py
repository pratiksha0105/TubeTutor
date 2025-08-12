# utils/download.py
import os
import yt_dlp

AUDIO_OUTPUT_PATH = "static/audio.mp3"  # will be overwritten each run

def download_audio_from_youtube(youtube_url, output_path=AUDIO_OUTPUT_PATH):
    """
    Download best audio from YouTube and save as MP3.
    Returns the path to the saved file.
    Requires ffmpeg installed and on PATH.
    """
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_path,   # yt-dlp + postprocessor will create .mp3
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
        "quiet": True,
        "no_warnings": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([youtube_url])

    # verify file
    if not os.path.exists(output_path) or os.path.getsize(output_path) < 1000:
        raise RuntimeError("Downloaded audio is missing or too small.")
    return output_path
