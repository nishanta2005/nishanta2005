#!/usr/bin/env python3
"""
Generate a PDF report from GitHub profile information.
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.pdfgen import canvas
from datetime import datetime
import os

def create_profile_report(output_filename="profile_report.pdf"):
    """
    Create a PDF report based on the GitHub profile information.
    """
    # Create the PDF document
    doc = SimpleDocTemplate(
        output_filename,
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=72
    )
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='#E91E63',  # Pink/Radical theme color
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor='#2196F3',  # Blue
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=12,
        spaceAfter=12,
        alignment=TA_LEFT
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=14,
        textColor='#666666',
        spaceAfter=20,
        alignment=TA_CENTER,
        fontStyle='italic'
    )
    
    # Add content
    # Title
    elements.append(Paragraph("Hi 👋, I'm Nishanta", title_style))
    elements.append(Paragraph("A beginner developer passionate about learning and growing", subtitle_style))
    elements.append(Spacer(1, 0.3 * inch))
    
    # About Me Section
    elements.append(Paragraph("👨‍💻 About Me", heading_style))
    about_content = """
    • 🌱 I'm currently learning and exploring programming<br/>
    • 💬 Ask me about <b>C programming</b><br/>
    • 📫 How to reach me: <b>nishanta2005@gmail.com</b>
    """
    elements.append(Paragraph(about_content, body_style))
    elements.append(Spacer(1, 0.2 * inch))
    
    # GitHub Stats Section
    elements.append(Paragraph("📊 GitHub Stats", heading_style))
    github_stats_content = """
    This profile includes dynamically generated GitHub statistics that showcase:
    <br/><br/>
    • Total contributions and activity metrics<br/>
    • Repository statistics and achievements<br/>
    • Contribution streaks and patterns<br/>
    <br/>
    <i>Note: For real-time statistics, please visit the GitHub profile at 
    github.com/nishanta2005</i>
    """
    elements.append(Paragraph(github_stats_content, body_style))
    elements.append(Spacer(1, 0.2 * inch))
    
    # Top Languages Section
    elements.append(Paragraph("💻 Top Languages", heading_style))
    languages_content = """
    The GitHub profile showcases the most-used programming languages, with 
    <b>C programming</b> being the primary language of expertise and focus.
    """
    elements.append(Paragraph(languages_content, body_style))
    elements.append(Spacer(1, 0.2 * inch))
    
    # Languages and Tools Section
    elements.append(Paragraph("🛠️ Languages and Tools", heading_style))
    tools_content = """
    <b>Primary Technologies:</b><br/>
    • <b>C Programming Language</b> - Core programming language with focus on 
    fundamentals and system-level programming
    """
    elements.append(Paragraph(tools_content, body_style))
    elements.append(Spacer(1, 0.3 * inch))
    
    # Footer
    footer_style = ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=10,
        textColor='#999999',
        alignment=TA_CENTER
    )
    elements.append(Spacer(1, 0.5 * inch))
    elements.append(Paragraph("⭐️ From nishanta2005", footer_style))
    elements.append(Paragraph(f"Report generated on {datetime.now().strftime('%B %d, %Y at %H:%M:%S')}", footer_style))
    
    # Build PDF
    doc.build(elements)
    print(f"✅ Report successfully generated: {output_filename}")
    return output_filename

if __name__ == "__main__":
    # Generate the report
    output_file = create_profile_report()
    
    # Verify the file was created
    if os.path.exists(output_file):
        file_size = os.path.getsize(output_file)
        print(f"📄 File size: {file_size} bytes")
        print(f"📍 Location: {os.path.abspath(output_file)}")
    else:
        print("❌ Error: Report file was not created")
