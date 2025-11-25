import streamlit as st
import os
from pathlib import Path
import datetime
from video_processor import extract_audio_from_video
from transcription import transcribe_audio
from evaluator import generate_evaluation_report, generate_pdf_report
from ai_evaluator import evaluate_speaking_performance, generate_suggestions

# Configure page
st.set_page_config(
    page_title="English Speaking Evaluation Assistant",
    page_icon="🎤",
    layout="wide"
)

# Create necessary directories
UPLOAD_DIR = Path("uploads")
AUDIO_DIR = Path("audio_files")
REPORTS_DIR = Path("reports")

for directory in [UPLOAD_DIR, AUDIO_DIR, REPORTS_DIR]:
    directory.mkdir(exist_ok=True)

def main():
    st.title("🎤 English Speaking Evaluation Assistant")
    st.markdown("### 30-Day Speaking Program Evaluator")
    
    # Sidebar for user info
    with st.sidebar:
        st.header("Student Information")
        student_name = st.text_input("Student Name", "")
        day_number = st.number_input("Day Number", min_value=1, max_value=30, value=1)
        submission_date = st.date_input("Submission Date", datetime.date.today())
        
    # Main content
    tab1, tab2, tab3, tab4 = st.tabs(["📤 Upload & Transcribe", "📝 Evaluate", "📊 View Results", "📈 All Days Progress"])
    
    with tab1:
        st.header("Step 1: Upload Video")
        uploaded_file = st.file_uploader(
            "Choose a video file",
            type=['mp4', 'mov', 'avi', 'mkv', 'webm'],
            help="Upload the student's daily speaking video"
        )
        
        if uploaded_file is not None:
            # Save uploaded file
            video_path = UPLOAD_DIR / f"{student_name}_day{day_number}_{uploaded_file.name}"
            with open(video_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            st.success(f"✅ Video uploaded: {uploaded_file.name}")
            
            # Display video
            st.video(str(video_path))
            
            # Process button
            if st.button("🎵 Extract Audio & Transcribe", type="primary"):
                with st.spinner("Extracting audio from video..."):
                    audio_path = extract_audio_from_video(
                        str(video_path),
                        AUDIO_DIR / f"{student_name}_day{day_number}.wav"
                    )
                
                if audio_path:
                    st.success("✅ Audio extracted successfully!")
                    
                    with st.spinner("Transcribing audio... This may take a moment..."):
                        transcription = transcribe_audio(audio_path)
                    
                    if transcription:
                        st.success("✅ Transcription completed!")
                        
                        # Store in session state
                        st.session_state['transcription'] = transcription
                        st.session_state['video_path'] = str(video_path)
                        st.session_state['audio_path'] = audio_path
                        st.session_state['student_name'] = student_name
                        st.session_state['day_number'] = day_number
                        st.session_state['submission_date'] = submission_date
                        
                        # Display transcription
                        st.subheader("📄 Transcription")
                        st.text_area(
                            "Full Transcription",
                            value=transcription,
                            height=300,
                            disabled=True
                        )
                    else:
                        st.error("❌ Transcription failed. Please try again.")
                else:
                    st.error("❌ Audio extraction failed. Please check the video file.")
    
    with tab2:
        st.header("Step 2: AI Automatic Evaluation")
        
        if 'transcription' not in st.session_state:
            st.warning("⚠️ Please upload and transcribe a video first (Tab 1)")
        else:
            st.info("🤖 AI will automatically evaluate your speaking based on 5 rubrics (50 marks total)")
            
            # Show transcription for reference
            with st.expander("📄 View Transcription"):
                st.text_area("Transcription", st.session_state['transcription'], height=200, disabled=True)
            
            # Auto-evaluation button
            if st.button("🤖 Run AI Evaluation", type="primary", use_container_width=True):
                with st.spinner("🔍 AI is analyzing your speaking performance..."):
                    # Get video duration if available
                    video_duration = None
                    if 'video_path' in st.session_state:
                        from video_processor import get_video_duration
                        video_duration = get_video_duration(st.session_state['video_path'])
                    
                    # Run AI evaluation
                    evaluation = evaluate_speaking_performance(
                        st.session_state['transcription'],
                        video_duration
                    )
                    
                    # Generate suggestions
                    suggestions = generate_suggestions(evaluation)
                    
                    # Store results
                    evaluation_data = {
                        'student_name': st.session_state['student_name'],
                        'day_number': st.session_state['day_number'],
                        'submission_date': st.session_state['submission_date'],
                        'transcription': st.session_state['transcription'],
                        'scores': evaluation,
                        'total_score': evaluation['total'],
                        'suggestions': suggestions
                    }
                    
                    # Generate reports (both text and PDF)
                    report_path = generate_evaluation_report(evaluation_data, REPORTS_DIR)
                    pdf_path = generate_pdf_report(evaluation_data, REPORTS_DIR, password="ghost11")
                    
                    st.session_state['evaluation_data'] = evaluation_data
                    st.session_state['report_path'] = report_path
                    st.session_state['pdf_path'] = pdf_path
                    
                    st.success(f"✅ AI Evaluation completed! Total Score: {evaluation['total']}/50")
                    st.balloons()
                    
            # If evaluation exists, show results immediately
            if 'evaluation_data' in st.session_state:
                st.divider()
                st.subheader("📊 AI Evaluation Results")
                
                data = st.session_state['evaluation_data']
                
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Content", f"{data['scores']['content']['score']}/10")
                    st.caption(data['scores']['content']['notes'])
                    st.progress(data['scores']['content']['score'] / 10)
                    
                    st.metric("Language", f"{data['scores']['language']['score']}/10")
                    st.caption(data['scores']['language']['notes'])
                    st.progress(data['scores']['language']['score'] / 10)
                    
                    st.metric("Verbal Skills", f"{data['scores']['verbal']['score']}/10")
                    st.caption(data['scores']['verbal']['notes'])
                    st.progress(data['scores']['verbal']['score'] / 10)
                
                with col2:
                    st.metric("Non-Verbal", f"{data['scores']['nonverbal']['score']}/10")
                    st.caption(data['scores']['nonverbal']['notes'])
                    st.progress(data['scores']['nonverbal']['score'] / 10)
                    
                    st.metric("Promptness", f"{data['scores']['promptness']['score']}/10")
                    st.caption(data['scores']['promptness']['notes'])
                    st.progress(data['scores']['promptness']['score'] / 10)
                    
                    st.divider()
                    st.metric("TOTAL SCORE", f"{data['total_score']}/50", 
                             delta=f"{((data['total_score']/50)*100):.0f}%")
            
            # Old manual form (hidden)
            with st.expander("🔧 Manual Override (Advanced)", expanded=False):
                st.caption("Only use this if you want to manually adjust the AI scores")
                with st.form("evaluation_form"):
                    st.subheader("1️⃣ Content (0-10)")
                    st.caption("Stays on topic, clear ideas, logical flow, enough explanation")
                    content_score = st.slider("Content Score", 0, 10, 5)
                    content_notes = st.text_area("Content Notes", placeholder="Brief explanation...")
                    
                    st.divider()
                    
                    st.subheader("2️⃣ Language (0-10)")
                    st.caption("Grammar, vocabulary use, sentence structure, fluency")
                    language_score = st.slider("Language Score", 0, 10, 5)
                    language_notes = st.text_area("Language Notes", placeholder="Brief explanation...")
                    
                    st.divider()
                    
                    st.subheader("3️⃣ Verbal Skills (0-10)")
                    st.caption("Pronunciation clarity, voice tone, intonation, smoothness")
                    verbal_score = st.slider("Verbal Skills Score", 0, 10, 5)
                    verbal_notes = st.text_area("Verbal Skills Notes", placeholder="Brief explanation...")
                    
                    st.divider()
                    
                    st.subheader("4️⃣ Non-Verbal Skills (0-10)")
                    st.caption("Eye contact, facial expressions, body posture, confidence")
                    nonverbal_score = st.slider("Non-Verbal Skills Score", 0, 10, 5)
                    nonverbal_notes = st.text_area("Non-Verbal Skills Notes", placeholder="Brief explanation...")
                    
                    st.divider()
                    
                    st.subheader("5️⃣ Daily Video Promptness (0-10)")
                    st.caption("Submitted on time, daily consistency, effort, improvement")
                    promptness_score = st.slider("Promptness Score", 0, 10, 5)
                    promptness_notes = st.text_area("Promptness Notes", placeholder="Brief explanation...")
                    
                    st.divider()
                    
                    st.subheader("📝 Final Suggestions")
                    suggestions = st.text_area(
                        "Provide 3-5 simple, encouraging suggestions",
                        placeholder="1. Try to...\n2. Focus on...\n3. Keep working on...",
                        height=150
                    )
                    
                    # Submit button
                    submitted = st.form_submit_button("✅ Generate Evaluation Report", type="primary")
                    
                    if submitted:
                        # Calculate total
                        total_score = content_score + language_score + verbal_score + nonverbal_score + promptness_score
                        
                        # Create evaluation data
                        evaluation_data = {
                            'student_name': st.session_state['student_name'],
                            'day_number': st.session_state['day_number'],
                            'submission_date': st.session_state['submission_date'],
                            'transcription': st.session_state['transcription'],
                            'scores': {
                                'content': {'score': content_score, 'notes': content_notes},
                                'language': {'score': language_score, 'notes': language_notes},
                                'verbal': {'score': verbal_score, 'notes': verbal_notes},
                                'nonverbal': {'score': nonverbal_score, 'notes': nonverbal_notes},
                                'promptness': {'score': promptness_score, 'notes': promptness_notes}
                            },
                            'total_score': total_score,
                            'suggestions': suggestions
                        }
                        
                        # Generate reports (both text and PDF)
                        report_path = generate_evaluation_report(evaluation_data, REPORTS_DIR)
                        pdf_path = generate_pdf_report(evaluation_data, REPORTS_DIR, password="ghost11")
                        
                        st.session_state['evaluation_data'] = evaluation_data
                        st.session_state['report_path'] = report_path
                        st.session_state['pdf_path'] = pdf_path
                        
                        st.success(f"✅ Evaluation completed! Total Score: {total_score}/50")
                        st.balloons()
    
    with tab3:
        st.header("Step 3: View Results")
        
        if 'evaluation_data' not in st.session_state:
            st.warning("⚠️ Please complete the evaluation first (Tab 2)")
        else:
            data = st.session_state['evaluation_data']
            
            # Display results
            col1, col2, col3 = st.columns([2, 1, 1])
            with col1:
                st.metric("Student", data['student_name'])
            with col2:
                st.metric("Day", f"{data['day_number']}/30")
            with col3:
                st.metric("Total Score", f"{data['total_score']}/50")
            
            st.divider()
            
            # Scores breakdown
            st.subheader("📊 Score Breakdown")
            
            col1, col2 = st.columns(2)
            
            # Filter out 'total' if it exists in scores
            score_items = [(k, v) for k, v in data['scores'].items() if k != 'total']
            
            with col1:
                for category, details in score_items[:3]:
                    with st.container():
                        st.markdown(f"**{category.title()}:** {details['score']}/10")
                        st.caption(details['notes'] if details['notes'] else "No notes provided")
                        st.progress(details['score'] / 10)
                        st.write("")
            
            with col2:
                for category, details in score_items[3:]:
                    with st.container():
                        st.markdown(f"**{category.title()}:** {details['score']}/10")
                        st.caption(details['notes'] if details['notes'] else "No notes provided")
                        st.progress(details['score'] / 10)
                        st.write("")
            
            st.divider()
            
            # Transcription
            st.subheader("📄 Transcription")
            st.text_area("Full Text", data['transcription'], height=200, disabled=True)
            
            st.divider()
            
            # Suggestions
            st.subheader("💡 Suggestions for Improvement")
            st.info(data['suggestions'])
            
            # Download report
            if 'pdf_path' in st.session_state:
                with open(st.session_state['pdf_path'], 'rb') as f:
                    pdf_content = f.read()
                
                st.download_button(
                    label="📥 Download Report (PDF)",
                    data=pdf_content,
                    file_name=f"{data['student_name']}_Day{data['day_number']}_Report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
    
    with tab4:
        st.header("📈 30-Day Progress Overview")
        
        # Load all reports from the reports directory
        import glob
        import re
        
        if student_name:
            # Find all reports for this student
            report_files = glob.glob(str(REPORTS_DIR / f"{student_name.replace(' ', '_')}_Day*_Report.txt"))
            
            if report_files:
                # Parse all reports
                all_results = []
                
                for report_file in report_files:
                    try:
                        with open(report_file, 'r', encoding='utf-8') as f:
                            content = f.read()
                        
                        # Extract day number
                        day_match = re.search(r'Day Number: (\d+)/30', content)
                        day = int(day_match.group(1)) if day_match else 0
                        
                        # Extract scores
                        content_match = re.search(r'1\. CONTENT SCORE: (\d+)/10', content)
                        language_match = re.search(r'2\. LANGUAGE SCORE: (\d+)/10', content)
                        verbal_match = re.search(r'3\. VERBAL SKILLS SCORE: (\d+)/10', content)
                        nonverbal_match = re.search(r'4\. NON-VERBAL SKILLS SCORE: (\d+)/10', content)
                        promptness_match = re.search(r'5\. DAILY VIDEO PROMPTNESS SCORE: (\d+)/10', content)
                        total_match = re.search(r'TOTAL SCORE: (\d+)/50', content)
                        
                        if all([content_match, language_match, verbal_match, nonverbal_match, promptness_match, total_match]):
                            all_results.append({
                                'Day': day,
                                'Content': int(content_match.group(1)),
                                'Language': int(language_match.group(1)),
                                'Verbal': int(verbal_match.group(1)),
                                'Non-Verbal': int(nonverbal_match.group(1)),
                                'Promptness': float(promptness_match.group(1)),
                                'Total': float(total_match.group(1)),
                                'File': report_file
                            })
                    except Exception as e:
                        continue
                
                if all_results:
                    # Sort by day
                    all_results.sort(key=lambda x: x['Day'])
                    
                    # Display summary stats
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("Total Days", len(all_results))
                    with col2:
                        avg_score = sum(r['Total'] for r in all_results) / len(all_results)
                        st.metric("Average Score", f"{avg_score:.1f}/50")
                    with col3:
                        latest_score = all_results[-1]['Total']
                        st.metric("Latest Score", f"{latest_score:.1f}/50")
                    with col4:
                        if len(all_results) > 1:
                            improvement = all_results[-1]['Total'] - all_results[0]['Total']
                            st.metric("Total Improvement", f"{improvement:+.1f}", delta=f"{improvement:+.1f}")
                        else:
                            st.metric("Improvement", "N/A")
                    
                    st.divider()
                    
                    # Create DataFrame
                    import pandas as pd
                    df = pd.DataFrame(all_results)
                    df = df[['Day', 'Content', 'Language', 'Verbal', 'Non-Verbal', 'Promptness', 'Total']]
                    
                    # Display table with color coding
                    st.subheader("📋 Detailed Results Table")
                    
                    # Style the dataframe
                    def highlight_scores(val):
                        if isinstance(val, (int, float)):
                            if val >= 8:
                                return 'background-color: #90EE90'  # Light green
                            elif val >= 6:
                                return 'background-color: #FFD700'  # Gold
                            elif val >= 4:
                                return 'background-color: #FFA500'  # Orange
                            else:
                                return 'background-color: #FF6347'  # Red
                        return ''
                    
                    # Apply styling
                    styled_df = df.style.applymap(highlight_scores, subset=['Content', 'Language', 'Verbal', 'Non-Verbal', 'Promptness', 'Total'])
                    st.dataframe(styled_df, use_container_width=True, height=500)
                    
                    st.divider()
                    
                    # Line chart for progress
                    st.subheader("📈 Progress Chart")
                    chart_df = df.set_index('Day')
                    st.line_chart(chart_df[['Content', 'Language', 'Verbal', 'Non-Verbal', 'Promptness']])
                    
                    st.divider()
                    
                    # Total score trend
                    st.subheader("🎯 Total Score Trend")
                    st.line_chart(chart_df[['Total']])
                    
                    # Download all results as CSV
                    csv = df.to_csv(index=False)
                    st.download_button(
                        label="📥 Download All Results (CSV)",
                        data=csv,
                        file_name=f"{student_name}_All_Results.csv",
                        mime="text/csv"
                    )
                else:
                    st.info("No completed evaluations found yet. Complete some evaluations first!")
            else:
                st.info(f"No reports found for {student_name}. Complete evaluations in Tab 2 first!")
        else:
            st.warning("⚠️ Please enter student name in the sidebar to view progress")

if __name__ == "__main__":
    main()
