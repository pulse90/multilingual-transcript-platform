from transformers import pipeline

summarizer = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6"
)

def generate_summary(text):

    text = text[:3000]

    result = summarizer(
        text,
        max_length=150,
        min_length=50,
        do_sample=False
    )

    return result[0]["summary_text"]