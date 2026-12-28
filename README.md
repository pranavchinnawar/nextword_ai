# ✍️ NextWord AI – LSTM-Based Text Generation

An NLP-based next-word prediction and text generation application built using **Long Short-Term Memory (LSTM)** neural networks, TensorFlow, and Streamlit.

## 📌 Project Overview

NextWord AI is a deep learning project that predicts the next word based on a user-provided sequence of text.

The application uses a trained LSTM model to understand sequential patterns in text and generate new words iteratively. Users can enter a starting phrase, select the number of words to generate, and receive AI-generated text through an interactive Streamlit interface.

## 🚀 Features

- LSTM-based next-word prediction.
- AI-powered text generation.
- Interactive Streamlit web application.
- Custom starting text input.
- Adjustable number of words to generate.
- Download generated text.
- Pre-trained model and tokenizer integration.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Deep Learning:** TensorFlow, Keras
- **NLP:** Tokenization, Sequence Padding
- **Model Architecture:** LSTM (Long Short-Term Memory)
- **Numerical Computing:** NumPy
- **Web Framework:** Streamlit

## 📂 Project Structure

```text
NextWord-AI/
│
├── app.py
├── lstm_model.h5
├── tokenizer.pkl
├── max_len.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/pranavchinnawar/nextword-ai.git
```

### 2. Navigate to the Project Directory

```bash
cd nextword-ai
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

## 🧠 Model Information

The application uses the following trained artifacts:

| File | Description |
|---|---|
| `lstm_model.h5` | Trained LSTM neural network |
| `tokenizer.pkl` | Fitted tokenizer for text processing |
| `max_len.pkl` | Maximum input sequence length |

## 🔍 How It Works

1. The user enters a starting phrase.
2. The tokenizer converts the input text into numerical sequences.
3. The input sequence is padded to the required length.
4. The trained LSTM model predicts the next word.
5. The predicted word is appended to the existing text.
6. The process repeats until the requested number of words is generated.

## 🔮 Future Improvements

- Implement temperature-based sampling.
- Improve text generation quality.
- Experiment with different LSTM architectures.
- Implement Beam Search for text generation.
- Deploy the application online.

## 👨‍💻 Author

**Pranav Chinnawar**

- GitHub: [@pranavchinnawar](https://github.com/pranavchinnawar)

---

⭐ If you find this project interesting, consider giving it a star!