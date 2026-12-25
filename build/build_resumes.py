#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build three tailored resumes from content.yaml (single source of truth).

Outputs:
  Babatunde_Yahaya_CV_European.pdf          (A4, serif, gold)
  Babatunde_Yahaya_Resume_Universal.pdf     (A4, sans, teal)
  Babatunde_Yahaya_Resume_North_American.pdf (US Letter, serif, navy, ATS)
"""
import sys
from pathlib import Path

import yaml
from reportlab.lib.pagesizes import A4, LETTER
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable,
    Table, TableStyle, KeepTogether, CondPageBreak, Image,
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily

# ---------------------------------------------------------------------------
# Paths (all relative to project root = parent of build/)
# ---------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parent.parent
CONTENT_PATH = ROOT / "content.yaml"

FONTS = {
    "serif": {
        "regular": "/usr/share/fonts/liberation-serif-fonts/LiberationSerif-Regular.ttf",
        "bold": "/usr/share/fonts/liberation-serif-fonts/LiberationSerif-Bold.ttf",
        "italic": "/usr/share/fonts/liberation-serif-fonts/LiberationSerif-Italic.ttf",
        "bolditalic": "/usr/share/fonts/liberation-serif-fonts/LiberationSerif-BoldItalic.ttf",
    },
    "sans": {
        "regular": "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Regular.ttf",
        "bold": "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf",
        "italic": "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Italic.ttf",
        "bolditalic": "/usr/share/fonts/liberation-sans-fonts/LiberationSans-BoldItalic.ttf",
    },
}

GRAPHITE = colors.HexColor("#1b1a18")
MUTED = colors.HexColor("#6f6d66")
GOLD = colors.HexColor("#796e4d")
TEAL = colors.HexColor("#2e7d97")
NAVY = colors.HexColor("#456e98")

NB = "\u00a0"


def register(font_family, paths):
    pdfmetrics.registerFont(TTFont(font_family, paths["regular"]))
    pdfmetrics.registerFont(TTFont(font_family + "-Bold", paths["bold"]))
    pdfmetrics.registerFont(TTFont(font_family + "-Italic", paths["italic"]))
    pdfmetrics.registerFont(TTFont(font_family + "-BoldItalic", paths["bolditalic"]))
    registerFontFamily(font_family, normal=font_family, bold=font_family + "-Bold",
                       italic=font_family + "-Italic", boldItalic=font_family + "-BoldItalic")
    return font_family


SERIF = register("TNR", FONTS["serif"])
SANS = register("Calibri", FONTS["sans"])


def load_content():
    with open(CONTENT_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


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
                               textColor=GRAPHITE, alignment=TA_LEFT)
    s["bullet"] = ParagraphStyle("bullet", fontName=font_body, fontSize=base, leading=lead,
                                 textColor=GRAPHITE, leftIndent=11, bulletIndent=1,
                                 bulletFontName=font_body, spaceBefore=0.3, spaceAfter=0.3)
    return s


def section(story, S, title, first_block, rule_color, top_gap=7):
    story.append(CondPageBreak(3.4 * cm))
    story.append(Spacer(1, top_gap))
    story.append(P(f"<b>{title}</b>", S["section"]))
    story.append(HRFlowable(width="100%", thickness=0.9, color=rule_color,
                            spaceBefore=2.5, spaceAfter=4))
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
    head_block = rows + [P(f"\u2022{NB}{b}", S["bullet"]) for b in bullets[:keep_first]]
    rest = [P(f"\u2022{NB}{b}", S["bullet"]) for b in bullets[keep_first:]]
    return [KeepTogether(head_block)] + rest + [Spacer(1, 2.5)]


def simple_para_block(S, text):
    return [P(text, S["body"])]


# ---------------------------------------------------------------------------
# Content extraction from YAML
# ---------------------------------------------------------------------------
def build_all():
    data = load_content()
    person = data["person"]
    summary = data["summary"]
    experience = data["experience"]
    skills = data["skills"]
    projects = data["projects"]
    education = data["education"]
    certifications = data["certifications"]
    na_competencies = data["na_competencies"]
    languages = data["languages"]

    HEADLINE = person["headline"]

    # Experience bullets by role key
    exp_by_role = {e["role"]: e for e in experience}

    def entry_for(S, role_key):
        e = exp_by_role[role_key]
        org = e["org"]
        if e.get("org_detail"):
            org = f"{org} — {e['org_detail']}"
        org_line = f"{org} — {e['location']}"
        if e.get("note"):
            org_line += f" — {e['note']}"
        return entry_two_col(
            S, f"<b>{e['role']}</b>", e["dates"], e["bullets"],
            org_line=org_line,
        )

    # ── European CV (serif, gold, A4, photo right) ──
    def build_european(S):
        out = ROOT / "Babatunde_Yahaya_CV_European.pdf"
        doc = SimpleDocTemplate(
            str(out), pagesize=A4,
            leftMargin=1.7 * cm, rightMargin=1.7 * cm, topMargin=1.6 * cm, bottomMargin=1.5 * cm,
            title=f"{person['name']} — Curriculum Vitae", author=person["name"],
            subject="Customer Operations Leader — CV", creator=person["name"],
        )
        story = []
        photo = ROOT / "build" / "portrait-cv.jpg"
        left_col = [
            P(f"<b>{person['name']}</b>", S["name"]),
            P(HEADLINE, S["headline"]),
            HRFlowable(width="100%", thickness=1.4, color=GOLD, spaceBefore=3, spaceAfter=3),
            P(f"{person['location']}{NB}|{NB}{person['phone']}{NB}|{NB}{person['email']}", S["contact"]),
            P(f"{person['linkedin']}{NB}|{NB}{person['github']}", S["contact"]),
        ]
        if photo.exists():
            photo_img = Image(str(photo), width=2.5 * cm, height=3.12 * cm)
            header_tbl = Table([[left_col, photo_img]], colWidths=[None, 2.9 * cm])
            header_tbl.setStyle(TableStyle([
                ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]))
        else:
            header_tbl = Table([[left_col]], colWidths=[None])
            header_tbl.setStyle(TableStyle([
                ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]))
        story.append(header_tbl)

        section(story, S, "PROFESSIONAL PROFILE", simple_para_block(S, summary["long"]), GOLD, top_gap=10)

        exp = []
        exp += entry_for(S, "Assistant Team Lead, Customer Support")
        exp += entry_for(S, "Customer Success Team Captain")
        exp += entry_for(S, "Quality Assurance Specialist")
        exp += entry_for(S, "Customer Success Associate")
        exp += entry_for(S, "Quality Control Specialist")
        exp += entry_for(S, "Customer Support Specialist")
        exp += entry_for(S, "Operations Officer")
        section(story, S, "PROFESSIONAL EXPERIENCE", exp, GOLD)

        skills_pars = [P(f"<b>{sk['category']}:</b>{NB}{sk['items']}", S["body"]) for sk in skills]
        section(story, S, "COMPETENCES", skills_pars, GOLD)

        proj = []
        for pr in projects:
            proj += [P(f"<b>{pr['name']}</b>", S["org"]), P(pr["desc"], S["body"]), Spacer(1, 2.5)]
        section(story, S, "PROJECTS", proj, GOLD)

        edu = [P(f"{education['degree']} — {education['school']}", S["body"])]
        section(story, S, "EDUCATION AND TRAINING", edu, GOLD)

        certs = [P(f"<b>{c['category']}:</b>{NB}{c['items']}", S["body"]) for c in certifications]
        certs.append(P(f"Languages: {languages}", S["body"]))
        section(story, S, "CERTIFICATIONS AND PROFESSIONAL DEVELOPMENT", certs, GOLD)

        doc.build(story)
        print(f"wrote {out}")

    # ── Universal resume (sans, teal, A4) ──
    def build_universal(S):
        out = ROOT / "Babatunde_Yahaya_Resume_Universal.pdf"
        doc = SimpleDocTemplate(
            str(out), pagesize=A4,
            leftMargin=1.6 * cm, rightMargin=1.6 * cm, topMargin=1.5 * cm, bottomMargin=1.4 * cm,
            title=f"{person['name']} — Resume", author=person["name"],
            subject="Customer Operations Leader — Resume", creator=person["name"],
        )
        story = []
        name_tbl = Table([
            [P(f"<b>{person['name']}</b>", S["name"])],
            [P(HEADLINE, S["headline"])],
            [P(f"{person['location']}{NB}|{NB}{person['phone']}{NB}|{NB}{person['email']}", S["contact"])],
            [P(f"{person['linkedin']}{NB}|{NB}{person['github']}", S["contact"])],
        ], colWidths=[17.8 * cm])
        name_tbl.setStyle(TableStyle([
            ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ("TOPPADDING", (0, 0), (0, 0), 9), ("TOPPADDING", (0, 1), (-1, -1), 2),
            ("BOTTOMPADDING", (0, -1), (-1, -1), 9), ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#eef5f7")),
            ("LINEBELOW", (0, -1), (-1, -1), 1.2, TEAL),
        ]))
        story.append(name_tbl)

        section(story, S, "PROFILE", simple_para_block(S, summary["short"]), TEAL, top_gap=8)

        exp = []
        exp += entry_for(S, "Assistant Team Lead, Customer Support")
        exp += entry_for(S, "Customer Success Team Captain")
        exp += entry_for(S, "Quality Assurance Specialist")
        exp += entry_for(S, "Customer Success Associate")
        exp += entry_for(S, "Quality Control Specialist")
        exp += entry_for(S, "Customer Support Specialist")
        exp += entry_for(S, "Operations Officer")
        section(story, S, "PROFESSIONAL EXPERIENCE", exp, TEAL)

        skills_pars = [P(f"<b>{sk['category']}:</b>{NB}{sk['items']}", S["body"]) for sk in skills]
        section(story, S, "SKILLS", skills_pars, TEAL)

        proj = []
        for pr in projects:
            proj += [P(f"<b>{pr['name']}</b>", S["org"]), P(pr["desc"], S["body"]), Spacer(1, 2.5)]
        section(story, S, "SELECTED PROJECTS", proj, TEAL)

        edu = [P(f"{education['degree']} — {education['school']}", S["body"])]
        section(story, S, "EDUCATION", edu, TEAL)
        certs = [P(f"<b>{c['category']}:</b>{NB}{c['items']}", S["body"]) for c in certifications]
        section(story, S, "CERTIFICATIONS & PROFESSIONAL DEVELOPMENT", certs, TEAL)

        doc.build(story)
        print(f"wrote {out}")

    # ── North American ATS (serif, navy, US Letter) ──
    def build_north_american(S):
        S["name"] = ParagraphStyle("na_name", parent=S["name"], fontSize=20, leading=23)
        S["section"] = ParagraphStyle("na_section", parent=S["section"], fontSize=10)
        S["body"] = ParagraphStyle("na_body", parent=S["body"], fontSize=9.2, leading=12.2)
        S["bullet"] = ParagraphStyle("na_bullet", parent=S["bullet"], fontSize=9.2, leading=12.2)
        out = ROOT / "Babatunde_Yahaya_Resume_North_American.pdf"
        doc = SimpleDocTemplate(
            str(out), pagesize=LETTER,
            leftMargin=1.6 * cm, rightMargin=1.6 * cm, topMargin=1.5 * cm, bottomMargin=1.4 * cm,
            title=f"{person['name']} — Resume", author=person["name"],
            subject="Customer Operations Leader — Resume", creator=person["name"],
        )
        story = []
        story.append(P(f"<b>{person['name']}</b>", S["name"]))
        story.append(P(HEADLINE, S["headline"]))
        story.append(P(f"{person['location']}{NB}|{NB}{person['phone']}{NB}|{NB}{person['email']}", S["contact"]))
        story.append(P(f"{person['linkedin']}{NB}|{NB}{person['github']}", S["contact"]))
        story.append(HRFlowable(width="100%", thickness=1.0, color=NAVY, spaceBefore=4, spaceAfter=4))

        section(story, S, "PROFESSIONAL SUMMARY", simple_para_block(S, summary["na"]), NAVY, top_gap=2)
        comp = [P(na_competencies, S["body"])]
        section(story, S, "CORE COMPETENCIES", comp, NAVY)

        def na_entry(title, org, dates, bullets, note=None):
            meta = f"{org}{NB}|{NB}{dates}" + (f"{NB}|{NB}{note}" if note else "")
            return [KeepTogether([P(f"<b>{title}</b>", S["role"]),
                                  P(meta, S["meta"])] +
                                 [P(f"\u2022{NB}{b}", S["bullet"]) for b in bullets[:2]])] + \
                   [P(f"\u2022{NB}{b}", S["bullet"]) for b in bullets[2:]] + [Spacer(1, 2.5)]

        exp = []
        exp += na_entry("Assistant Team Lead, Customer Support", "Nomba (fintech)", "2026 – Present",
                        exp_by_role["Assistant Team Lead, Customer Support"]["bullets"], note="Lagos, Nigeria")
        exp += na_entry("Customer Success Team Captain", "Nomba", "2024 – 2026",
                        exp_by_role["Customer Success Team Captain"]["bullets"], note="Lagos, Nigeria")
        exp += na_entry("Quality Assurance Specialist", "Nomba", "2023 – 2024",
                        exp_by_role["Quality Assurance Specialist"]["bullets"])
        exp += na_entry("Customer Success Associate", "Nomba", "Nov 2022 – 2023",
                        exp_by_role["Customer Success Associate"]["bullets"])
        exp += na_entry("Quality Control Specialist", "Newedge Financials", "Jan 2020 – Aug 2021",
                        exp_by_role["Quality Control Specialist"]["bullets"],
                        note="Remote, concurrent with 9mobile")
        exp += na_entry("Customer Support Specialist", "9mobile", "Dec 2014 – Oct 2022",
                        exp_by_role["Customer Support Specialist"]["bullets"],
                        note="Permanent night shift")
        exp += na_entry("Operations Officer", "Gemstone Limited", "Jan 2012 – Oct 2014",
                        exp_by_role["Operations Officer"]["bullets"])
        section(story, S, "PROFESSIONAL EXPERIENCE", exp, NAVY)

        skills_pars = [P(f"<b>{sk['category']}:</b>{NB}{sk['items']}", S["body"]) for sk in skills]
        section(story, S, "TECHNICAL SKILLS & TOOLS", skills_pars, NAVY)

        proj = []
        for pr in projects:
            proj += [P(f"<b>{pr['name']}</b> — {pr['desc']}", S["body"])]
        section(story, S, "PROJECTS", proj, NAVY)

        edu = [P(f"{education['degree']} — {education['school']}", S["body"])]
        section(story, S, "EDUCATION", edu, NAVY)
        certs = [P(f"<b>{c['category']}:</b>{NB}{c['items']}", S["body"])
                 for c in certifications if c["category"] != "Membership"]
        section(story, S, "CERTIFICATIONS & PROFESSIONAL DEVELOPMENT", certs, NAVY)

        doc.build(story)
        print(f"wrote {out}")

    build_european(make_styles(SERIF, SERIF, GOLD, base=9.4, lead=12.7))
    build_universal(make_styles(SANS, SANS, TEAL, base=9.5, lead=13.0))
    build_north_american(make_styles(SERIF, SERIF, NAVY, base=9.7, lead=13.0))
    print("done")


if __name__ == "__main__":
    build_all()
