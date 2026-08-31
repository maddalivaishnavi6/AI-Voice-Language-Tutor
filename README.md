# 🎤 AI Voice Language Tutor

Speak naturally. Learn confidently. Improve with AI.

## 📌 About the Project

AI Voice Language Tutor is an AI-powered English language learning application.

It allows users to speak English using their microphone and receive AI-powered feedback on their spoken sentences.

The application analyzes the user's speech and provides:

- Speech transcription
- Grammar feedback
- Vocabulary feedback
- Corrected sentence
- Overall feedback
- AI voice correction

---

## ✨ Features

### 🎤 Voice Recording

Users can record their English sentences directly using their computer microphone.

### 📝 Speech Transcription

The recorded speech is processed and converted into text.

### 🤖 AI Language Analysis

Gemini AI analyzes the user's English and provides useful language-learning feedback.

### ✏️ Sentence Correction

The application provides a corrected or more natural version of the user's sentence when improvement is needed.

### 📚 Grammar Feedback

The AI explains grammar issues and helps the learner understand how to improve.

### 💡 Vocabulary Feedback

The AI evaluates vocabulary usage and can suggest more natural alternatives.

### 🌟 Overall Feedback

The learner receives a short overall assessment of their English.

### 🔊 AI Voice Correction

The corrected sentence can be played as audio so the learner can listen to the recommended version.

### 🎨 Interactive Interface

The application provides a simple and colorful interface designed for easy speaking practice.

---

## 🏗️ How It Works

The application follows this flow:

🎤 User speaks

↓

🎧 Browser records the voice

↓

📤 Audio is sent to the FastAPI backend

↓

📝 Speech is converted into text

↓

🤖 Gemini AI analyzes the English

↓

✏️ Corrected sentence is generated

↓

📚 Grammar feedback is generated

↓

💡 Vocabulary feedback is generated

↓

🌟 Overall feedback is generated

↓

🔊 Corrected sentence is converted to audio

↓

👤 User listens and learns

---

## 🛠️ Technology Used

### Frontend

- HTML
- CSS
- JavaScript
- Browser MediaRecorder API

### Backend

- Python
- FastAPI
- Uvicorn

### AI

- Google Gemini API

### Speech

- Microphone audio recording
- AI-powered speech processing
- Text-to-speech generation

---

## 📁 Project Structure

```text
AI-Voice-Language-Tutor/
│
├── app/
│   └── main.py
│
├── index.html
├── README.md
├── .env.example
└── .gitignore
🔐 .env and .venv are kept locally and should not be uploaded to GitHub.

🚀 Setup Instructions
1. Install Python

Make sure Python 3.10 or a newer compatible version is installed.

Check your Python version:

python --version
2. Clone the Repository

After the GitHub repository is created, clone it using:

git clone YOUR_GITHUB_REPOSITORY_URL

Then enter the project folder:

cd AI-Voice-Language-Tutor
3. Create a Virtual Environment

Run:

python -m venv .venv
4. Activate the Virtual Environment
Windows PowerShell
.venv\Scripts\Activate.ps1
Windows Command Prompt
.venv\Scripts\activate

After activation, you should see:

(.venv)

in the terminal.

5. Install Dependencies

Run:

python -m pip install fastapi uvicorn python-multipart google-genai

The main dependencies are:

FastAPI
Uvicorn
python-multipart
Google GenAI
🔑 API Key Setup

The application requires a Gemini API key.

Create a file named:

.env

in the main project folder.

Add:

GEMINI_API_KEY=your_gemini_api_key_here

Replace your_gemini_api_key_here with your actual Gemini API key.

⚠️ Important Security Rule

Never upload your real .env file or API key to GitHub.

The .env file should be included in .gitignore.

▶️ Running the Application

The application has two parts:

FastAPI backend
Frontend website

Both need to be running.

6. Start the Backend

Open a terminal inside the project folder.

Run:

python -m uvicorn app.main:app --reload --port 8001

The backend will run at:

http://127.0.0.1:8001

You should see:

Application startup complete.
Important

Keep this terminal open.

7. Start the Frontend

Open a second terminal in the project folder.

Run:

python -m http.server 5500

Then open this address in your browser:

http://127.0.0.1:5500/index.html
🎤 How to Use
Step 1

Open the website.

Step 2

Allow microphone permission when the browser asks.

Step 3

Click the:

🎤 Microphone button

Step 4

Speak an English sentence.

For example:

I am learning English every day.
Step 5

Click the stop button.

Step 6

Click:

✨ Analyze My English
Step 7

Wait for the AI analysis.

The application will display:

🎤 What You Said

Your speech transcription.

✅ Corrected Sentence

A corrected or improved sentence when necessary.

📚 Grammar Feedback

Explanation of grammar usage.

💡 Vocabulary Feedback

Vocabulary analysis and suggestions.

🌟 Overall Feedback

Overall learning feedback.

🔊 AI Voice Correction

Audio of the corrected sentence.

🧠 AI Approach

Gemini AI is used to analyze the learner's spoken English.

The AI evaluates:

Grammar
Sentence structure
Vocabulary
Naturalness
Sentence usage
Overall clarity

The feedback is presented in separate sections to make it easy for learners to understand.

The application is designed to avoid unnecessary corrections when a sentence is already grammatically correct and natural.

🛡️ Error Handling

The application handles common issues such as:

Microphone permission errors
Missing audio
Audio processing errors
Backend connection errors
Invalid requests
AI processing errors

The frontend displays an error message when the analysis cannot be completed.

⚙️ Assumptions

The application assumes that:

The user has a working microphone.
The browser supports microphone recording.
Microphone permission is granted.
Internet access is available.
A valid Gemini API key is configured.
The FastAPI backend is running on port 8001.
The frontend is running on port 5500.
⚠️ Limitations
The application requires an active internet connection for Gemini API processing.
A valid Gemini API key is required.
Speech transcription accuracy may decrease because of background noise, unclear speech, or poor microphone quality.
The current application primarily focuses on English language practice.
AI-generated feedback may occasionally require human judgment.
The current version does not permanently store learner progress.
Long or unclear recordings may produce less accurate transcription or analysis.
The application is a learning prototype and is not intended to replace professional language assessment or certification.
🚀 Future Improvements

Possible future improvements include:

📈 Learner progress tracking
📊 Speaking performance scores
🏆 Achievement badges
🎯 Adaptive learning difficulty
🌍 Multiple language support
💬 AI conversation practice
📅 Learning history
🔊 Multiple AI voice options
🗣️ Pronunciation-focused feedback
📱 Improved mobile experience
🔐 Security

The Gemini API key is stored using an environment variable instead of being hard-coded into the application.

The real .env file must never be committed to GitHub.

🤖 AI Coding Assistant Disclosure

AI coding assistance was used during development for coding guidance, debugging support, UI development assistance, and documentation support.

The final project was reviewed and tested by the developer.

🎯 Project Objective

The objective of this project is to demonstrate how speech processing and large language models can be combined to create an interactive English language learning experience.

The complete pipeline is:

Speech
  ↓
Transcription
  ↓
Gemini AI Analysis
  ↓
Grammar & Vocabulary Feedback
  ↓
Sentence Correction
  ↓
Text-to-Speech

The goal is to provide learners with an interactive way to practice English and receive immediate AI-powered feedback.