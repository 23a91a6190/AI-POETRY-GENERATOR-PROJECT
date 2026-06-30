# ✨ AI Poetry Generator

An AI-powered web application that generates beautiful poems based on a user-provided theme, emotion, style, and length using **Google Gemini AI**. The application is built with **Flask**, stores generated poems in a **SQLite** database, and allows users to download poems as **TXT** or **PDF** files.

---

## 📌 Features

- 🤖 AI-generated poems using Google Gemini AI
- 🎭 Choose poem emotion
- 📝 Select poetry style
- 📏 Choose poem length
- 💾 Automatically saves generated poems
- 📚 View poem history
- 📋 Copy poems to clipboard
- 📄 Download poems as TXT
- 📕 Download poems as PDF
- 🎨 Responsive and user-friendly interface

---

## 🛠 Technologies Used

- Python 3
- Flask
- HTML5
- CSS3
- JavaScript
- SQLite
- Google Gemini AI API
- ReportLab

---

## 📂 Project Structure

```
AI_Poetry_Generator/
│
├── flask_app/
│   ├── static/
│   │   ├── style.css
│   │   └── script.js
│   │
│   ├── templates/
│   │   └── index.html
│   │
│   ├── app.py
│   ├── poetry.py
│   ├── database.py
│   └── poems.db
│
├── venv/
├── requirements.txt
├── README.md
└── .env
```

---

## ⚙ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/AI_Poetry_Generator.git
```

### 2. Open the project

```bash
cd AI_Poetry_Generator
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Create a `.env` file

Add your Gemini API key:

```text
GEMINI_API_KEY=YOUR_API_KEY
```

### 7. Run the application

```bash
cd flask_app
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 🚀 How to Use

1. Enter a poem theme.
2. Select the emotion.
3. Choose the poetry style.
4. Select the poem length.
5. Click **Generate Poem**.
6. View the generated poem.
7. Copy or download the poem as TXT or PDF.
8. View previously generated poems in the history section.

---

## 📷 Screenshots

You can add screenshots of:

- Home Page
- Generated Poem
- Saved Poems History
- Download PDF Feature

---

## 🔮 Future Enhancements

- User login system
- Favorite poems
- Dark mode
- Multiple language support
- Voice narration
- Cloud database integration

---

## 👩‍💻 Author

**Jahnavi**

AI Poetry Generator using Flask, SQLite, and Google Gemini AI.

---

## 📜 License

This project is developed for educational purposes.