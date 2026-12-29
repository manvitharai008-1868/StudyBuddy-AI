# StudyBuddy AI – Intelligent Study Assistant

An AI-powered study assistant built using Python and Google's Gemini API. StudyBuddy AI helps students understand concepts, prepare for exams, practise quizzes, generate flashcards and learn from PDF study materials.

## Features

1. **AI Study Chatbot** – Answers academic questions with simple explanations and examples.
2. **Interactive Quiz Generator** – Generates multiple-choice questions and evaluates answers.
3. **Flashcard Generator** – Creates flashcards for active recall and practice.
4. **Notes Summarizer** – Converts study notes into concise summaries.
5. **PDF Question Answering** – Allows students to ask questions from uploaded PDF documents.
6. **PDF Summarizer** – Generates summaries from PDF study materials.
7. **Study Materials Library** – Saves and views generated study materials.
8. **Study Progress Tracker** – Records quiz performance.
9. **Weak Topic Detection** – Identifies topics that need more revision.
10. **Personalized Revision Plan** – Suggests revision priorities based on quiz performance.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI Python SDK
- Python Dotenv
- PyPDF
- JSON
- Retrieval-Augmented Generation (RAG) approach using keyword-based document retrieval

## Project Structure

```text
StudyBuddy-AI/
│
├── main.py
├── chatbot.py
├── config.py
├── prompts.py
├── quiz.py
├── flashcards.py
├── summarizer.py
├── pdf_reader.py
├── pdf_qa.py
├── pdf_summarizer.py
├── retriever.py
├── file_manager.py
├── library.py
├── progress_tracker.py
├── weak_topic_detector.py
├── revision_recommender.py
│
├── study_materials/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd StudyBuddy-AI
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Configure the API key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=your_available_model_name
```

Never upload your real API key to GitHub.

### 4. Run the application

```bash
python main.py
```

## How It Works

StudyBuddy AI accepts student questions and study notes, uses the Gemini API to generate educational responses, and provides learning tools such as quizzes and flashcards.

For PDF question answering, the application extracts document text, divides it into chunks, retrieves relevant chunks using keyword matching, and sends the selected context to the AI model.

Quiz performance is stored locally in a JSON file and used to identify topics that may need additional revision.

## Future Enhancements

- Web-based user interface
- Semantic vector search for PDF retrieval
- AI-generated educational diagrams
- Voice-based learning assistance
- Chapter-wise learning analytics
- Personalized study recommendations

## Security

- API credentials are stored in environment variables.
- `.env` is excluded from Git using `.gitignore`.
- User study progress is stored locally.

## Author

StudyBuddy AI – Generative AI Internship Project

## License

This project is intended for educational and internship purposes.

