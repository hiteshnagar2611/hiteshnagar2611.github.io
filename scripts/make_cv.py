#!/usr/bin/env python3
"""Generate Hitesh_Nagar_CV.pdf — run with:
   uv run --with reportlab scripts/make_cv.py
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)

INK = HexColor("#1A1816")
MUTED = HexColor("#625C52")
ACCENT = HexColor("#A9622A")
LINE = HexColor("#D9D3C7")

H = ParagraphStyle("H", fontName="Helvetica-Bold", fontSize=9, textColor=ACCENT,
                   spaceBefore=9, spaceAfter=4, leading=11)
NAME = ParagraphStyle("NAME", fontName="Helvetica-Bold", fontSize=21, textColor=INK, leading=24)
CONTACT = ParagraphStyle("CONTACT", fontName="Helvetica", fontSize=8.4, textColor=MUTED, leading=12)
TITLE = ParagraphStyle("TITLE", fontName="Helvetica-Bold", fontSize=9.6, textColor=INK, leading=12)
SUB = ParagraphStyle("SUB", fontName="Helvetica-Oblique", fontSize=8.8, textColor=MUTED, leading=11)
BODY = ParagraphStyle("BODY", fontName="Helvetica", fontSize=8.7, textColor=INK, leading=12.4)
BULLET = ParagraphStyle("BULLET", parent=BODY, leftIndent=9, bulletIndent=1, spaceAfter=1.5)

def bullets(items):
    return [Paragraph(f"• {i}", BULLET) for i in items]

def section(title):
    return [
        Paragraph(title.upper(), H),
        HRFlowable(width="100%", thickness=0.7, color=LINE, spaceAfter=5),
    ]

def two_col(left, right):
    t = Table([[left, right]], colWidths=[118 * mm, 52 * mm])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    return t

def entry(role, org, dates, bullets_list):
    head = two_col(
        [Paragraph(role, TITLE), Paragraph(org, SUB)],
        Paragraph(f"<font color='#625C52'>{dates}</font>",
                  ParagraphStyle("D", parent=BODY, alignment=2, fontSize=8.4)),
    )
    return [head, Spacer(1, 2.5), *bullets(bullets_list), Spacer(1, 7)]

story = []

# ── Header ──────────────────────────────────────────
story += [
    Paragraph("Hitesh Nagar", NAME),
    Paragraph("Project Associate · AI &amp; Computational Biology · CSIR-IGIB, New Delhi", SUB),
    Spacer(1, 3),
    Paragraph(
        "Hiteshnagar.work@gmail.com &nbsp;·&nbsp; New Delhi, India &nbsp;·&nbsp; "
        "hiteshnagar2611.github.io &nbsp;·&nbsp; linkedin.com/in/hiteshnagar &nbsp;·&nbsp; "
        "github.com/hiteshnagar2611", CONTACT),
    Spacer(1, 4),
    HRFlowable(width="100%", thickness=1.4, color=INK, spaceAfter=2),
]

# ── Summary ─────────────────────────────────────────
story += section("Research summary")
story += [Paragraph(
    "Project Associate working on protein foundation models, generative models and graph neural "
    "networks for protein research. Interested in combining protein and DNA foundation models to "
    "predict the functional impact of genetic variants. Applying for PhD positions for the 2027 "
    "intake in computational biology / machine learning for proteins.", BODY), Spacer(1, 4)]

# ── Education ───────────────────────────────────────
story += section("Education")
story += entry(
    "B.E. in Information Technology", "MBM University, Jodhpur, Rajasthan", "2021 – 2025",
    ["GPA: 7.25 / 10",
     "Courses: Data Structures & Algorithms · DBMS · AI & ML · Computer Networks · Software Engineering · OOP"])

# ── Experience ──────────────────────────────────────
story += section("Research experience")
story += entry(
    "Project Associate", "CSIR-Institute of Genomics and Integrative Biology (CSIR-IGIB), New Delhi",
    "Jan 2026 – Present",
    ["Working on protein foundational models, generative models and graph convolutional networks for protein research.",
     "Building internal software tools that streamline daily lab workflows."])
story += entry(
    "Graduate Engineer Trainee — Network Security", "Secure Meters, Udaipur", "Jul 2025 – Jan 2026",
    ["Secured computer networks by configuring firewalls and switches and applying cybersecurity best practices.",
     "Resolved 50+ tickets per month, ensuring system integrity and uptime."])
story += entry(
    "Summer Intern", "IIT Hyderabad", "Jun 2024 – Jul 2024",
    ["Built and optimized a dataset of 15K+ code samples for API misuse prediction, improving model training efficiency."])
story += entry(
    "Computer Vision Intern", "IIT Patna", "Jun 2024 – Jul 2024",
    ["Reduced recognition errors by 26% and improved text accuracy by 18% in supermarket product identification.",
     "Fine-tuned ABINET on a self-made dataset of 250K+ images across 500+ brand classes."])
story += entry(
    "NSM Intern", "IIT Goa", "Jan 2024 – Feb 2024",
    ["Optimized C++ code for a CFD solver using Kokkos for performance portability across NVIDIA, AMD and Intel GPUs.",
     "Converted CUDA/OpenACC code to Kokkos with OpenMP support."])
story += entry(
    "Project Intern", "IIT Jodhpur", "Jun 2023 – Jul 2023",
    ["Deployed a desktop application for text annotation in 10+ Indian regional languages; improved annotation accuracy by 40%."])
story += entry(
    "Summer Trainee", "ONGC", "Jun 2023 – Jul 2023",
    ["Led development of ML models for facies identification from well logs, boosting accuracy by 30% and efficiency by 40%."])

# ── Publications ────────────────────────────────────
story += section("Publications")
story += entry(
    "Integrating Protein &amp; DNA Foundational Models for Variant Pathogenicity Prediction",
    "Hitesh Nagar, Aryan Arora, Ashutosh Modi, Lipi Thukral — "
    "ACM IKDD CODS 2026 (AI for Biology Track), Gandhinagar, 13–16 Dec 2026",
    "Accepted · Poster",
    ["Combines protein and DNA foundation model representations to predict whether genetic variants are benign or pathogenic."])

# ── Awards ──────────────────────────────────────────
story += section("Honors & awards")
for a in [
    "2nd place, Smart India Hackathon 2023 (institute level)",
    "NCVPRIPG 2023 — participated in the Summer Challenge on Writer Verification, IIT Jodhpur",
    "2nd place, Neural Showdown @ ENCARTA 2023",
    "GATE 2024 qualified",
]:
    story.append(Paragraph(f"• {a}", BULLET))
story.append(Spacer(1, 4))

# ── Skills ──────────────────────────────────────────
story += section("Skills")
story += [Paragraph(
    "<b>ML/DL:</b> PyTorch, TensorFlow, Scikit-learn, Graph Neural Networks, Transformers, "
    "Generative Models &nbsp;&nbsp; <b>Biology:</b> Protein structure prediction, AlphaFold, "
    "Bioinformatics, Genomics, MD simulation &nbsp;&nbsp; <b>Tools:</b> Python, NumPy/Pandas, "
    "Linux, Git/GitHub, C++/Kokkos", BODY)]

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.4)
    canvas.setFillColor(MUTED)
    canvas.drawString(18 * mm, 10 * mm, "Hitesh Nagar — Curriculum Vitae")
    canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {doc.page}")
    canvas.restoreState()

doc = SimpleDocTemplate(
    "Hitesh_Nagar_CV.pdf", pagesize=A4,
    leftMargin=18 * mm, rightMargin=18 * mm,
    topMargin=16 * mm, bottomMargin=16 * mm,
    title="Hitesh Nagar — CV", author="Hitesh Nagar",
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("wrote Hitesh_Nagar_CV.pdf")
