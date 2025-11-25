"""
Test script to verify all components are working
Run this after installing Python and dependencies
"""

import sys

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing Python version...")
    print(f"Python {sys.version}")
    print()
    
    tests = {
        'streamlit': 'Web interface',
        'moviepy': 'Video processing',
        'speech_recognition': 'Speech transcription',
        'pydub': 'Audio processing',
        'PIL': 'Image support'
    }
    
    failed = []
    passed = []
    
    for module, description in tests.items():
        try:
            __import__(module)
            print(f"✅ {description} ({module})")
            passed.append(module)
        except ImportError as e:
            print(f"❌ {description} ({module}) - NOT INSTALLED")
            failed.append(module)
    
    print()
    print("=" * 60)
    print(f"Results: {len(passed)} passed, {len(failed)} failed")
    print("=" * 60)
    
    if failed:
        print("\n⚠️ Missing packages. Install with:")
        print("pip install -r requirements.txt")
        return False
    else:
        print("\n🎉 All packages installed successfully!")
        return True

def test_ffmpeg():
    """Test if FFmpeg is available"""
    import subprocess
    print("\nTesting FFmpeg...")
    try:
        result = subprocess.run(
            ['ffmpeg', '-version'],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            print("✅ FFmpeg is installed")
            version_line = result.stdout.split('\n')[0]
            print(f"   {version_line}")
            return True
        else:
            print("❌ FFmpeg found but returned error")
            return False
    except FileNotFoundError:
        print("❌ FFmpeg not found")
        print("   Please install FFmpeg and add to PATH")
        return False
    except Exception as e:
        print(f"❌ Error testing FFmpeg: {e}")
        return False

def test_file_structure():
    """Check if all necessary files exist"""
    from pathlib import Path
    
    print("\nChecking file structure...")
    
    required_files = [
        'app.py',
        'video_processor.py',
        'transcription.py',
        'evaluator.py',
        'requirements.txt',
        'README.md'
    ]
    
    all_exist = True
    for file in required_files:
        if Path(file).exists():
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING")
            all_exist = False
    
    return all_exist

def main():
    print("=" * 60)
    print("ENGLISH SPEAKING EVALUATION ASSISTANT")
    print("System Check")
    print("=" * 60)
    print()
    
    # Test imports
    imports_ok = test_imports()
    
    # Test FFmpeg
    ffmpeg_ok = test_ffmpeg()
    
    # Test file structure
    files_ok = test_file_structure()
    
    print()
    print("=" * 60)
    print("FINAL RESULT")
    print("=" * 60)
    
    if imports_ok and ffmpeg_ok and files_ok:
        print("✅ All systems ready!")
        print()
        print("To start the application, run:")
        print("streamlit run app.py")
    else:
        print("⚠️ Some components are missing")
        print()
        if not imports_ok:
            print("→ Install Python packages: pip install -r requirements.txt")
        if not ffmpeg_ok:
            print("→ Install FFmpeg (see INSTALLATION.md)")
        if not files_ok:
            print("→ Make sure all files are in the same folder")
    
    print()

if __name__ == "__main__":
    main()
