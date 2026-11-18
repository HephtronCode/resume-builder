# -*- coding: utf-8 -*-
"""Build three 2-page resumes for Babatunde Yahaya:
  1. Modern European CV  (A4, serif, graphite + gold-olive accent)
  2. Universal resume    (A4, sans, graphite + teal accent)
  3. North American ATS  (US Letter, Times, navy, single column strict)
"""
import os
from reportlab.lib.pagesizes import A4, LETTER
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, HRFlowable,
                                Table, TableStyle, KeepTogether, CondPageBreak, Image)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily

FONTS = r"C:\Windows\Fonts"
OUT = r"C:\Users\Nomba User\Documents\Resume Builder"
NB = "\u00a0"  # non-breaking space

def reg(family, file, bold=None, italic=None, bolditalic=None):
    def add(fname, ffile):
        pdfmetrics.registerFont(TTFont(fname, os.path.join(FONTS, ffile)))
        return fname
    normal = add(family, file)
    b = add(family + "-Bold", bold) if bold else normal
    i = add(family + "-Italic", italic) if italic else normal
    bi = add(family + "-BoldItalic", bolditalic) if bolditalic else b
    registerFontFamily(family, normal=normal, bold=b, italic=i, boldItalic=bi)
    return family

TIMES = reg("TNR", "times.ttf", "timesbd.ttf", "timesi.ttf", "timesbi.ttf")
CALIBRI = reg("Calibri", "calibri.ttf", "calibrib.ttf", "calibrii.ttf", "calibriz.ttf")
GEORGIA = reg("Georgia", "georgia.ttf", "georgiab.ttf", "georgiai.ttf", "georgiab.ttf")

# Palette (cascade-derived, single family + one accent per document)
GRAPHITE = colors.HexColor("#1b1a18")
MUTED = colors.HexColor("#6f6d66")
GOLD = colors.HexColor("#796e4d")      # European accent
TEAL = colors.HexColor("#2e7d97")      # Universal accent (deepened from cascade #3c96b4)
NAVY = colors.HexColor("#456e98")      # North American accent
HAIR = colors.HexColor("#d3cebf")

CONTACT1 = f"Lagos,{NB}Nigeria{NB}|{NB}+234{NB}912{NB}493{NB}0349{NB}|{NB}babatunde.bakr@gmail.com"
CONTACT2 = f"linkedin.com/in/babatunde-yahaya{NB}|{NB}github.com/HephtronCode"


def P(text, style):
    return Paragraph(text, style)


def make_styles(font_body, font_display, accent, base=9.5, lead=12.4):
    s = {}
    s["name"] = ParagraphStyle("name", fontName=font_display, fontSize=22, leading=26,
                               textColor=GRAPHITE, alignment=TA_LEFT, spaceAfter=2)
    s["headline"] = ParagraphStyle("headline", fontName=font_body, fontSize=10, leading=13,
                                   textColor=accent, spaceAfter=3)
    s["contact"] = ParagraphStyle("contact", fontName=font_body, fontSize=8.6, leading=12,
                                  textColor=MUTED, spaceAfter=0)
    s["section"] = ParagraphStyle("section", fontName=font_display, fontSize=10.6, leading=13,
                                  textColor=accent, spaceBefore=0, spaceAfter=0)
    s["role"] = ParagraphStyle("role", fontName=font_display, fontSize=10.1, leading=12.8,
                               textColor=GRAPHITE)
    s["org"] = ParagraphStyle("org", fontName=font_body, fontSize=9.3, leading=11.8,
                              textColor=GRAPHITE)
    s["meta"] = ParagraphStyle("meta", fontName=font_body, fontSize=8.8, leading=11.5,
                               textColor=MUTED)
    s["date"] = ParagraphStyle("date", fontName=font_body, fontSize=8.8, leading=11.5,
                               textColor=MUTED, alignment=TA_RIGHT)
    s["body"] = ParagraphStyle("body", fontName=font_body, fontSize=base, leading=lead,
                               textColor=GRAPHITE, alignment=TA_JUSTIFY if False else TA_LEFT)
    s["bullet"] = ParagraphStyle("bullet", fontName=font_body, fontSize=base, leading=lead,
                                 textColor=GRAPHITE, leftIndent=11, bulletIndent=1,
                                 bulletFontName=font_body,
                                 spaceBefore=0.3, spaceAfter=0.3)
    return s


