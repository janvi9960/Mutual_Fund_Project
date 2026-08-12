from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Image, Table, TableStyle
)
import os


OUTPUT = "reports/Final_Report.pdf"
os.makedirs("reports", exist_ok=True)

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    rightMargin=45,
    leftMargin=45,
    topMargin=45,
    bottomMargin=45,
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "TitleCustom",
    parent=styles["Title"],
    alignment=TA_CENTER,
    fontSize=24,
    leading=30,
    spaceAfter=20,
)

heading_style = ParagraphStyle(
    "HeadingCustom",
    parent=styles["Heading1"],
    fontSize=17,
    leading=21,
    spaceBefore=10,
    spaceAfter=12,
)

body_style = ParagraphStyle(
    "BodyCustom",
    parent=styles["BodyText"],
    fontSize=10.5,
    leading=16,
    spaceAfter=9,
)

story = []


def add_page_title(title):
    story.append(Paragraph(title, heading_style))
    story.append(Spacer(1, 8))


def add_body(text):
    story.append(Paragraph(text, body_style))


# ---------------------------------------------------------
# COVER PAGE
# ---------------------------------------------------------
story.append(Spacer(1, 1.5 * inch))
story.append(Paragraph("Bluestock Mutual Fund Analytics", title_style))
story.append(Paragraph(
    "Final Capstone Project Report",
    ParagraphStyle(
        "Subtitle",
        parent=styles["Heading2"],
        alignment=TA_CENTER,
        fontSize=16,
    )
))
story.append(Spacer(1, 0.5 * inch))
story.append(Paragraph(
    "Data Engineering • Exploratory Data Analysis • "
    "Performance Analytics • Investor Analytics • Power BI Dashboard",
    ParagraphStyle(
        "CoverText",
        parent=body_style,
        alignment=TA_CENTER,
        fontSize=12,
    )
))
story.append(Spacer(1, 2 * inch))
story.append(Paragraph(
    "Bluestock Fintech Capstone",
    ParagraphStyle(
        "Footer",
        parent=body_style,
        alignment=TA_CENTER,
    )
))
story.append(PageBreak())


# ---------------------------------------------------------
# 1. EXECUTIVE SUMMARY
# ---------------------------------------------------------
add_page_title("1. Executive Summary")

add_body(
    "This project develops an end-to-end analytics solution for the Indian "
    "mutual fund ecosystem. The solution combines data ingestion, cleaning, "
    "exploratory analysis, fund performance analysis, investor behaviour "
    "analysis, portfolio concentration analysis, and an interactive Power BI dashboard."
)

add_body(
    "The analytical work covers 40 mutual fund schemes and evaluates historical "
    "risk using Value at Risk (VaR) and Conditional Value at Risk (CVaR), "
    "risk-adjusted performance using rolling 90-day Sharpe ratios, investor "
    "cohorts, SIP continuity, fund recommendations, and sector concentration "
    "using the Herfindahl-Hirschman Index (HHI)."
)

add_body(
    "The project also provides a practical dashboard containing Industry Overview, "
    "Fund Performance, Investor Analytics, NAV Detail, and SIP & Market Trends views."
)

add_body(
    "The final solution is designed to help analysts and investors understand "
    "fund performance, risk, investor behaviour, and concentration while providing "
    "a reusable analytical workflow."
)

story.append(PageBreak())


# ---------------------------------------------------------
# 2. DATA SOURCES
# ---------------------------------------------------------
add_page_title("2. Data Sources")

add_body(
    "The project uses multiple structured datasets covering mutual fund schemes, "
    "NAV history, AUM, SIP inflows, category inflows, investor transactions, "
    "portfolio holdings, industry information, and benchmark indices."
)

data_rows = [
    ["Dataset", "Purpose"],
    ["Fund Master", "Scheme and fund-house information"],
    ["NAV History", "Historical NAV and return analysis"],
    ["AUM by Fund House", "Assets under management analysis"],
    ["Monthly SIP Inflows", "SIP market trend analysis"],
    ["Category Inflows", "Category-level market analysis"],
    ["Industry Folio Count", "Industry folio and investor analysis"],
    ["Scheme Performance", "Returns, Sharpe, beta and risk metrics"],
    ["Investor Transactions", "Investor behaviour and SIP analysis"],
    ["Portfolio Holdings", "Sector concentration and HHI analysis"],
    ["Benchmark Indices", "Benchmark comparison"],
]

table = Table(data_rows, colWidths=[2.2 * inch, 4.5 * inch])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("FONTSIZE", (0, 0), (-1, -1), 9),
]))
story.append(table)
story.append(PageBreak())


