# Quick Start Guide

## Installation (Windows)

### 1. Install FFmpeg
```powershell
# Option 1: Using Chocolatey (easiest)
choco install ffmpeg

# Option 2: Manual installation
# Download from https://ffmpeg.org/download.html
# Extract and add to Windows PATH
```

### 2. Install Python Packages
```powershell
pip install -r requirements.txt
```

## Running the Application

```powershell
streamlit run app.py
```

The application will open automatically in your browser at `http://localhost:8501`

## How to Use

1. **Upload Video**: Enter student details and upload video
2. **Extract & Transcribe**: Click the button to process the video
3. **Evaluate**: Score each rubric (0-10) and add notes
4. **View Results**: See scores, transcription, and download report

## Rubrics (Total: 50 marks)

| Rubric | Score | What to Evaluate |
|--------|-------|------------------|
| Content | 0-10 | Topic, clarity, logic, explanation |
| Language | 0-10 | Grammar, vocabulary, structure, fluency |
| Verbal Skills | 0-10 | Pronunciation, tone, intonation |
| Non-Verbal | 0-10 | Eye contact, expressions, posture |
| Promptness | 0-10 | Timeliness, consistency, effort |

## Common Issues

**Internet Required**: Google Speech Recognition needs internet  
**Clear Audio**: Ensure good audio quality for better transcription  
**Supported Formats**: MP4, MOV, AVI, MKV, WebM

---

Need help? Check README.md for detailed instructions.
