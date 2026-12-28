import pickle
import streamlit as st
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

st.set_page_config(page_title="NextWord AI", page_icon="✍️", layout="centered")

@st.cache_resource
def load_artifacts():
    with open("tokenizer.pkl", "rb") as f:
        tokenizer = pickle.load(f)
    with open("max_len.pkl", "rb") as f:
        max_len = pickle.load(f)
    model = load_model("lstm_model.h5", compile=False)
    return model, tokenizer, int(max_len)

def generate_text(seed_text, next_words, model, tokenizer, max_len):
    result = seed_text.strip()
    for _ in range(next_words):
        sequence = tokenizer.texts_to_sequences([result])[0]
        if not sequence:
            break
        padded = pad_sequences(
            [sequence], maxlen=max_len, padding="pre", truncating="pre"
        )
        prediction = model.predict(padded, verbose=0)
        predicted_index = int(np.argmax(prediction, axis=-1)[0])
        next_word = tokenizer.index_word.get(predicted_index)
        if not next_word:
            break
        result += " " + next_word
    return result

st.title("✍️ NextWord AI")
st.caption("LSTM-powered next-word prediction and text generation")
st.write("Enter a starting phrase and let the model predict what comes next.")

try:
    model, tokenizer, max_len = load_artifacts()
    st.success("Model and tokenizer loaded successfully.")

    with st.expander("Model information"):
        st.write(f"Maximum input sequence length: {max_len}")
        st.write(f"Vocabulary size: {len(tokenizer.word_index)}")

    seed_text = st.text_area(
        "Starting text",
        placeholder="For example: The best way to learn",
        height=120
    )
    number_of_words = st.slider(
        "Number of words to generate", 1, 50, 10
    )

    if st.button("Generate next words", type="primary", use_container_width=True):
        if not seed_text.strip():
            st.warning("Please enter some starting text.")
        elif not tokenizer.texts_to_sequences([seed_text.strip()])[0]:
            st.error("No words were recognized. Try words similar to your training text.")
        else:
            with st.spinner("Generating text..."):
                generated_text = generate_text(
                    seed_text, number_of_words, model, tokenizer, max_len
                )
            st.subheader("Generated text")
            st.write(generated_text)
            st.download_button(
                "Download generated text",
                data=generated_text,
                file_name="generated_text.txt",
                mime="text/plain",
                use_container_width=True
            )

except FileNotFoundError as e:
    st.error(f"Missing file: {e.filename}")
    st.info(
        "Keep app.py, lstm_model.h5, tokenizer.pkl, and max_len.pkl "
        "in the same folder."
    )
except Exception as e:
    st.error("The model could not be loaded or used.")
    st.exception(e)

st.divider()
st.caption("Built with Streamlit, TensorFlow and an LSTM language model.")
