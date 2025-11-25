"""
Audio transcription module using SpeechRecognition library
"""
import speech_recognition as sr
from pydub import AudioSegment
from pydub.silence import split_on_silence
import os

def transcribe_audio(audio_path, method="google"):
    """
    Transcribe audio file to text
    
    Args:
        audio_path (str): Path to the audio file (WAV format)
        method (str): Recognition method - "google" (default) or "sphinx" (offline)
    
    Returns:
        str: Transcribed text, or None if failed
    """
    recognizer = sr.Recognizer()
    
    try:
        print(f"Loading audio from: {audio_path}")
        
        # Load audio file
        with sr.AudioFile(audio_path) as source:
            # Adjust for ambient noise
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            
            # Record audio data
            audio_data = recognizer.record(source)
        
        print("Transcribing audio...")
        
        # Transcribe using selected method
        if method == "google":
            # Google Speech Recognition (requires internet)
            text = recognizer.recognize_google(audio_data)
        elif method == "sphinx":
            # CMU Sphinx (offline, less accurate)
            text = recognizer.recognize_sphinx(audio_data)
        else:
            print(f"Unknown method: {method}")
            return None
        
        print("Transcription completed!")
        return text
        
    except sr.UnknownValueError:
        print("Speech recognition could not understand the audio")
        return "[ Audio was unclear - transcription not possible ]"
    except sr.RequestError as e:
        print(f"Could not request results from speech recognition service; {e}")
        return None
    except Exception as e:
        print(f"Error during transcription: {str(e)}")
        return None

def transcribe_long_audio(audio_path, method="google"):
    """
    Transcribe long audio files by splitting on silence
    Better for videos longer than 1 minute
    
    Args:
        audio_path (str): Path to the audio file
        method (str): Recognition method
    
    Returns:
        str: Transcribed text, or None if failed
    """
    try:
        print(f"Loading audio for long transcription: {audio_path}")
        
        # Load audio with pydub
        sound = AudioSegment.from_wav(audio_path)
        
        # Split audio on silence
        chunks = split_on_silence(
            sound,
            min_silence_len=500,  # minimum silence length in ms
            silence_thresh=sound.dBFS - 14,  # silence threshold
            keep_silence=250  # keep some silence at edges
        )
        
        print(f"Audio split into {len(chunks)} chunks")
        
        # Create temp directory for chunks
        temp_dir = "temp_chunks"
        os.makedirs(temp_dir, exist_ok=True)
        
        recognizer = sr.Recognizer()
        full_text = []
        
        # Process each chunk
        for i, chunk in enumerate(chunks):
            chunk_path = f"{temp_dir}/chunk{i}.wav"
            chunk.export(chunk_path, format="wav")
            
            try:
                with sr.AudioFile(chunk_path) as source:
                    audio_data = recognizer.record(source)
                    
                    if method == "google":
                        text = recognizer.recognize_google(audio_data)
                    else:
                        text = recognizer.recognize_sphinx(audio_data)
                    
                    full_text.append(text)
                    print(f"Chunk {i+1}/{len(chunks)} transcribed")
                    
            except (sr.UnknownValueError, sr.RequestError):
                print(f"Chunk {i+1} could not be transcribed")
                continue
            finally:
                # Clean up chunk file
                if os.path.exists(chunk_path):
                    os.remove(chunk_path)
        
        # Clean up temp directory
        if os.path.exists(temp_dir):
            os.rmdir(temp_dir)
        
        # Combine all transcriptions
        result = " ".join(full_text)
        print("Long audio transcription completed!")
        return result if result else "[ Transcription failed ]"
        
    except Exception as e:
        print(f"Error during long transcription: {str(e)}")
        return None

def transcribe_with_timestamps(audio_path, method="google"):
    """
    Transcribe audio and attempt to provide timestamps
    (Note: Basic implementation - advanced timestamp requires specialized libraries)
    
    Args:
        audio_path (str): Path to the audio file
        method (str): Recognition method
    
    Returns:
        str: Transcribed text with basic timing info
    """
    # For basic version, just use regular transcription
    # Advanced timestamp tracking would require additional libraries
    return transcribe_audio(audio_path, method)
