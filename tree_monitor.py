
import openpyxl

print("GREENRISE CBO")
print("TREE MONITORING SYSTEM")
print("------------------------------")

# Open the Excel workbook
workbook = openpyxl.load_workbook(
    "GreenRise_Tree_Monitoring.xlsx",
    data_only=True
)

sheet = workbook["Tree Register"]

# Read tree records from Excel
total_planted = 0
total_surviving = 0

for row in range(4, sheet.max_row + 1):
    planted = sheet.cell(row=row, column=5).value
    surviving = sheet.cell(row=row, column=6).value

    if planted is not None and surviving is not None:
        total_planted += planted
        total_surviving += surviving

# Calculate monitoring results
total_dead = total_planted - total_surviving

if total_planted > 0:
    survival_rate = (total_surviving / total_planted) * 100
else:
    survival_rate = 0

# Prepare report
report = f"""
GREENRISE CBO
TREE MONITORING REPORT
================================

Project: Sensi Ward Tree Growing Initiative

Total trees planted: {total_planted}
Total trees surviving: {total_surviving}
Total trees dead: {total_dead}
Overall survival rate: {survival_rate:.2f}%

================================
Generated automatically from Excel
GreenRise Tree Monitoring System
"""

print(report)

# Save report
with open("tree_report.txt", "w") as file:
    file.write(report)

print("Report successfully generated!")