# ---------------------------------------------------------
# 3. ETL DESIGN
# ---------------------------------------------------------
add_page_title("3. ETL Design")

add_body(
    "The project follows an Extract, Transform and Load approach. Raw CSV datasets "
    "are collected from the source data directory and transformed into analysis-ready "
    "datasets."
)

add_body(
    "During transformation, duplicate records, inconsistent formats, missing values, "
    "date fields, numeric fields, and scheme identifiers are handled. The AMFI code "
    "is used as a common scheme identifier across analytical datasets."
)

add_body(
    "Cleaned datasets are stored in the processed data directory. SQLite is also used "
    "as a structured analytical store, while Power BI consumes the prepared datasets "
    "for dashboard development."
)

add_body(
    "The ETL workflow improves reproducibility by separating raw data from cleaned "
    "analytical data and downstream reporting."
)

story.append(PageBreak())


# ---------------------------------------------------------
# 4. EDA FINDINGS
# ---------------------------------------------------------
add_page_title("4. Exploratory Data Analysis Findings")

add_body(
    "Exploratory analysis was performed to understand the distribution of mutual fund "
    "categories, fund-house representation, AUM, returns, investor transactions, "
    "SIP activity, and market trends."
)

add_body(
    "The analysis shows substantial variation in fund size, risk characteristics, "
    "returns, and investor activity across schemes. Equity categories such as Large Cap, "
    "Small Cap, Mid Cap, Flexi Cap, Value and ELSS form an important part of the "
    "analytical universe."
)

add_body(
    "Investor transaction analysis reveals differences across states, age groups, "
    "city tiers and transaction types. These dimensions provide useful segmentation "
    "for understanding investor behaviour."
)

add_body(
    "The EDA stage also establishes the basis for subsequent performance, risk, "
    "cohort and SIP continuity analysis."
)

story.append(PageBreak())


# ---------------------------------------------------------
# 5. PERFORMANCE ANALYSIS
# ---------------------------------------------------------
add_page_title("5. Performance and Risk Analysis")

add_body(
    "Historical Value at Risk (VaR) is calculated at the 95% confidence level using "
    "the fifth percentile of the daily return distribution. CVaR is calculated as "
    "the mean of returns falling below the VaR threshold."
)

add_body(
    "Rolling 90-day Sharpe ratios are used to evaluate risk-adjusted performance over "
    "time. The measure uses the rolling mean divided by rolling standard deviation and "
    "annualizes the result using the square root of 252."
)

add_body(
    "The analysis compares risk and performance across schemes and identifies differences "
    "in volatility, downside risk, and risk-adjusted returns."
)

if os.path.exists("var_cvar_report.csv"):
    story.append(Spacer(1, 10))
    story.append(Paragraph(
        "The project also produces a scheme-level VaR/CVaR report for the analyzed funds.",
        body_style
    ))

if os.path.exists("rolling_sharpe_chart.png"):
    story.append(Spacer(1, 10))
    story.append(Image(
        "rolling_sharpe_chart.png",
        width=6.3 * inch,
        height=4.2 * inch,
    ))

story.append(PageBreak())


# ---------------------------------------------------------
# 6. INVESTOR ANALYTICS
# ---------------------------------------------------------
add_page_title("6. Investor Analytics")

add_body(
    "Investor cohort analysis groups investors according to their first transaction year "
    "and evaluates average SIP amount, total investment and fund preferences."
)

add_body(
    "The 2024 cohort represents the largest investment base in the analyzed cohort data, "
    "with approximately ₹3.49 billion in total investment and 4,803 investors."
)

add_body(
    "SIP continuity analysis considers investors with at least six SIP transactions. "
    "Average gaps between SIP dates are calculated, and investors with an average gap "
    "greater than 35 days are classified as at-risk."
)

add_body(
    "The analysis identified 1,332 at-risk investors and 30 regular investors among "
    "the 1,362 investors meeting the six-transaction threshold."
)

story.append(PageBreak())


# ---------------------------------------------------------
# 7. FUND RECOMMENDER
# ---------------------------------------------------------
add_page_title("7. Fund Recommendation Engine")

add_body(
    "A simple rule-based recommendation engine was developed using investor risk appetite "
    "as the input. Low, Moderate and High risk preferences are mapped to corresponding "
    "risk grades."
)

add_body(
    "Within the matching risk group, funds are sorted by Sharpe ratio and the top three "
    "schemes are displayed. This provides a transparent and explainable recommendation "
    "approach rather than a black-box model."
)

story.append(PageBreak())


