"""
Evaluation report generator
"""
import datetime
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from PyPDF2 import PdfReader, PdfWriter
import io

def generate_evaluation_report(evaluation_data, reports_dir):
    """
    Generate a formatted evaluation report
    
    Args:
        evaluation_data (dict): Dictionary containing all evaluation information
        reports_dir (Path): Directory where report will be saved
    
    Returns:
        str: Path to the generated report file
    """
    student_name = evaluation_data['student_name']
    day_number = evaluation_data['day_number']
    submission_date = evaluation_data['submission_date']
    transcription = evaluation_data['transcription']
    scores = evaluation_data['scores']
    total_score = evaluation_data['total_score']
    suggestions = evaluation_data['suggestions']
    
    # Create report content
    report = []
    report.append("=" * 70)
    report.append("ENGLISH SPEAKING EVALUATION REPORT")
    report.append("30-Day Speaking Program")
    report.append("=" * 70)
    report.append("")
    
    # Student information
    report.append(f"Student Name: {student_name}")
    report.append(f"Day Number: {day_number}/30")
    report.append(f"Submission Date: {submission_date}")
    report.append(f"Evaluation Date: {datetime.date.today()}")
    report.append("")
    report.append("=" * 70)
    
    # Transcription section
    report.append("")
    report.append("TRANSCRIPTION")
    report.append("-" * 70)
    report.append("")
    report.append(transcription)
    report.append("")
    report.append("=" * 70)
    
    # Evaluation scores
    report.append("")
    report.append("EVALUATION SCORES")
    report.append("-" * 70)
    report.append("")
    
    # 1. Content
    report.append("1. CONTENT SCORE: {}/10".format(scores['content']['score']))
    report.append("   Criteria: Stays on topic, clear ideas, logical flow, enough explanation")
    if scores['content']['notes']:
        report.append(f"   Notes: {scores['content']['notes']}")
    report.append("")
    
    # 2. Language
    report.append("2. LANGUAGE SCORE: {}/10".format(scores['language']['score']))
    report.append("   Criteria: Grammar, vocabulary use, sentence structure, fluency")
    if scores['language']['notes']:
        report.append(f"   Notes: {scores['language']['notes']}")
    report.append("")
    
    # 3. Verbal Skills
    report.append("3. VERBAL SKILLS SCORE: {}/10".format(scores['verbal']['score']))
    report.append("   Criteria: Pronunciation clarity, voice tone, intonation, smoothness")
    if scores['verbal']['notes']:
        report.append(f"   Notes: {scores['verbal']['notes']}")
    report.append("")
    
    # 4. Non-Verbal Skills
    report.append("4. NON-VERBAL SKILLS SCORE: {}/10".format(scores['nonverbal']['score']))
    report.append("   Criteria: Eye contact, facial expressions, body posture, confidence")
    if scores['nonverbal']['notes']:
        report.append(f"   Notes: {scores['nonverbal']['notes']}")
    report.append("")
    
    # 5. Promptness
    report.append("5. DAILY VIDEO PROMPTNESS SCORE: {}/10".format(scores['promptness']['score']))
    report.append("   Criteria: Submitted on time, daily consistency, effort, improvement")
    if scores['promptness']['notes']:
        report.append(f"   Notes: {scores['promptness']['notes']}")
    report.append("")
    
    report.append("-" * 70)
    report.append("")
    report.append(f"TOTAL SCORE: {total_score}/50")
    report.append("")
    
    # Performance level
    if total_score >= 45:
        performance = "EXCELLENT"
    elif total_score >= 40:
        performance = "VERY GOOD"
    elif total_score >= 35:
        performance = "GOOD"
    elif total_score >= 30:
        performance = "SATISFACTORY"
    elif total_score >= 25:
        performance = "NEEDS IMPROVEMENT"
    else:
        performance = "NEEDS SIGNIFICANT IMPROVEMENT"
    
    report.append(f"Performance Level: {performance}")
    report.append("")
    report.append("=" * 70)
    
    # Suggestions
    report.append("")
    report.append("SUGGESTIONS FOR IMPROVEMENT")
    report.append("-" * 70)
    report.append("")
    report.append(suggestions)
    report.append("")
    report.append("=" * 70)
    
    # Footer
    report.append("")
    report.append("Keep practicing! Every day brings improvement.")
    report.append("Stay consistent and you'll see great progress!")
    report.append("")
    report.append("=" * 70)
    
    # Save report
    report_filename = f"{student_name.replace(' ', '_')}_Day{day_number}_Report.txt"
    report_path = reports_dir / report_filename
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(report))
    
    print(f"Report saved to: {report_path}")
    return str(report_path)

def generate_progress_summary(student_name, reports_dir):
    """
    Generate a summary of all evaluations for a student
    (Future enhancement - track progress across multiple days)
    
    Args:
        student_name (str): Name of the student
        reports_dir (Path): Directory containing all reports
    
    Returns:
        str: Summary text or path to summary file
    """
    # This is a placeholder for future enhancement
    # Could read all reports and create a progress chart
    pass

def calculate_statistics(scores_list):
    """
    Calculate statistics from multiple evaluations
    (Future enhancement - for tracking progress)
    
    Args:
        scores_list (list): List of score dictionaries
    
    Returns:
        dict: Statistics including average, trend, etc.
    """
    # Placeholder for future enhancement
    pass

