"""
Video processing module for extracting audio from video files
"""
from moviepy import VideoFileClip
import os

def extract_audio_from_video(video_path, output_audio_path):
    """
    Extract audio from video file and save as WAV
    
    Args:
        video_path (str): Path to the input video file
        output_audio_path (str): Path where the audio file will be saved
    
    Returns:
        str: Path to the extracted audio file, or None if failed
    """
    try:
        print(f"Loading video from: {video_path}")
        
        # Load video file
        video = VideoFileClip(video_path)
        
        # Extract audio
        audio = video.audio
        
        if audio is None:
            print("Error: Video has no audio track")
            video.close()
            return None
        
        # Save audio as WAV file
        print(f"Saving audio to: {output_audio_path}")
        audio.write_audiofile(
            str(output_audio_path),
            codec='pcm_s16le',  # WAV format
            fps=16000,  # 16kHz sample rate (good for speech recognition)
            nbytes=2,
            buffersize=2000,
            logger=None  # Suppress moviepy logs
        )
        
        # Clean up
        audio.close()
        video.close()
        
        print("Audio extraction completed successfully!")
        return str(output_audio_path)
        
    except Exception as e:
        print(f"Error extracting audio: {str(e)}")
        return None

def get_video_duration(video_path):
    """
    Get the duration of a video file in seconds
    
    Args:
        video_path (str): Path to the video file
    
    Returns:
        float: Duration in seconds, or None if failed
    """
    try:
        video = VideoFileClip(video_path)
        duration = video.duration
        video.close()
        return duration
    except Exception as e:
        print(f"Error getting video duration: {str(e)}")
        return None
