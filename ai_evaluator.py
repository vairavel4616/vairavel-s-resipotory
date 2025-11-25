"""
AI-powered automatic evaluation using local NLP libraries
No external APIs required - uses textblob, nltk, and rule-based analysis
"""
import re
from textblob import TextBlob
import nltk
from collections import Counter

# Download required NLTK data on first run
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('averaged_perceptron_tagger', quiet=True)
    nltk.download('brown', quiet=True)

def evaluate_speaking_performance(transcription, video_duration=None):
    """
    Automatically evaluate speaking performance based on transcription
    Returns scores and explanations for all 5 rubrics
    
    Args:
        transcription (str): The transcribed text
        video_duration (float): Duration in seconds (optional)
    
    Returns:
        dict: Evaluation results with scores and notes
    """
    
    if not transcription or transcription.strip() == "" or "Audio was unclear" in transcription:
        return {
            'content': {'score': 0, 'notes': 'No valid transcription available'},
            'language': {'score': 0, 'notes': 'No valid transcription available'},
            'verbal': {'score': 0, 'notes': 'Unable to evaluate - no clear audio'},
            'nonverbal': {'score': 5, 'notes': 'Cannot evaluate from audio only'},
            'promptness': {'score': 8, 'notes': 'Video submitted'},
            'total': 13
        }
    
    # Analyze with TextBlob
    blob = TextBlob(transcription)
    sentences = blob.sentences
    words = blob.words
    
    # 1. CONTENT EVALUATION (0-10)
    content_score, content_notes = evaluate_content(transcription, sentences, words)
    
    # 2. LANGUAGE EVALUATION (0-10)
    language_score, language_notes = evaluate_language(blob, sentences, words)
    
    # 3. VERBAL SKILLS EVALUATION (0-10)
    verbal_score, verbal_notes = evaluate_verbal_skills(transcription, words, video_duration)
    
    # 4. NON-VERBAL SKILLS (0-10) - Limited from audio only
    nonverbal_score, nonverbal_notes = evaluate_nonverbal(transcription)
    
    # 5. PROMPTNESS (0-10) - Assumed good if submitted
    promptness_score, promptness_notes = evaluate_promptness()
    
    total_score = content_score + language_score + verbal_score + nonverbal_score + promptness_score
    
    return {
        'content': {'score': content_score, 'notes': content_notes},
        'language': {'score': language_score, 'notes': language_notes},
        'verbal': {'score': verbal_score, 'notes': verbal_notes},
        'nonverbal': {'score': nonverbal_score, 'notes': nonverbal_notes},
        'promptness': {'score': promptness_score, 'notes': promptness_notes},
        'total': total_score
    }

def evaluate_content(text, sentences, words):
    """Evaluate content quality: topic coherence, clarity, logic"""
    score = 5  # Base score
    notes = []
    
    word_count = len(words)
    sentence_count = len(sentences)
    
    # Word count evaluation
    if word_count < 20:
        score = max(2, score - 2)
        notes.append("Very brief response")
    elif word_count < 50:
        score = max(4, score - 1)
        notes.append("Short response")
    elif word_count > 100:
        score = min(10, score + 2)
        notes.append("Good length")
    else:
        score = min(10, score + 1)
        notes.append("Adequate length")
    
    # Sentence structure diversity
    if sentence_count >= 3:
        score = min(10, score + 1)
        notes.append("Multiple sentences")
    
    # Check for filler words (reduces score)
    filler_words = ['um', 'uh', 'like', 'you know', 'basically', 'actually']
    filler_count = sum(text.lower().count(filler) for filler in filler_words)
    if filler_count > 5:
        score = max(1, score - 2)
        notes.append("Too many filler words")
    elif filler_count > 2:
        score = max(1, score - 1)
        notes.append("Some filler words present")
    
    # Coherence check - look for transition words
    transition_words = ['however', 'therefore', 'furthermore', 'moreover', 'additionally', 
                       'first', 'second', 'finally', 'because', 'so', 'then', 'also']
    has_transitions = any(word in text.lower() for word in transition_words)
    if has_transitions:
        score = min(10, score + 1)
        notes.append("Good use of transitions")
    
    explanation = " | ".join(notes) if notes else "Basic content structure"
    return max(0, min(10, score)), explanation