def section(story, S, title, first_block, rule_color, top_gap=7):
    story.append(CondPageBreak(3.4 * cm))
    story.append(Spacer(1, top_gap))
    story.append(P(f"<b>{title}</b>", S["section"]))
    story.append(HRFlowable(width="100%", thickness=0.9, color=rule_color, spaceBefore=2.5, spaceAfter=4))
    story.extend(first_block)


def entry_two_col(S, left_text, date_text, bullets, org_line=None, keep_first=2):
    """Role line with right-aligned dates; bullets below."""
    t = Table([[P(left_text, S["role"]), P(date_text, S["date"])]],
              colWidths=[None, 4.6 * cm])
    t.setStyle(TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
    ]))
    rows = [t]
    if org_line:
        rows.append(P(org_line, S["org"]))
    head_block = rows + [P(f"•{NB}{b}", S["bullet"]) for b in bullets[:keep_first]]
    rest = [P(f"•{NB}{b}", S["bullet"]) for b in bullets[keep_first:]]
    return [KeepTogether(head_block)] + rest + [Spacer(1, 2.5)]


def simple_para_block(S, text):
    return [P(text, S["body"])]


# ───────────────────────────── CONTENT ─────────────────────────────
MID = NB + "·" + NB
SEP = NB + "|" + NB
HEADLINE = f"Customer Operations Leader{SEP}Customer Success{MID}AI{NB}&{NB}Automation{MID}Data"

ATL = [
    "Lead 30+ Customer Success Associates across high-volume email and call operations, holding 5-minute email response and 30-second call answer targets.",
    "Coordinate and monitor 100+ customer escalations daily against 45-minute resolution and 24-hour escalation targets, ensuring ownership through to resolution.",
    "Compile monthly performance analytics and operational reports in Tableau and Google Looker, translating ticket, SLA, and escalation data into management decisions.",
    "Act on behalf of the Team Lead to maintain operational continuity, including workforce scheduling for continuous coverage.",
    "Partner with Engineering, Product Operations, Compliance, Legal, Fraud, Merchant Operations, and Data teams, and coordinate with banks and financial institutions on externally dependent customer issues.",
    "Deliver weekly team sessions on product knowledge, escalation procedures, and workflow changes; convert recurring operational issues into workflow, documentation, and process improvements.",
]
CAPTAIN = [
    "Supervised daily Customer Success operations for a 20-member team as first point of escalation for associates requiring operational guidance.",
    "Engineered support process enhancements in Zoho Service Cloud and Zendesk, reducing escalation resolution time by 28% quarter-over-quarter while exceeding key SLAs for three consecutive quarters.",
    "Spearheaded case management initiatives that cut open case volume by 32% and lifted first-contact resolution by 18% over 12 months through data-informed workflow redesign.",
    "Worked with Quality Assurance to identify service gaps and translate findings into coaching and improvement actions.",
    "Supported operational reporting and performance reviews for team leadership.",
]
QA = [
    "Designed and executed quality-assurance frameworks with data-backed assessment formats across calls, emails, live chat, and social media.",
    "Evaluated customer interactions against defined service standards and delivered structured, timely feedback that drove measurable team improvement.",
    "Identified recurring quality trends and operational gaps; produced quality insights and reports supporting management decisions.",
    "Supported quality calibration and consistency across the Customer Success team.",
]
CSA = [
    "Served as primary point of contact for customer enquiries, concerns, and service requests across channels.",
    "Onboarded new customers, demonstrated platform features, and coordinated with internal teams to resolve complex issues.",
    "Maintained ownership and clear communication throughout resolution, escalating sensitive issues appropriately.",
]
NEGEDGE = [
    "Developed and implemented quality-assurance strategies and monitoring standards across multiple service channels.",
    "Conducted objective performance evaluations, tracked quality metrics, and coached team members; coordinated training programs that improved service quality.",
]
NINE = [
    "Executed proactive follow-up on 120+ customer enquiries weekly using Salesforce CRM.",
    "Achieved a 95% first-contact resolution rate across 18 months and contributed to a 25% reduction in repeat contacts through proactive follow-up.",
    "Resolved inbound and outbound support issues with accurate interaction records and cross-department collaboration.",
]
GEM = [
    "Supported daily operational workflows, analysed and improved processes for efficiency, and delivered administrative and special-project support.",
]

