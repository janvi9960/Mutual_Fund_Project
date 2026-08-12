from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

PROJECT = Path(__file__).resolve().parent
CHARTS = PROJECT / "charts"
DASHBOARD = PROJECT / "dashboard"
OUTPUT = PROJECT / "Bluestock_MF_Presentation.pptx"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

TITLE_COLOR = RGBColor(31, 78, 121)
TEXT_COLOR = RGBColor(45, 45, 45)


def add_title(slide, title, subtitle=None):
    """Add a title and optional subtitle to a slide."""
    box = slide.shapes.add_textbox(
        Inches(0.6), Inches(0.35), Inches(12.1), Inches(0.8)
    )
    p = box.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR

    if subtitle:
        sub = slide.shapes.add_textbox(
            Inches(0.65), Inches(1.05), Inches(12), Inches(0.5)
        )
        p = sub.text_frame.paragraphs[0]
        p.text = subtitle
        p.font.size = Pt(14)
        p.font.color.rgb = TEXT_COLOR


def add_bullets(slide, bullets, top=1.5):
    """Add bullet points to a slide."""
    box = slide.shapes.add_textbox(
        Inches(0.8), Inches(top), Inches(11.8), Inches(5.2)
    )
    tf = box.text_frame
    tf.word_wrap = True

    for i, text in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = text
        p.font.size = Pt(20)
        p.font.color.rgb = TEXT_COLOR
        p.space_after = Pt(14)
        p.level = 0


