# English Speaking Evaluation Assistant

A complete application for evaluating daily speaking videos in a 30-day English speaking improvement program.

## Features

✅ **Video Upload** - Support for MP4, MOV, AVI, MKV, and WebM formats  
✅ **Audio Extraction** - Automatic audio extraction from video files  
✅ **Speech Transcription** - Converts speech to text using Google Speech Recognition  
✅ **Comprehensive Evaluation** - 5 rubrics scoring system (50 marks total):
  - Content (0-10)
  - Language (0-10)
  - Verbal Skills (0-10)
  - Non-Verbal Skills (0-10)
  - Daily Video Promptness (0-10)
✅ **Detailed Reports** - Generate and download evaluation reports  
✅ **User-Friendly Interface** - Clean web-based interface using Streamlit

## Installation

### Prerequisites

1. **Python 3.8 or higher** installed on your system
2. **FFmpeg** installed (required for video/audio processing)

#### Install FFmpeg on Windows:
```powershell
# Using Chocolatey (recommended)
choco install ffmpeg

# OR download from: https://ffmpeg.org/download.html
# Extract and add to PATH
```

### Step 1: Clone or Download

Download this project to your computer.

### Step 2: Install Python Dependencies

Open PowerShell in the project folder and run:

```powershell
pip install -r requirements.txt
```

### Step 3: Install Additional System Dependencies

For audio processing (PyAudio alternative):
```powershell
pip install pipwin
pipwin install pyaudio
```

Note: If you encounter issues with PyAudio, the application will still work with Google Speech Recognition.

## Usage

### Starting the Application

1. Open PowerShell in the project folder
2. Run the following command:

```powershell
streamlit run app.py
```

3. The application will automatically open in your default web browser
4. If it doesn't open automatically, navigate to: `http://localhost:8501`

### Using the Application

#### Tab 1: Upload & Transcribe
1. Enter student information (name, day number, date)
2. Upload the speaking video
3. Click "Extract Audio & Transcribe"
4. Wait for processing (may take 1-2 minutes depending on video length)
5. View the transcription

#### Tab 2: Evaluate
1. Review the transcription
2. Score each of the 5 rubrics (0-10 points each):
   - **Content**: Topic relevance, clarity, logic, explanation
   - **Language**: Grammar, vocabulary, sentence structure, fluency
   - **Verbal Skills**: Pronunciation, tone, intonation, smoothness
   - **Non-Verbal Skills**: Eye contact, expressions, posture, confidence
   - **Promptness**: Timeliness, consistency, effort, improvement
3. Add notes for each category
4. Provide 3-5 suggestions for improvement
5. Click "Generate Evaluation Report"

#### Tab 3: View Results
1. Review the complete evaluation
2. See score breakdown with progress bars
3. Read the full transcription
4. View suggestions
5. Download the report as a text file

## File Structure

```
├── app.py                    # Main Streamlit application
├── video_processor.py        # Video to audio extraction
├── transcription.py          # Speech-to-text transcription
├── evaluator.py              # Report generation
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── uploads/                  # Uploaded videos (auto-created)
├── audio_files/              # Extracted audio (auto-created)
└── reports/                  # Generated reports (auto-created)
```

## Troubleshooting

### Issue: "MoviePy Error"
**Solution**: Make sure FFmpeg is installed and added to your system PATH

### Issue: "Speech Recognition Failed"
**Solution**: 
- Check your internet connection (Google Speech Recognition requires internet)
- Ensure the audio is clear and audible
- Try re-recording with better audio quality

### Issue: "Module not found"
**Solution**: Run `pip install -r requirements.txt` again

### Issue: Video format not supported
**Solution**: Convert your video to MP4 format using any video converter

## Technical Details

### Transcription Methods

The application uses **Google Speech Recognition** by default:
- ✅ Free to use
- ✅ Good accuracy
- ✅ Requires internet connection
- ✅ Supports multiple languages

### Audio Processing

- Videos are converted to WAV format (16kHz, 16-bit)
- Optimized for speech recognition
- Ambient noise reduction applied

### Scoring System

Total: **50 marks**
- Each rubric: **10 marks**
- Performance levels:
  - 45-50: Excellent
  - 40-44: Very Good
  - 35-39: Good
  - 30-34: Satisfactory
  - 25-29: Needs Improvement
  - Below 25: Needs Significant Improvement

## Future Enhancements

- 📊 Progress tracking across 30 days
- 📈 Statistical analysis and charts
- 🎯 Personalized improvement recommendations
- 🔊 Audio quality analysis
- 📱 Mobile app version
- 🌐 Multi-language support

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Ensure all prerequisites are installed
3. Verify internet connection for transcription

## License

This project is created for educational purposes.

---

**Happy Learning! Keep practicing your English speaking skills! 🎤**