SKILLS = [
    ("AI & Automation", "Agentic AI workflows (OpenCode, Google Antigravity, Codex, Claude Code), prompt & context engineering, LLM-based workflow automation, AI-assisted development and debugging, knowledge-management automation"),
    ("Data", "SQL, Python, ETL & data cleaning, data modelling, KPI reporting, Tableau, Google Looker, operational analytics"),
    ("Software", "JavaScript, Python, Node.js, Express.js, React, MongoDB (MERN), REST APIs, Git & GitHub"),
    ("Customer Operations", "Team leadership, workforce planning, SLA management, escalation governance, quality assurance, coaching & onboarding, knowledge management, stakeholder management"),
    ("Tools", "Zoho Desk, Zendesk, Salesforce CRM, 3CX, Slack, Notion, Google Workspace"),
]

PROJECTS = [
    ("Ori — AI Agent Orchestration Framework",
     "Tool-agnostic framework coordinating multiple AI coding agents: structured agent instructions, project rules, skills, and context management for reliable multi-agent development across local and cloud models."),
    ("Customer Success Analytics",
     "Python/SQL project converting customer-service data (ticket volumes, resolution performance, SLA behaviour, escalations) into analysis-ready datasets and Tableau/Looker dashboards for operational decisions."),
    ("Student Management API",
     "Node.js/Express REST API with full CRUD operations, structured API design, and Git-based source control."),
]

CERTS = [
    "<b>ALX:</b> Data Engineering · Data Analytics · AI for Developers II · AI Starter Kit · Professional Foundations",
    "<b>Power Learn Project:</b> Full Stack Software Development (MERN)",
    "<b>Additional:</b> AI Dev Tools Zoomcamp · Claude Code for Non-Programmers · No-Code/Low-Code AI Automation Bootcamp · Frontend Masters learning path",
    "<b>Coursera & LinkedIn Learning:</b> Cloud Computing · Data Analytics · Emotional Intelligence · Critical Thinking · Excel Essential Training",
    "<b>Membership:</b> AI Accelerator Institute",
]

EDU = ("Bayero University, Kano — Bachelor's Degree in Geography (Nigeria)")

SUMMARY_EU = (
    "Customer Operations leader with 13+ years across fintech and telecommunications, progressing from frontline "
    "support into quality assurance, team supervision, and assistant team leadership. Currently leads 30+ Customer "
    "Success Associates at Nomba, a Nigerian fintech, coordinating 100+ daily escalations against strict SLA targets. "
    "Bridges operations and technology: builds agentic AI workflows and automations, develops software in "
    "JavaScript and Python, and turns operational data into decisions with SQL, Tableau, and Looker. Trusted to work "
    "across Engineering, Compliance, Fraud, Data, banks, and financial institutions to resolve what frontline teams cannot.")
SUMMARY_UNI = (
    "Customer Operations leader with 13+ years in fintech and telecommunications and progressive growth from frontline "
    "support into quality assurance, supervision, and assistant team leadership. Currently leads 30+ associates and 100+ "
    "daily escalations at Nomba against strict SLA targets, while applying AI automation, data analytics, and software "
    "development to improve escalation governance, reporting, and operational decision-making.")
SUMMARY_NA = (
    "Customer Operations leader with 13+ years in fintech and telecommunications. Lead 30+ associates and coordinate "
    "100+ daily escalations at Nomba, exceeding SLA targets three consecutive quarters. Bridge operations and technology "
    "with agentic AI workflows, Python/SQL analytics (Tableau, Looker), and JavaScript development to improve SLA "
    "performance, escalation governance, and operational reporting.")