# ---------------------------------------------------------
# 8. SECTOR CONCENTRATION
# ---------------------------------------------------------
add_page_title("8. Sector HHI Concentration Analysis")

add_body(
    "The Herfindahl-Hirschman Index (HHI) is calculated by summing the squared sector "
    "weights for each fund. A higher HHI indicates greater concentration in a smaller "
    "number of sectors."
)

add_body(
    "Among the analyzed equity funds, Axis Bluechip Fund - Regular - Growth recorded "
    "the highest HHI at approximately 0.297. Other highly concentrated schemes included "
    "Mirae Asset Tax Saver Fund, HDFC Mid-Cap Opportunities Fund, UTI Flexi Cap Fund "
    "and DSP Midcap Fund."
)

add_body(
    "HHI provides an additional portfolio-risk perspective beyond volatility and VaR "
    "because concentration can increase dependence on a limited number of sectors."
)

story.append(PageBreak())


# ---------------------------------------------------------
# 9. DASHBOARD
# ---------------------------------------------------------
add_page_title("9. Power BI Dashboard")

add_body(
    "The Power BI dashboard provides an interactive interface for exploring industry "
    "trends, fund performance, investor behaviour, NAV details and SIP market trends."
)

dashboard_images = [
    ("Industry Overview", "dashboard/industry_overview.png"),
    ("Fund Performance", "dashboard/Fund_Performance.png"),
    ("Investor Analytics", "dashboard/investor_analytics.png"),
    ("SIP & Market Trends", "dashboard/Sip_Market_Trend.png"),
]

for title, path in dashboard_images:
    if os.path.exists(path):
        story.append(Paragraph(title, styles["Heading2"]))
        story.append(Image(path, width=6.2 * inch, height=3.6 * inch))
        story.append(Spacer(1, 12))

story.append(PageBreak())


# ---------------------------------------------------------
# 10. KEY FINDINGS
# ---------------------------------------------------------
add_page_title("10. Key Findings")

findings = [
    "Risk-adjusted performance varies substantially across mutual fund schemes.",
    "The 2024 investor cohort has substantially higher total investment than the 2025 cohort.",
    "SIP continuity is an important investor-retention issue, with most qualifying investors classified as at-risk.",
    "Sector concentration varies significantly across equity funds, with some funds showing HHI close to 0.30.",
    "Combining performance, risk, investor behaviour and concentration provides a more complete view of mutual fund health.",
]

for finding in findings:
    add_body("• " + finding)

story.append(PageBreak())


# ---------------------------------------------------------
# 11. LIMITATIONS
# ---------------------------------------------------------
add_page_title("11. Limitations")

add_body(
    "Historical analysis is dependent on the availability and quality of historical "
    "market and transaction data. Past performance does not guarantee future results."
)

add_body(
    "The recommendation engine is intentionally simple and uses risk grade and Sharpe "
    "ratio rather than a complete suitability assessment."
)

add_body(
    "The HHI analysis uses available portfolio weights and therefore reflects the "
    "portfolio snapshot represented in the dataset rather than continuous holdings."
)

add_body(
    "Investor behaviour analysis is based on recorded transactions and may not capture "
    "investor activity outside the available dataset."
)

story.append(PageBreak())


# ---------------------------------------------------------
# 12. RECOMMENDATIONS
# ---------------------------------------------------------
add_page_title("12. Recommendations")

recommendations = [
    "Monitor funds with persistently high downside risk and volatility.",
    "Use rolling Sharpe ratios to evaluate whether risk-adjusted performance is stable.",
    "Develop investor-retention campaigns for investors classified as SIP at-risk.",
    "Monitor sector concentration for funds with high HHI values.",
    "Enhance the recommendation engine with investor goals, investment horizon and suitability constraints.",
    "Automate the ETL and dashboard refresh process for regular reporting.",
]

for recommendation in recommendations:
    add_body("• " + recommendation)

story.append(PageBreak())


# ---------------------------------------------------------
# 13. CONCLUSION
# ---------------------------------------------------------
add_page_title("13. Conclusion")

add_body(
    "The Bluestock Mutual Fund Analytics project demonstrates an end-to-end analytical "
    "workflow covering data preparation, exploratory analysis, risk measurement, "
    "performance evaluation, investor analytics, portfolio concentration and business "
    "intelligence reporting."
)

add_body(
    "The combination of Python analytics and Power BI provides both analytical depth "
    "and business-friendly visualization. The resulting solution can serve as a "
    "foundation for future enhancements such as automated refreshes, advanced investor "
    "segmentation and more sophisticated recommendation models."
)


doc.build(story)

print(f"Final report created successfully: {OUTPUT}")