def add_image_slide(title, image_path, caption=None):
    """Add a slide containing an analytical or dashboard image."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, title)

    image_path = Path(image_path)

    if image_path.exists():
        slide.shapes.add_picture(
            str(image_path),
            Inches(0.7),
            Inches(1.35),
            width=Inches(11.9),
            height=Inches(5.45),
        )
    else:
        add_bullets(
            slide,
            [f"Image not found: {image_path.name}"],
            top=1.7,
        )

    if caption:
        box = slide.shapes.add_textbox(
            Inches(0.8), Inches(6.85), Inches(11.7), Inches(0.35)
        )
        p = box.text_frame.paragraphs[0]
        p.text = caption
        p.font.size = Pt(10)
        p.alignment = PP_ALIGN.CENTER
        p.font.color.rgb = TEXT_COLOR

    return slide


# ---------------------------------------------------------
# Slide 1 — Title
# ---------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])

title = slide.shapes.add_textbox(
    Inches(1.0), Inches(2.0), Inches(11.3), Inches(1.2)
)
p = title.text_frame.paragraphs[0]
p.text = "Bluestock Mutual Fund Analytics"
p.font.size = Pt(38)
p.font.bold = True
p.font.color.rgb = TITLE_COLOR
p.alignment = PP_ALIGN.CENTER

subtitle = slide.shapes.add_textbox(
    Inches(1.5), Inches(3.35), Inches(10.3), Inches(1.0)
)
p = subtitle.text_frame.paragraphs[0]
p.text = "Final Capstone Project"
p.font.size = Pt(26)
p.font.bold = True
p.alignment = PP_ALIGN.CENTER
p.font.color.rgb = TEXT_COLOR

# ---------------------------------------------------------
# Slide 2 — Problem & Objective
# ---------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Problem & Objective")

add_bullets(
    slide,
    [
        "Build an analytical framework for evaluating mutual fund performance and investor behaviour.",
        "Combine fund, market, investor and sector-level information into a unified analytics workflow.",
        "Measure returns, risk, concentration and investor patterns using reproducible Python analysis.",
        "Provide actionable fund insights through a Power BI dashboard and recommendation engine.",
    ],
)

# ---------------------------------------------------------
# Slide 3 — Data Sources
# ---------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Data Sources")

add_bullets(
    slide,
    [
        "Mutual fund and scheme-level data used for performance and NAV analysis.",
        "Investor analytics covering age, gender, geography, SIP activity and folio behaviour.",
        "Benchmark and market information used for comparative performance analysis.",
        "Sector allocation data used for concentration and HHI analysis.",
        "Processed data stored and queried through the project data pipeline and SQLite database.",
    ],
)

# ---------------------------------------------------------
# Slide 4 — Architecture / ETL
# ---------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Project Architecture & ETL")

add_bullets(
    slide,
    [
        "Extract: collect raw mutual fund, investor, benchmark and sector datasets.",
        "Transform: clean missing values, standardize fields, validate records and derive analytical metrics.",
        "Load: store processed information in the project database and analytical datasets.",
        "Analyze: perform EDA, performance, risk, investor and concentration analysis.",
        "Present: publish insights through charts, Power BI and the final recommendation workflow.",
    ],
)

# ---------------------------------------------------------
# Slide 5 — EDA Highlights 1
# ---------------------------------------------------------
add_image_slide(
    "EDA Highlights — Market & Fund Trends",
    CHARTS / "NAV_Trend.png",
    "NAV trend provides a view of fund movement over time.",
)

# ---------------------------------------------------------
# Slide 6 — EDA Highlights 2
# ---------------------------------------------------------
add_image_slide(
    "EDA Highlights — Investor Behaviour",
    CHARTS / "Gender_Split.png",
    "Investor demographic distribution highlights participation patterns.",
)

# ---------------------------------------------------------
# Slide 7 — Performance Metrics 1
# ---------------------------------------------------------
add_image_slide(
    "Performance Metrics — Benchmark Comparison",
    PROJECT / "benchmark_comparison_chart.png",
    "Fund performance compared with the selected benchmark.",
)

# ---------------------------------------------------------
# Slide 8 — Performance Metrics 2
# ---------------------------------------------------------
add_image_slide(
    "Performance Metrics — Risk-Adjusted Performance",
    PROJECT / "rolling_sharpe_chart.png",
    "Rolling Sharpe analysis provides a view of risk-adjusted performance over time.",
)

# ---------------------------------------------------------
# Slide 9 — Dashboard Screenshot 1
# ---------------------------------------------------------
add_image_slide(
    "Power BI Dashboard — Overview",
    DASHBOARD / "dashboard_overview.png",
    "Interactive dashboard overview for mutual fund analytics.",
)

# ---------------------------------------------------------
# Slide 10 — Dashboard Screenshot 2
# ---------------------------------------------------------
add_image_slide(
    "Power BI Dashboard — Investor Analytics",
    DASHBOARD / "investor_analytics.png",
    "Investor analytics dashboard showing demographic and investment behaviour insights.",
)

# ---------------------------------------------------------
# Slide 11 — Key Findings
# ---------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Key Findings")

add_bullets(
    slide,
    [
        "Mutual fund performance varies materially across schemes and categories.",
        "Risk-adjusted metrics provide a more useful comparison than returns alone.",
        "Investor participation differs across demographic and geographic segments.",
        "Sector concentration can create additional portfolio-level risk.",
        "Combining performance, risk and investor analytics improves fund evaluation.",
        "The recommendation engine can support more structured fund selection.",
    ],
)

# ---------------------------------------------------------
# Slide 12 — Thank You
# ---------------------------------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])

box = slide.shapes.add_textbox(
    Inches(1.0), Inches(2.6), Inches(11.3), Inches(1.2)
)
p = box.text_frame.paragraphs[0]
p.text = "Thank You"
p.font.size = Pt(42)
p.font.bold = True
p.font.color.rgb = TITLE_COLOR
p.alignment = PP_ALIGN.CENTER

box = slide.shapes.add_textbox(
    Inches(1.5), Inches(4.0), Inches(10.3), Inches(0.8)
)
p = box.text_frame.paragraphs[0]
p.text = "Bluestock Mutual Fund Analytics — Final Capstone Project"
p.font.size = Pt(20)
p.alignment = PP_ALIGN.CENTER
p.font.color.rgb = TEXT_COLOR


# Save presentation
prs.save(OUTPUT)

print(f"Presentation created successfully: {OUTPUT}")
print(f"Total slides: {len(prs.slides)}")