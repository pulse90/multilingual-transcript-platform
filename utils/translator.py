from deep_translator import GoogleTranslator

LANG_MAP = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Arabic": "ar"
}


def split_text(text, max_length=4500):

    words = text.split()
    chunks = []
    current_chunk = ""

    for word in words:

        if len(current_chunk) + len(word) + 1 <= max_length:
            current_chunk += " " + word

        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = word

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks


def translate_text(text, language):

    if not text or not text.strip():
        return "No text to translate."

    target = LANG_MAP.get(language, "en")

    chunks = split_text(text)

    translated_chunks = []

    for chunk in chunks:

        try:
            # Force source as None to let Google detect properly
            translated = GoogleTranslator(
                source="auto",
                target=target
            ).translate(chunk)

            if translated and translated.strip():
                translated_chunks.append(translated)
            else:
                translated_chunks.append(chunk)

        except Exception as e:
            print(f"Translation error: {e}")
            translated_chunks.append(chunk)

    result = " ".join(translated_chunks)

    # If result is same as input, translation failed silently
    if result.strip() == text.strip():
        return f"[Translation to {language} failed — text may already be in target language or API limit reached]\n\n{result}"

    return result