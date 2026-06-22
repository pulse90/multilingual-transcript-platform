import os
import yt_dlp
import ffmpeg


def download_audio(url):
    os.makedirs("data/audio", exist_ok=True)

    # Clean up old files before downloading
    for f in os.listdir("data/audio"):
        os.remove(os.path.join("data/audio", f))

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": "data/audio/video.%(ext)s",
        "noplaylist": True,
        "quiet": True,
        "cookiefile": "cookies.txt",  # use exported cookies file
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "wav",
            "preferredquality": "192"
        }],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    downloaded_file = "data/audio/video.wav"
    output_audio = "data/audio/audio.wav"

    (
        ffmpeg
        .input(downloaded_file)
        .output(
            output_audio,
            ac=1,
            ar=16000,
            acodec="pcm_s16le"
        )
        .run(overwrite_output=True, quiet=True)
    )

    return output_audio


def extract_audio(video_file):
    os.makedirs("data/audio", exist_ok=True)

    output_audio = "data/audio/audio.wav"

    (
        ffmpeg
        .input(video_file)
        .output(
            output_audio,
            ac=1,
            ar=16000,
            acodec="pcm_s16le"
        )
        .run(overwrite_output=True, quiet=True)
    )

    return output_audio