NA_COMPETENCIES = ("Customer Operations Leadership · Customer Success Management · SLA & Escalation Management · "
                   "Quality Assurance · Workforce Planning · Coaching & Onboarding · Operational Reporting · "
                   "Tableau · Google Looker · SQL · Python · Agentic AI & LLM Workflows · Process Automation · "
                   "Zoho Desk · Zendesk · Salesforce CRM · Node.js · React · Git/GitHub · Fintech Operations")


def build_european():
    S = make_styles(GEORGIA, GEORGIA, GOLD, base=9.4, lead=12.7)
    out_name = "Babatunde_Yahaya_CV_European.pdf"
    out_path = os.path.join(OUT, out_name)
    try:
        open(out_path, "ab").close()
    except PermissionError:
        out_path = os.path.join(OUT, "Babatunde_Yahaya_CV_European_new.pdf")
        print("NOTE: original European PDF is open in a viewer; writing _new file")
    doc = SimpleDocTemplate(
        out_path, pagesize=A4,
        leftMargin=1.7 * cm, rightMargin=1.7 * cm, topMargin=1.6 * cm, bottomMargin=1.5 * cm,
        title="Babatunde Yahaya — Curriculum Vitae", author="Babatunde Yahaya",
        subject="Customer Operations Leader — CV", creator="Babatunde Yahaya")
    story = []
    # Header: text left, portrait photo right (European convention)
    photo = Image(os.path.join(OUT, "build", "portrait-cv.jpg"), width=2.5 * cm, height=3.12 * cm)
    left_col = [
        P("<b>BABATUNDE YAHAYA</b>", S["name"]),
        P(f"Customer Operations Leader{NB}—{NB}Customer Success{MID}AI{NB}&{NB}Automation{MID}Data", S["headline"]),
        HRFlowable(width="100%", thickness=1.4, color=GOLD, spaceBefore=3, spaceAfter=3),
        P(CONTACT1, S["contact"]),
        P(CONTACT2, S["contact"]),
    ]
    header_tbl = Table([[left_col, photo]], colWidths=[None, 2.9 * cm])
    header_tbl.setStyle(TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    story.append(header_tbl)

    section(story, S, "PROFESSIONAL PROFILE", simple_para_block(S, SUMMARY_EU), GOLD, top_gap=10)

    exp = []
    exp += entry_two_col(S, "<b>Assistant Team Lead, Customer Support</b>",
                         f"2026{NB}–{NB}Present", ATL,
                         org_line=f"Nomba — Lagos, Nigeria — fintech payments and financial services")
    exp += entry_two_col(S, "<b>Customer Success Team Captain</b>",
                         f"2024{NB}–{NB}2026", CAPTAIN,
                         org_line="Nomba — Lagos, Nigeria")
    exp += entry_two_col(S, "<b>Quality Assurance Specialist</b>",
                         f"2023{NB}–{NB}2024", QA,
                         org_line="Nomba — Lagos, Nigeria")
    exp += entry_two_col(S, "<b>Customer Success Associate</b>",
                         f"Nov{NB}2022{NB}–{NB}2023", CSA,
                         org_line="Nomba — Lagos, Nigeria")
    exp += entry_two_col(S, "<b>Quality Control Specialist</b>",
                         f"Jan{NB}2020{NB}–{NB}Aug{NB}2021", NEGEDGE,
                         org_line="Newedge Financials — Nigeria — remote; held concurrently with a permanent night-shift role at 9mobile")
    exp += entry_two_col(S, "<b>Customer Support Specialist</b>",
                         f"Dec{NB}2014{NB}–{NB}Oct{NB}2022", NINE,
                         org_line="9mobile — Nigeria — telecommunications, permanent night shift")
    exp += entry_two_col(S, "<b>Operations Officer</b>",
                         f"Jan{NB}2012{NB}–{NB}Oct{NB}2014", GEM,
                         org_line="Gemstone Limited — Federal Capital Territory, Nigeria")
    section(story, S, "PROFESSIONAL EXPERIENCE", exp, GOLD)

    skills = [P(f"<b>{k}:</b>{NB}{v}", S["body"]) for k, v in SKILLS]
    section(story, S, "COMPETENCES", skills, GOLD)

    proj = []
    for name, desc in PROJECTS:
        proj += [P(f"<b>{name}</b>", S["org"]), P(desc, S["body"]), Spacer(1, 2.5)]
    section(story, S, "PROJECTS", proj, GOLD)

    edu = [P(EDU, S["body"])]
    section(story, S, "EDUCATION AND TRAINING", edu, GOLD)

    certs = [P(c, S["body"]) for c in CERTS]
    certs.append(P("Languages: English (full professional proficiency). Open to remote work and relocation.", S["body"]))
    section(story, S, "CERTIFICATIONS AND PROFESSIONAL DEVELOPMENT", certs, GOLD)

    doc.build(story)


def build_universal():
    S = make_styles(CALIBRI, CALIBRI, TEAL, base=9.5, lead=13.0)
    doc = SimpleDocTemplate(
        os.path.join(OUT, "Babatunde_Yahaya_Resume_Universal.pdf"), pagesize=A4,
        leftMargin=1.6 * cm, rightMargin=1.6 * cm, topMargin=1.5 * cm, bottomMargin=1.4 * cm,
        title="Babatunde Yahaya — Resume", author="Babatunde Yahaya",
        subject="Customer Operations Leader — Resume", creator="Babatunde Yahaya")
    story = []
    # Header band
    name_tbl = Table([[P("<b>BABATUNDE YAHAYA</b>", S["name"])],
                      [P(f"Customer Operations Leader{SEP}Customer Success{MID}AI{NB}&{NB}Automation{MID}Data", S["headline"])],
                      [P(CONTACT1, S["contact"])],
                      [P(CONTACT2, S["contact"])]],
                     colWidths=[17.8 * cm])
    name_tbl.setStyle(TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (0, 0), 9), ("TOPPADDING", (0, 1), (-1, -1), 2),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 9), ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#eef5f7")),
        ("LINEBELOW", (0, -1), (-1, -1), 1.2, TEAL),
    ]))
    story.append(name_tbl)

    section(story, S, "PROFILE", simple_para_block(S, SUMMARY_UNI), TEAL, top_gap=8)

    exp = []
    exp += entry_two_col(S, "<b>Assistant Team Lead, Customer Support</b>",
                         f"2026{NB}–{NB}Present", ATL, org_line="Nomba — Lagos, Nigeria")
    exp += entry_two_col(S, "<b>Customer Success Team Captain</b>",
                         f"2024{NB}–{NB}2026", CAPTAIN, org_line="Nomba — Lagos, Nigeria")
    exp += entry_two_col(S, "<b>Quality Assurance Specialist</b>",
                         f"2023{NB}–{NB}2024", QA, org_line="Nomba — Lagos, Nigeria")
    exp += entry_two_col(S, "<b>Customer Success Associate</b>",
                         f"Nov{NB}2022{NB}–{NB}2023", CSA, org_line="Nomba — Lagos, Nigeria")
    exp += entry_two_col(S, "<b>Quality Control Specialist</b>",
                         f"Jan{NB}2020{NB}–{NB}Aug{NB}2021", NEGEDGE,
                         org_line="Newedge Financials — Nigeria — remote, concurrent with 9mobile night-shift role")
    exp += entry_two_col(S, "<b>Customer Support Specialist</b>",
                         f"Dec{NB}2014{NB}–{NB}Oct{NB}2022", NINE, org_line="9mobile — Nigeria")
    exp += entry_two_col(S, "<b>Operations Officer</b>",
                         f"Jan{NB}2012{NB}–{NB}Oct{NB}2014", GEM,
                         org_line="Gemstone Limited — Federal Capital Territory, Nigeria")
    section(story, S, "PROFESSIONAL EXPERIENCE", exp, TEAL)

    skills = [P(f"<b>{k}:</b>{NB}{v}", S["body"]) for k, v in SKILLS]
    section(story, S, "SKILLS", skills, TEAL)

    proj = []
    for name, desc in PROJECTS:
        proj += [P(f"<b>{name}</b>", S["org"]), P(desc, S["body"]), Spacer(1, 2.5)]
    section(story, S, "SELECTED PROJECTS", proj, TEAL)

    edu = [P(EDU, S["body"])]
    section(story, S, "EDUCATION", edu, TEAL)
    certs = [P(c, S["body"]) for c in CERTS]
    section(story, S, "CERTIFICATIONS & PROFESSIONAL DEVELOPMENT", certs, TEAL)
    doc.build(story)