def generate_pdf_report(evaluation_data, reports_dir, password="ghost11"):
    """
    Generate a password-protected PDF evaluation report
    
    Args:
        evaluation_data (dict): Dictionary containing all evaluation information
        reports_dir (Path): Directory where report will be saved
        password (str): Password to protect the PDF (default: "ghost11")
    
    Returns:
        str: Path to the generated PDF file
    """
    student_name = evaluation_data['student_name']
    day_number = evaluation_data['day_number']
    submission_date = evaluation_data['submission_date']
    transcription = evaluation_data['transcription']
    scores = evaluation_data['scores']
    total_score = evaluation_data['total_score']
    suggestions = evaluation_data['suggestions']
    
    # Create PDF filename
    pdf_filename = f"{student_name.replace(' ', '_')}_Day{day_number}_Report.pdf"
    pdf_path = reports_dir / pdf_filename
    temp_pdf_path = reports_dir / f"temp_{pdf_filename}"
    
    # Create PDF
    doc = SimpleDocTemplate(str(temp_pdf_path), pagesize=letter,
                           rightMargin=72, leftMargin=72,
                           topMargin=72, bottomMargin=18)
    
    # Container for PDF elements
    elements = []
    
    # Styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1f77b4'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=12,
        spaceBefore=12
    )
    
    # Title
    elements.append(Paragraph("ENGLISH SPEAKING EVALUATION REPORT", title_style))
    elements.append(Paragraph("30-Day Speaking Program", styles['Heading3']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Student Info Table
    info_data = [
        ['Student Name:', student_name],
        ['Day Number:', f'{day_number}/30'],
        ['Submission Date:', str(submission_date)],
        ['Evaluation Date:', str(datetime.date.today())]
    ]
    
    info_table = Table(info_data, colWidths=[2*inch, 4*inch])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e8e8e8')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey)
    ]))
    
    elements.append(info_table)
    elements.append(Spacer(1, 0.3*inch))
    
    # Transcription
    elements.append(Paragraph("TRANSCRIPTION", heading_style))
    trans_para = Paragraph(transcription.replace('\n', '<br/>'), styles['BodyText'])
    elements.append(trans_para)
    elements.append(Spacer(1, 0.3*inch))
    
    # Evaluation Scores
    elements.append(Paragraph("EVALUATION SCORES", heading_style))
    
    # Filter out 'total' key if present
    score_items = [(k, v) for k, v in scores.items() if k != 'total']
    
    score_data = [['Category', 'Score', 'Notes']]
    
    category_names = {
        'content': 'Content',
        'language': 'Language',
        'verbal': 'Verbal Skills',
        'nonverbal': 'Non-Verbal Skills',
        'promptness': 'Promptness'
    }
    
    for category, details in score_items:
        cat_name = category_names.get(category, category.title())
        score_data.append([
            cat_name,
            f"{details['score']}/10",
            details['notes'][:100] + '...' if len(details['notes']) > 100 else details['notes']
        ])
    
    score_table = Table(score_data, colWidths=[1.5*inch, 1*inch, 3.5*inch])
    score_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey])
    ]))
    
    elements.append(score_table)
    elements.append(Spacer(1, 0.2*inch))
    
    # Total Score
    total_data = [['TOTAL SCORE', f'{total_score}/50']]
    total_table = Table(total_data, colWidths=[4*inch, 2*inch])
    total_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#2ecc71')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 14),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
    ]))
    
    elements.append(total_table)
    elements.append(Spacer(1, 0.3*inch))
    
    # Performance Level
    if total_score >= 45:
        performance = "EXCELLENT"
        perf_color = colors.HexColor('#27ae60')
    elif total_score >= 40:
        performance = "VERY GOOD"
        perf_color = colors.HexColor('#3498db')
    elif total_score >= 35:
        performance = "GOOD"
        perf_color = colors.HexColor('#f39c12')
    elif total_score >= 30:
        performance = "SATISFACTORY"
        perf_color = colors.HexColor('#e67e22')
    elif total_score >= 25:
        performance = "NEEDS IMPROVEMENT"
        perf_color = colors.HexColor('#e74c3c')
    else:
        performance = "NEEDS SIGNIFICANT IMPROVEMENT"
        perf_color = colors.HexColor('#c0392b')
    
    perf_style = ParagraphStyle(
        'Performance',
        parent=styles['Normal'],
        fontSize=14,
        textColor=perf_color,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    elements.append(Paragraph(f"Performance Level: {performance}", perf_style))
    elements.append(Spacer(1, 0.3*inch))
    
    # Suggestions
    elements.append(Paragraph("SUGGESTIONS FOR IMPROVEMENT", heading_style))
    sugg_para = Paragraph(suggestions.replace('\n', '<br/>'), styles['BodyText'])
    elements.append(sugg_para)
    elements.append(Spacer(1, 0.3*inch))
    
    # Footer message
    footer_style = ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#7f8c8d'),
        alignment=TA_CENTER,
        spaceAfter=12
    )
    elements.append(Paragraph("Keep practicing! Every day brings improvement.", footer_style))
    elements.append(Paragraph("Stay consistent and you'll see great progress!", footer_style))
    
    # Build PDF
    doc.build(elements)
    
    # Add password protection
    reader = PdfReader(str(temp_pdf_path))
    writer = PdfWriter()
    
    # Add all pages
    for page in reader.pages:
        writer.add_page(page)
    
    # Encrypt with password
    writer.encrypt(password)
    
    # Write encrypted PDF
    with open(str(pdf_path), 'wb') as output_file:
        writer.write(output_file)
    
    # Delete temp file
    temp_pdf_path.unlink()
    
    print(f"Password-protected PDF saved to: {pdf_path}")
    return str(pdf_path)
