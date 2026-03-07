"""
UK Carbon Emissions - Policy Brief Generator
Professional one-page format
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.units import cm, mm
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
import os

# A4 page
doc = SimpleDocTemplate(
    "policy_brief.pdf",
    pagesize=A4,
    rightMargin=2*cm,
    leftMargin=2*cm,
    topMargin=1.5*cm,
    bottomMargin=1.5*cm
)

# Colors
DARK_BLUE = colors.HexColor('#1a365d')
ACCENT = colors.HexColor('#2c5282')
LIGHT_BG = colors.HexColor('#f7fafc')

# Styles
title = ParagraphStyle('title', fontSize=22, fontName='Helvetica-Bold', textColor=DARK_BLUE, spaceAfter=2*mm)
subtitle = ParagraphStyle('subtitle', fontSize=11, fontName='Helvetica', textColor=colors.HexColor('#4a5568'), spaceAfter=8*mm)
heading = ParagraphStyle('heading', fontSize=12, fontName='Helvetica-Bold', textColor=DARK_BLUE, spaceBefore=6*mm, spaceAfter=3*mm)
body = ParagraphStyle('body', fontSize=10, fontName='Helvetica', leading=14, spaceAfter=3*mm, textColor=colors.HexColor('#2d3748'))
finding = ParagraphStyle('finding', fontSize=11, fontName='Helvetica-Bold', textColor=ACCENT, spaceAfter=2*mm)
small = ParagraphStyle('small', fontSize=9, fontName='Helvetica', textColor=colors.HexColor('#718096'))
footer = ParagraphStyle('footer', fontSize=8, fontName='Helvetica', textColor=colors.grey, alignment=TA_CENTER)

content = []

# Header
content.append(Paragraph("UK Local Authority Emissions Analysis", title))
content.append(Paragraph("Which councils will miss Net Zero 2050?", subtitle))

# Executive Summary Box
content.append(Paragraph("EXECUTIVE SUMMARY", heading))
content.append(Paragraph(
    "Analysis of 19 years of government emissions data (2005-2023) across all 364 UK local authorities reveals that "
    "<b>one in eight councils are off track</b> for the legally binding Net Zero 2050 target. "
    "Transport emissions in rural areas represent the primary structural barrier.",
    body
))

# Key Numbers - proper spacing
content.append(Spacer(1, 6*mm))
numbers_data = [
    ['45.8%', '364', '12.6%', '27.4%'],
    ['', '', '', ''],
    ['emissions reduction', 'local authorities', 'councils', 'average transport'],
    ['since 2005', 'analysed', 'off track', 'share']
]
numbers_table = Table(numbers_data, colWidths=[4*cm]*4)
numbers_table.setStyle(TableStyle([
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,0), 20),
    ('TEXTCOLOR', (0,0), (-1,0), ACCENT),
    ('FONTNAME', (0,2), (-1,3), 'Helvetica'),
    ('FONTSIZE', (0,2), (-1,3), 9),
    ('TEXTCOLOR', (0,2), (-1,3), colors.HexColor('#4a5568')),
    ('TOPPADDING', (0,0), (-1,0), 8),
    ('BOTTOMPADDING', (0,0), (-1,0), 4),
    ('TOPPADDING', (0,2), (-1,2), 0),
    ('BOTTOMPADDING', (0,2), (-1,2), 0),
    ('TOPPADDING', (0,3), (-1,3), 0),
]))
content.append(numbers_table)
content.append(Spacer(1, 6*mm))

# 2050 Trajectory
content.append(Paragraph("2050 TRAJECTORY ANALYSIS", heading))
content.append(Paragraph(
    "Linear regression applied to each council's 18-year emissions trend projects their trajectory to 2050:",
    body
))

# Results table
trajectory_data = [
    ['Status', 'Councils', 'Share', 'Interpretation'],
    ['On Track', '263', '72.3%', 'Will reach net zero at current rate'],
    ['Needs Acceleration', '55', '15.1%', 'Progress made but pace insufficient'],
    ['Off Track', '46', '12.6%', 'Significant intervention required'],
]
trajectory_table = Table(trajectory_data, colWidths=[3.2*cm, 2*cm, 2*cm, 7*cm])
trajectory_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), DARK_BLUE),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,-1), 9),
    ('ALIGN', (1,0), (2,-1), 'CENTER'),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#e2e8f0')),
    ('BACKGROUND', (0,1), (-1,1), colors.HexColor('#c6f6d5')),
    ('BACKGROUND', (0,2), (-1,2), colors.HexColor('#fefcbf')),
    ('BACKGROUND', (0,3), (-1,3), colors.HexColor('#fed7d7')),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('LEFTPADDING', (0,0), (-1,-1), 6),
    ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
content.append(trajectory_table)
content.append(Spacer(1, 4*mm))

# Transport barrier
content.append(Paragraph("THE TRANSPORT BARRIER", heading))
content.append(Paragraph(
    "Transport accounts for 27% of emissions nationally but reaches <b>55% in rural councils</b> like Argyll and Bute. "
    "These authorities face structural disadvantages: dispersed populations, limited public transport, and longer travel distances. "
    "Without targeted EV infrastructure and rural mobility solutions, these councils cannot meet 2050 targets regardless of progress in other sectors.",
    body
))

# COVID insight
content.append(Paragraph("COVID-19 INSIGHT", heading))
content.append(Paragraph(
    "The 8.5% emissions drop in 2020 demonstrates what reduced travel can achieve. However, only partial rebound "
    "by 2023 suggests hybrid work patterns may offer a lasting structural shift if supported by planning policy.",
    body
))

# Recommendations
content.append(Paragraph("RECOMMENDATIONS", heading))
recs = [
    "<b>1. Target the 46 off-track councils</b> with dedicated decarbonisation support and funding",
    "<b>2. Prioritise rural transport</b> - EV charging networks, demand-responsive transit, active travel infrastructure",  
    "<b>3. Lock in COVID gains</b> - planning policies that enable continued remote work and reduced commuting",
    "<b>4. Differentiate policy</b> - one-size-fits-all approaches will fail given regional variation"
]
for r in recs:
    content.append(Paragraph(r, body))

# Footer
content.append(Spacer(1, 8*mm))
content.append(Paragraph(
    "Data: DESNZ, GOV.UK (2005-2023)  |  Analysis: Python, Scikit-learn  |  github.com/sahimagupta/uk-carbon-emissions-analysis",
    footer
))

# Build
doc.build(content)
print("Policy brief created: policy_brief.pdf")
