from faster_whisper import WhisperModel

model = WhisperModel(
    "base",
    device="cpu"
)


def transcribe(audio_path):

    segments, info = model.transcribe(
        audio_path,
        beam_size=5
    )

    transcript = []
    full_text = ""

    for segment in segments:

        transcript.append({
            "start": round(segment.start, 2),
            "end": round(segment.end, 2),
            "text": segment.text.strip()
        })

        full_text += segment.text.strip() + " "

    return transcript, full_text.strip()