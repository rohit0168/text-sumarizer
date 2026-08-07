# 📝 Text Summarizer

This is a simple **Text Summarizer** project built using **FastAPI** and **Hugging Face Transformers**. It takes a long text as input and generates a short summary using a pretrained T5 model.

## 🚀 Features

- Summarizes long text into a short version
- FastAPI backend
- Simple web interface
- Uses Hugging Face T5 model
- Easy to run and use

---

## 🛠 Technologies Used

- Python
- FastAPI
- Hugging Face Transformers
- PyTorch
- HTML
- CSS
- JavaScript

---

## 📂 Project Structure

```
text-summarizer/
│
├── app.py          # FastAPI application
├── index.html      # Frontend page
├── model files     # T5 model and tokenizer
└── README.md
```

---

## 📥 Installation

### 1. Clone the repository

```bash
git clone https://github.com/rohit0168/text-sumarizer.git
cd text-sumarizer
```

### 2. Install the required libraries

```bash
pip install fastapi uvicorn transformers torch sentencepiece jinja2
```

---

## ▶️ Run the Project

```bash
uvicorn app:app --reload
```

Now open your browser and visit:

```
http://127.0.0.1:8000
```

---

## 📖 How to Use

1. Open the application in your browser.
2. Enter or paste a long paragraph.
3. Click the **Summarize** button.
4. The application will generate a short summary.

---

## 💡 How It Works

- The user enters text.
- FastAPI receives the request.
- The T5 model processes the text.
- A summary is generated and displayed on the screen.

---

## 🔮 Future Improvements

- PDF and DOCX support
- Multiple summarization models
- Better user interface
- Deploy on cloud platforms

---

## 👨‍💻 Author

**Rohit Durgapal**

GitHub: https://github.com/rohit0168
