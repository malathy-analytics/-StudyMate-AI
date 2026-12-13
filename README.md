# 📚 StudyMate AI – Your Personal AI Learning Tutor

**StudyMate AI** is an AI-powered learning assistant that helps students understand their study materials through intelligent question generation, answer evaluation, personalised feedback and targeted practice.

Instead of simply testing memorisation, StudyMate AI encourages students to understand concepts, identify learning gaps and improve their knowledge through interactive AI-powered learning.

## 🎯 Problem Statement

Students often read study materials without knowing whether they truly understand the concepts. Traditional learning methods may not provide personalised feedback or identify topics that require additional practice.

StudyMate AI addresses this problem by transforming study materials into interactive learning experiences.

## 💡 Our Solution

StudyMate AI uses Artificial Intelligence to:

- Analyse uploaded study materials.
- Automatically identify important topics.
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
- Focus on conceptual understanding rather than memorisation.
- Include Why, How, Explain and What-if questions.

### 3. Intelligent Answer Evaluation
- Evaluate students' answers using the uploaded study material.
- Provide scores out of 10.
- Identify correctly answered points.
- Explain missing or incorrect points.
- Suggest improvements.
- Provide supporting quotations from the study material.

### 4. Weak Topic Identification
- Track topic-wise performance.
- Identify topics with average scores below 6/10.
- Display average scores, latest scores and total attempts.

### 5. Personalised Practice
- Generate additional questions for weak topics.
- Allow students to practise topics where they need improvement.
- Evaluate new answers and update learning performance.

### 6. Multilingual Support
- Generate questions in the selected language.
- Provide feedback in the selected language.
- Currently supports English and Tamil.

### 7. Learning Performance Dashboard
- Display topic-wise average scores.
- Track latest scores.
- Track the number of attempts.
- Monitor overall learning progress.

### 8. Study Material Management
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
| Python-dotenv | Environment variable management |

## 🏗️ Project Structure

```text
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
```

## ⚙️ Installation and Setup

Follow these steps to run StudyMate AI on your computer.

### Step 1: Clone the repository

```bash
git clone https://github.com/malathy-analytics/-StudyMate-AI.git StudyMate-AI
```

### Step 2: Open the project folder

```bash
cd StudyMate-AI
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure the Gemini API key

1. Create a file named `.env` in the project folder.
2. Add the following line:

```env
GEMINI_API_KEY=your_gemini_api_key
```

3. Replace `your_gemini_api_key` with your own Gemini API key.

**Important:** Never upload your `.env` file or expose your API key publicly.

### Step 7: Run the application

```bash
python -m streamlit run app.py
```

The application will open in your web browser.

## 📊 Expected Workflow

1. Upload a PDF or TXT study material.
2. Allow StudyMate AI to extract and analyse the content.
3. View automatically identified topics.
4. Select a topic for practice.
5. Generate AI-powered questions.
6. Submit written answers.
7. Receive scores and personalised feedback.
8. View topic-wise learning performance.
9. Practise weak topics to improve understanding.

## 🌟 What Makes StudyMate AI Different?

StudyMate AI focuses on **understanding rather than memorisation**.

It combines AI-powered question generation, answer evaluation, performance tracking and personalised practice in one application.

By identifying learning gaps and encouraging students to practise weaker topics, StudyMate AI aims to make learning more interactive, personalised and effective.

## 🔮 Future Enhancements

The following features are planned for future development:

- Adaptive question difficulty.
- OCR support for scanned study materials.
- Voice-based answer submission.
- Spaced repetition for better revision.
- Support for additional languages.
- More detailed source-page references.

## 🏆 Hackathon Project

- **Project Name:** StudyMate AI
- **Hackathon:** Edvinci AI Hackathon 2026
- **Track:** AI for Learning
- **Problem Statement:** PS-01

## 👩‍💻 Developer

**Developed by Malathy R R**

A student project focused on making learning more interactive, personalised and accessible through Artificial Intelligence.
