"""
Generate Policy Brief PDF for UK Carbon Emissions Analysis
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
import os

# Create PDF
doc = SimpleDocTemplate(
    "policy_brief.pdf",
    pagesize=A4,
    rightMargin=2*cm,
    leftMargin=2*cm,
    topMargin=2*cm,
    bottomMargin=2*cm
)

# Styles
styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    'Title2',
    fontSize=18,
    fontName='Helvetica-Bold',
    spaceAfter=6,
    alignment=TA_CENTER,
    textColor=colors.HexColor('#1F4E79')
)
subtitle_style = ParagraphStyle(
    'Subtitle2',
    fontSize=11,
    fontName='Helvetica',
    spaceAfter=20,
    alignment=TA_CENTER,
    textColor=colors.grey
)
section_style = ParagraphStyle(
    'Section2',
    fontSize=12,
    fontName='Helvetica-Bold',
    spaceBefore=15,
    spaceAfter=8,
    textColor=colors.HexColor('#1F4E79')
)
body_style = ParagraphStyle(
    'Body2',
    fontSize=10,
    fontName='Helvetica',
    spaceAfter=8,
    alignment=TA_JUSTIFY,
    leading=14
)
bullet_style = ParagraphStyle(
    'Bullet2',
    fontSize=10,
    fontName='Helvetica',
    leftIndent=20,
    spaceAfter=4,
    leading=13
)
footer_style = ParagraphStyle(
    'Footer2',
    fontSize=8,
    fontName='Helvetica',
    textColor=colors.grey,
    alignment=TA_CENTER
)

# Build content
content = []

# Title
content.append(Paragraph(
    "UK Local Authority Emissions: Who Is Off Track for 2050?",
    title_style
))
content.append(Paragraph(
    "Policy Analysis | March 2026 | Sahima Gupta",
    subtitle_style
))

# The Question
content.append(Paragraph("THE QUESTION", section_style))
content.append(Paragraph(
    "Which UK local authorities are on track for net zero by 2050, which need to accelerate, "
    "and what is the biggest structural barrier to decarbonisation?",
    body_style
))

# Method
content.append(Paragraph("METHOD", section_style))
content.append(Paragraph("• 19 years of DESNZ local authority emissions data (2005-2023)", bullet_style))
content.append(Paragraph("• Linear regression applied to each of 364 local authorities", bullet_style))
content.append(Paragraph("• Councils classified as On Track / Needs Acceleration / Off Track based on 2050 projected trajectory", bullet_style))
content.append(Paragraph("• 559,215 data points analyzed across 8 emission sectors", bullet_style))

# Key Findings
content.append(Paragraph("KEY FINDINGS", section_style))
content.append(Paragraph(
    "<b>72.3%</b> of local authorities (263 councils) are <b>on track</b> for net zero at their current rate of reduction.",
    bullet_style
))
content.append(Paragraph(
    "<b>12.6%</b> (46 councils) are <b>off track</b> and require significant policy intervention.",
    bullet_style
))
content.append(Paragraph(
    "<b>Transport</b> is the largest structural barrier, averaging 27.4% of total emissions — with rural authorities like Argyll and Bute reaching 55.4%.",
    bullet_style
))
content.append(Paragraph(
    "The <b>COVID-19 pandemic</b> produced an 8.5% emissions drop in 2020, with only partial rebound by 2023.",
    bullet_style
))
content.append(Paragraph(
    "Overall UK local authority emissions have fallen <b>45.8%</b> since 2005.",
    bullet_style
))

# Add chart if exists
if os.path.exists('outputs/08_2050_projection.png'):
    content.append(Spacer(1, 10))
    img = Image('outputs/08_2050_projection.png', width=12*cm, height=9*cm)
    content.append(img)
    content.append(Spacer(1, 5))

# Policy Implications
content.append(Paragraph("POLICY IMPLICATIONS", section_style))
content.append(Paragraph(
    "The concentration of off-track authorities in rural, transport-dependent areas suggests that "
    "national EV infrastructure investment and public transport improvements are essential for meeting "
    "the 2050 target. One-size-fits-all policies are unlikely to be effective given the significant "
    "regional variation in emission profiles.",
    body_style
))
content.append(Paragraph(
    "The partial rebound from COVID-19 lows indicates that structural changes in work patterns "
    "(remote work, reduced commuting) offer opportunities for sustained emissions reductions if "
    "supported by appropriate planning and infrastructure policies.",
    body_style
))

# Data Source
content.append(Spacer(1, 20))
content.append(Paragraph(
    "Data: UK Local Authority GHG Emissions, DESNZ, GOV.UK (2005-2023)<br/>"
    "Code: github.com/sahimagupta/uk-carbon-emissions-analysis<br/>"
    "Contact: gupta.sahima@gmail.com",
    footer_style
))

# Build PDF
doc.build(content)
print("✅ policy_brief.pdf created successfully!")
