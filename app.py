import gradio as gr
import webbrowser

from utils.audio_extractor import (
    download_audio,
    extract_audio
)

from utils.transcriber import transcribe
from utils.translator import translate_text
from utils.summarizer import generate_summary


def process_video(file, url, language):

    if url:
        audio_path = download_audio(url)

    elif file:
        audio_path = extract_audio(file.name)

    else:
        return (
            "Please upload a file or provide a URL",
            "",
            ""
        )

    transcript_data, transcript_text = transcribe(
        audio_path
    )

    timestamped_transcript = ""

    for seg in transcript_data:

        timestamped_transcript += (
            f"[{seg['start']:.2f}s - "
            f"{seg['end']:.2f}s] "
            f"{seg['text']}\n"
        )

    translated = translate_text(
        transcript_text,
        language
    )

    summary = generate_summary(
        transcript_text
    )

    return (
        timestamped_transcript,
        translated,
        summary
    )


with gr.Blocks() as demo:

    gr.Markdown(
        "# 🎥 Multilingual Video Transcript Generator"
    )

    with gr.Row():

        file_input = gr.File(
            label="Upload Video/Audio"
        )

        url_input = gr.Textbox(
            label="Video URL"
        )

    language_input = gr.Dropdown(
        [
            "English",
            "Hindi",
            "French",
            "German",
            "Spanish",
            "Arabic"
        ],
        value="English",
        label="Translate To"
    )

    run_btn = gr.Button(
        "Generate Transcript"
    )

    transcript_output = gr.Textbox(
        lines=15,
        label="Timestamped Transcript"
    )

    translation_output = gr.Textbox(
        lines=15,
        label="Translated Transcript"
    )

    summary_output = gr.Textbox(
        lines=8,
        label="Summary"
    )

    run_btn.click(
        fn=process_video,
        inputs=[
            file_input,
            url_input,
            language_input
        ],
        outputs=[
            transcript_output,
            translation_output,
            summary_output
        ]
    )


webbrowser.register(
    'chrome',
    None,
    webbrowser.BackgroundBrowser(
        "C:/Program Files/Google/Chrome/Application/chrome.exe"
    )
)

demo.launch(inbrowser=True)
webbrowser.get('chrome').open('http://127.0.0.1:7860')