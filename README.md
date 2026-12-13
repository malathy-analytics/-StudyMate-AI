# 📚 StudyMate AI – Your Personal AI Learning Tutor

StudyMate AI is an AI-powered learning assistant that helps students understand their study materials through intelligent question generation, answer evaluation, and personalised practice.

Instead of simply testing memorisation, StudyMate AI encourages students to understand concepts, identify learning gaps, and improve their knowledge.

## 🎯 Problem Statement

Students often read study materials without knowing whether they truly understand the concepts. Traditional learning methods may not provide personalised feedback or identify topics that require additional practice.

StudyMate AI addresses this problem by transforming study materials into interactive learning experiences.

## 💡 Our Solution

StudyMate AI uses Artificial Intelligence to:

- Analyse uploaded study materials.
- Identify important topics automatically.
- Generate understanding-based questions.
- Evaluate students' written answers.
- Provide scores and personalised feedback.
- Identify weak topics and recommend additional practice.
- Support multilingual learning.

## ✨ Key Features

### 1. Study Material Upload
- Upload PDF and TXT study materials.
- Extract text from uploaded documents.
- Automatically identify important topics.

### 2. AI Question Generation
- Generate questions based on selected topics.
- Focus on conceptual understanding.
- Include Why, How, Explain, and What-if questions.

### 3. Intelligent Answer Evaluation
- Evaluate students' answers using the uploaded material.
- Provide scores out of 10.
- Identify correct and missing points.
- Suggest improvements.
- Provide supporting evidence from the study material.

### 4. Weak Topic Identification
- Track topic-wise performance.
- Identify topics with average scores below 6/10.
- Display average score, latest score, and total attempts.

### 5. Personalised Practice
- Generate additional questions for weak topics.
- Allow students to practise topics where they need improvement.
- Evaluate new answers and update performance.

### 6. Multilingual Support
- Generate questions in the selected language.
- Provide feedback in the selected language.
- Supports English and Tamil.

### 7. Learning Performance Dashboard
- Display topic-wise average scores.
- Track latest scores.
- Track the number of attempts.
- Monitor overall learning progress.

### 8. Material Management
- Delete uploaded study materials.
- Preserve historical learning performance after deleting active materials.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Google Gemini API | AI question generation and answer evaluation |
| PyMuPDF | PDF text extraction |
| SQLite | Store learning performance and application statistics |
| Python-dotenv | Secure environment variable management |

StudyMate-AI/
│
├── app.py
├── ai_engine.py
├── pdf_processor.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── test_ai.py
├── test_database.py
├── test_evaluation.py
├── test_pdf.py
└── test_topics.py

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/malathy-analytics/-StudyMate-AI.git
```

### Step 2: Open the project folder

```bash
cd StudyMate-AI
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure the Gemini API key

Create a `.env` file in the project folder.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key.

**Important:** Never upload your `.env` file or expose your API key publicly.

### Step 7: Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 📊 Expected Workflow

1. Upload a PDF or TXT study material.
2. Allow StudyMate AI to extract and analyse the content.
3. View the automatically identified topics.
4. Select a topic for practice.
5. Generate AI-powered questions.
6. Submit written answers.
7. Receive scores and detailed feedback.
8. View topic-wise performance.
9. Practise weak topics to improve understanding.

## 🌟 What Makes StudyMate AI Different?

StudyMate AI focuses on understanding rather than memorisation.

It provides an interactive learning experience by combining AI-powered question generation, answer evaluation, performance tracking, and personalised practice in one application.

## 🔮 Future Enhancements

- Adaptive question difficulty.
- OCR support for scanned study materials.
- Voice-based answer submission.
- Spaced repetition for better revision.
- More language options.
- More detailed source-page references.

## 🏆 Hackathon Project

**Project Name:** StudyMate AI  
**Track:** AI for Learning  
**Problem Statement:** PS-01

**Developed for:** Edvinci AI Hackathon 2026

## 👩‍💻 Developer

Developed by **Malathy R R**

A student project focused on making learning more interactive, personalised, and accessible through Artificial Intelligence.