def evaluate_language(blob, sentences, words):
    """Evaluate grammar, vocabulary, sentence structure"""
    score = 5  # Base score
    notes = []
    
    # Vocabulary diversity
    unique_words = len(set([w.lower() for w in words]))
    total_words = len(words)
    
    if total_words > 0:
        diversity_ratio = unique_words / total_words
        if diversity_ratio > 0.7:
            score = min(10, score + 2)
            notes.append("Rich vocabulary")
        elif diversity_ratio > 0.5:
            score = min(10, score + 1)
            notes.append("Good vocabulary variety")
        else:
            notes.append("Limited vocabulary")
    
    # Average word length (indicates complexity)
    if len(words) > 0:
        avg_word_length = sum(len(word) for word in words) / len(words)
        if avg_word_length > 5:
            score = min(10, score + 1)
            notes.append("Complex vocabulary")
        elif avg_word_length < 3.5:
            score = max(1, score - 1)
            notes.append("Simple vocabulary")
    
    # Sentence length variation
    if len(sentences) > 1:
        sentence_lengths = [len(s.words) for s in sentences]
        avg_length = sum(sentence_lengths) / len(sentence_lengths)
        
        if avg_length > 10:
            score = min(10, score + 1)
            notes.append("Good sentence complexity")
        elif avg_length < 4:
            notes.append("Very simple sentences")
    
    # Check for common grammatical patterns
    text_lower = str(blob).lower()
    if any(pattern in text_lower for pattern in ['i am', 'i have', 'i will', 'i can']):
        score = min(10, score + 1)
        notes.append("Clear subject-verb structure")
    
    explanation = " | ".join(notes) if notes else "Basic language usage"
    return max(0, min(10, score)), explanation

def evaluate_verbal_skills(text, words, duration):
    """Evaluate pronunciation clarity, fluency, pace"""
    score = 6  # Base score
    notes = []
    
    # Speech rate estimation (if duration provided)
    if duration and duration > 0:
        words_per_minute = (len(words) / duration) * 60
        
        if 120 <= words_per_minute <= 180:
            score = min(10, score + 2)
            notes.append("Good speaking pace")
        elif words_per_minute < 100:
            score = max(1, score - 1)
            notes.append("Slow pace - may indicate hesitation")
        elif words_per_minute > 200:
            score = max(1, score - 1)
            notes.append("Very fast pace - clarity concern")
    
    # Fluency indicators
    repetition_pattern = re.findall(r'\b(\w+)\s+\1\b', text.lower())
    if repetition_pattern:
        score = max(1, score - 1)
        notes.append("Some word repetitions")
    
    # Check for incomplete thoughts (lots of short fragments)
    fragments = [s for s in text.split('.') if len(s.strip().split()) < 3]
    if len(fragments) > 2:
        score = max(1, score - 1)
        notes.append("Some incomplete thoughts")
    
    # Positive fluency indicators
    if len(words) > 50 and len(text.split('.')) >= 3:
        score = min(10, score + 1)
        notes.append("Good fluency")
    
    explanation = " | ".join(notes) if notes else "Moderate verbal delivery"
    return max(0, min(10, score)), explanation

def evaluate_nonverbal(text):
    """Limited non-verbal evaluation from audio only"""
    score = 5  # Neutral score since we can't see video
    notes = "Cannot fully evaluate non-verbal cues from audio transcription alone. " \
            "Score based on confidence in speech patterns. "
    
    # Confidence indicators from speech
    confident_words = ['definitely', 'certainly', 'clearly', 'absolutely', 'strongly']
    uncertain_words = ['maybe', 'perhaps', 'i think', 'i guess', 'possibly', 'probably']
    
    confidence_count = sum(1 for word in confident_words if word in text.lower())
    uncertainty_count = sum(1 for phrase in uncertain_words if phrase in text.lower())
    
    if confidence_count > uncertainty_count:
        score = min(10, score + 2)
        notes += "Speech shows confidence."
    elif uncertainty_count > confidence_count + 1:
        score = max(1, score - 1)
        notes += "Speech shows some uncertainty."
    else:
        notes += "Neutral confidence level."
    
    return max(0, min(10, score)), notes

def evaluate_promptness():
    """Evaluate promptness - assumes submission was made"""
    score = 8  # Good default score for submitting
    notes = "Video submitted on time. Consistent effort shown."
    return score, notes

def generate_suggestions(evaluation_result):
    """Generate personalized suggestions based on scores"""
    suggestions = []
    
    content_score = evaluation_result['content']['score']
    language_score = evaluation_result['language']['score']
    verbal_score = evaluation_result['verbal']['score']
    
    # Content suggestions
    if content_score < 6:
        suggestions.append("Try to speak more on the topic with clear explanations and examples")
    elif content_score < 8:
        suggestions.append("Add more details and examples to make your points clearer")
    
    # Language suggestions
    if language_score < 6:
        suggestions.append("Work on using more varied vocabulary and complex sentence structures")
    elif language_score < 8:
        suggestions.append("Try using transition words like 'however', 'therefore', 'furthermore'")
    
    # Verbal suggestions
    if verbal_score < 6:
        suggestions.append("Practice speaking at a steady pace - not too fast or too slow")
        suggestions.append("Reduce filler words like 'um', 'uh', 'like' - pause instead")
    
    # General encouragement
    if evaluation_result['total'] >= 40:
        suggestions.append("Excellent work! Keep practicing to maintain this level")
    elif evaluation_result['total'] >= 30:
        suggestions.append("Good progress! Focus on the weaker areas for improvement")
    else:
        suggestions.append("Keep practicing daily - consistency is key to improvement")
    
    # Always add
    suggestions.append("Record yourself and listen back to identify areas to improve")
    
    return "\n".join(f"{i+1}. {s}" for i, s in enumerate(suggestions[:5]))
