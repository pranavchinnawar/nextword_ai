# ✍️ NextWord AI

A next-word prediction and text generation project built using Python, NLP, and LSTM (Long Short-Term Memory) neural networks.

## 🌐 Live Demo

🚀 **Try the application:** [NextWord AI](https://next-word-ai.streamlit.app/)

## 📌 About the Project

NextWord AI predicts the next word based on the text entered by the user.

The project uses an LSTM model trained on text data to learn word sequences and generate text one word at a time.

Users can enter a starting sentence, select how many words they want to generate, and see the predicted output through a simple Streamlit web application.

## ✨ Features

- 📝 Enter custom starting text.
- 🔮 Predict and generate the next words.
- 🔢 Choose the number of words to generate.
- 📥 Download the generated text.
- ⚡ Interactive and easy-to-use interface.
- 🧠 Uses a trained LSTM model for text prediction.

## 🛠️ Technologies Used

- 🐍 Python
- 🧠 TensorFlow & Keras
- 🔤 Natural Language Processing (NLP)
- 🔁 LSTM (Long Short-Term Memory)
- 🔢 NumPy
- 🌐 Streamlit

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

**1. Clone the repository**

```bash
git clone https://github.com/pranavchinnawar/nextword-ai.git
```

**2. Navigate to the project folder**

```bash
cd nextword-ai
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the environment (Windows)**

```bash
.venv\Scripts\activate
```

**5. Install the required libraries**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
streamlit run app.py
```

## 🧠 Model Files

| File | Purpose |
|---|---|
| `lstm_model.h5` | Trained LSTM model |
| `tokenizer.pkl` | Converts text into numerical sequences |
| `max_len.pkl` | Stores the maximum input sequence length |

## 🔍 How It Works

1. The user enters a starting phrase.
2. The tokenizer converts the text into numerical values.
3. The input sequence is padded to the required length.
4. The LSTM model predicts the next word.
5. The predicted word is added to the existing text.
6. The process continues until the selected number of words is generated.

## 🚀 Future Improvements

- Improve text prediction accuracy.
- Add temperature-based word sampling.
- Experiment with different LSTM architectures.
- Improve the user interface.

## 👨‍💻 Author

**Pranav Chinnawar**

🔗 [GitHub Profile](https://github.com/pranavchinnawar)

🌐 [Live Application](https://next-word-ai.streamlit.app/)

---

⭐ If you like this project, don't forget to give it a star!