def build_north_american():
    S = make_styles(TIMES, TIMES, NAVY, base=9.7, lead=13.0)
    S["name"] = ParagraphStyle("na_name", parent=S["name"], fontSize=21, leading=25)
    S["section"] = ParagraphStyle("na_section", parent=S["section"], fontSize=10.5, tracking=0)
    doc = SimpleDocTemplate(
        os.path.join(OUT, "Babatunde_Yahaya_Resume_North_American.pdf"), pagesize=LETTER,
        leftMargin=1.6 * cm, rightMargin=1.6 * cm, topMargin=1.5 * cm, bottomMargin=1.4 * cm,
        title="Babatunde Yahaya — Resume", author="Babatunde Yahaya",
        subject="Customer Operations Leader — Resume", creator="Babatunde Yahaya")
    story = []
    story.append(P("<b>BABATUNDE YAHAYA</b>", S["name"]))
    story.append(P(f"Customer Operations Leader{SEP}Customer Success{MID}AI{NB}&{NB}Automation{MID}Data", S["headline"]))
    story.append(P(CONTACT1, S["contact"]))
    story.append(P(CONTACT2, S["contact"]))
    story.append(HRFlowable(width="100%", thickness=1.0, color=NAVY, spaceBefore=4, spaceAfter=4))

    section(story, S, "PROFESSIONAL SUMMARY", simple_para_block(S, SUMMARY_NA), NAVY, top_gap=2)
    comp = [P(NA_COMPETENCIES, S["body"])]
    section(story, S, "CORE COMPETENCIES", comp, NAVY)

    def na_entry(title, org, dates, bullets, note=None):
        meta = f"{org}{NB}|{NB}{dates}" + (f"{NB}|{NB}{note}" if note else "")
        return [KeepTogether([P(f"<b>{title}</b>", S["role"]),
                              P(meta, S["meta"])] +
                             [P(f"•{NB}{b}", S["bullet"]) for b in bullets[:2]])] + \
               [P(f"•{NB}{b}", S["bullet"]) for b in bullets[2:]] + [Spacer(1, 2.5)]

    exp = []
    exp += na_entry("Assistant Team Lead, Customer Support", "Nomba (fintech)", "2026 – Present",
                    ATL, note="Lagos, Nigeria")
    exp += na_entry("Customer Success Team Captain", "Nomba", "2024 – 2026",
                    CAPTAIN, note="Lagos, Nigeria")
    exp += na_entry("Quality Assurance Specialist", "Nomba", "2023 – 2024", QA)
    exp += na_entry("Customer Success Associate", "Nomba", "Nov 2022 – 2023", CSA)
    exp += na_entry("Quality Control Specialist", "Newedge Financials", "Jan 2020 – Aug 2021",
                    NEGEDGE, note="Remote, concurrent with 9mobile")
    exp += na_entry("Customer Support Specialist", "9mobile", "Dec 2014 – Oct 2022",
                    NINE, note="Permanent night shift")
    exp += na_entry("Operations Officer", "Gemstone Limited", "Jan 2012 – Oct 2014", GEM)
    section(story, S, "PROFESSIONAL EXPERIENCE", exp, NAVY)

    skills = [P(f"<b>{k}:</b>{NB}{v}", S["body"]) for k, v in SKILLS]
    section(story, S, "TECHNICAL SKILLS & TOOLS", skills, NAVY)

    proj = []
    for name, desc in PROJECTS:
        proj += [P(f"<b>{name}</b> — {desc}", S["body"])]
    section(story, S, "PROJECTS", proj, NAVY)

    edu = [P(EDU, S["body"])]
    section(story, S, "EDUCATION", edu, NAVY)
    certs = [P(c, S["body"]) for c in CERTS]
    section(story, S, "CERTIFICATIONS", certs, NAVY)
    doc.build(story)


if __name__ == "__main__":
    build_european()
    build_universal()
    build_north_american()
    print("done")
