# summarizer_abstractive.py
import warnings
warnings.filterwarnings("ignore")

# summarizer_abstractive.py
from transformers import T5ForConditionalGeneration, T5Tokenizer

# Load model and tokenizer
model_name = "t5-small"
tokenizer = T5Tokenizer.from_pretrained(model_name)
model = T5ForConditionalGeneration.from_pretrained(model_name)

def abstractive_summarizer(text, length_option="medium"):
    # Map length options to generation parameters
    length_settings = {
        "short": {"min_length": 20, "max_length": 60},
        "medium": {"min_length": 60, "max_length": 120},
        "long": {"min_length": 120, "max_length": 200}
    }

    # Choose generation length settings
    params = length_settings.get(length_option, length_settings["medium"])

    # Prepare input
    input_text = "summarize: " + text
    inputs = tokenizer.encode(input_text, return_tensors="pt", max_length=512, truncation=True)

    # Generate summary
    summary_ids = model.generate(
        inputs,
        num_beams=4,
        length_penalty=2.0,
        early_stopping=True,
        **params
    )
    summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
    return summary
