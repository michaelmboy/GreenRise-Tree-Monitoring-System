
import openpyxl
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)
from reportlab.lib.units import mm
from datetime import datetime

# GREENRISE BRAND COLOURS
DARK_GREEN = colors.HexColor("#1B5E20")
LIGHT_GREEN = colors.HexColor("#D9EAD3")

# OPEN EXCEL WORKBOOK
workbook = openpyxl.load_workbook(
    "GreenRise_Tree_Monitoring.xlsx",
    data_only=True
)

sheet = workbook["Tree Register"]

# READ TREE RECORDS
records = []
total_planted = 0
total_surviving = 0

for row in range(4, sheet.max_row + 1):
    tree_id = sheet.cell(row, 1).value
    species = sheet.cell(row, 2).value
    location = sheet.cell(row, 3).value
    date_planted = sheet.cell(row, 4).value
    planted = sheet.cell(row, 5).value or 0
    surviving = sheet.cell(row, 6).value or 0

    if planted > 0 or surviving > 0:
        dead = planted - surviving
        rate = (surviving / planted * 100) if planted else 0

        records.append([
            tree_id, species, location, str(date_planted),
            planted, surviving, dead, f"{rate:.1f}%"
        ])

        total_planted += planted
        total_surviving += surviving

total_dead = total_planted - total_surviving
overall_rate = (
    total_surviving / total_planted * 100
    if total_planted else 0
)

# CREATE PDF
pdf = SimpleDocTemplate(
    "GreenRise_Tree_Monitoring_Report.pdf",
    pagesize=A4,
    rightMargin=15*mm,
    leftMargin=15*mm,
    topMargin=15*mm,
    bottomMargin=15*mm
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "GreenRiseTitle",
    parent=styles["Title"],
    textColor=DARK_GREEN,
    alignment=TA_CENTER,
    fontSize=20,
    spaceAfter=5
)

subtitle_style = ParagraphStyle(
    "GreenRiseSubtitle",
    parent=styles["Normal"],
    textColor=DARK_GREEN,
    alignment=TA_CENTER,
    fontSize=11,
    spaceAfter=12
)

story = []

story.append(Paragraph("GREENRISE CBO", title_style))
story.append(Paragraph(
    "TREE GROWING MONITORING REPORT",
    subtitle_style
))

story.append(Paragraph(
    "<b>Project:</b> Sensi Ward Tree Growing Initiative",
    styles["Normal"]
))
story.append(Paragraph(
    "<b>Location:</b> Sensi Ward, Kitutu Chache North, "
    "Kisii County, Kenya",
    styles["Normal"]
))
story.append(Paragraph(
    f"<b>Report generated:</b> {datetime.now():%d %B %Y}",
    styles["Normal"]
))

story.append(Spacer(1, 12))

# SUMMARY TABLE
summary_data = [
    ["MONITORING INDICATOR", "RESULT"],
    ["Total trees planted", str(total_planted)],
    ["Total trees surviving", str(total_surviving)],
    ["Total trees dead", str(total_dead)],
    ["Overall survival rate", f"{overall_rate:.2f}%"]
]

summary_table = Table(summary_data, colWidths=[100*mm, 55*mm])

summary_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), DARK_GREEN),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("BACKGROUND", (0, 1), (-1, -1), LIGHT_GREEN),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
    ("PADDING", (0, 0), (-1, -1), 8),
]))

story.append(summary_table)
story.append(Spacer(1, 18))

# TREE REGISTER TABLE
story.append(Paragraph("TREE SPECIES REGISTER", styles["Heading2"]))
story.append(Spacer(1, 8))

table_data = [[
    "Tree ID", "Species", "Location", "Date Planted",
    "Planted", "Surviving", "Dead", "Survival"
]]

table_data.extend(records)

tree_table = Table(
    table_data,
    repeatRows=1,
    colWidths=[18*mm, 25*mm, 20*mm, 25*mm,
               15*mm, 17*mm, 13*mm, 20*mm]
)

tree_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), DARK_GREEN),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
    ("FONTSIZE", (0, 0), (-1, -1), 7),
    ("PADDING", (0, 0), (-1, -1), 5),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
]))

story.append(tree_table)
story.append(Spacer(1, 20))

story.append(Paragraph(
    "<b>GreenRise CBO</b><br/>"
    "People Rise. Nature Revives. Futures Thrive.",
    subtitle_style
))

pdf.build(story)

print("GREENRISE PDF REPORT GENERATED SUCCESSFULLY!")
print("File: GreenRise_Tree_Monitoring_Report.pdf")
