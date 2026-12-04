\# GreenRise Tree Monitoring System



\*\*Developed by:\*\* GreenRise CBO  

\*\*Project area:\*\* Sensi Ward, Kitutu Chache North, Kisii County, Kenya



\## 1. About the Project



The GreenRise Tree Monitoring System is a simple digital tool designed to support the recording, monitoring and reporting of tree-growing activities.



It combines Python, Microsoft Excel and automated PDF reporting to help track tree planting progress, survival rates and tree losses.



\## 2. Key Features



\- Records tree species, planting locations and planting dates.

\- Tracks the number of trees planted and surviving.

\- Calculates dead trees and survival percentages.

\- Summarises monitoring information in an Excel dashboard.

\- Uses Python to process Excel records.

\- Generates a PDF monitoring report automatically.



\## 3. Technologies Used



\- \*\*Python\*\* – data processing and report generation.

\- \*\*Microsoft Excel\*\* – tree register and dashboard.

\- \*\*OpenPyXL\*\* – reading Excel workbook data.

\- \*\*ReportLab\*\* – generating PDF reports.

\- \*\*Git and GitHub\*\* – version control and project hosting.



\## 4. Project Files



| File | Description |

|---|---|

| `tree\_monitor.py` | Processes tree monitoring records. |

| `generate\_pdf\_report.py` | Generates the PDF monitoring report. |

| `GreenRise\_Tree\_Monitoring.xlsx` | Tree register and monitoring dashboard. |

| `tree\_report.txt` | Text-based monitoring summary. |

| `GreenRise\_Tree\_Monitoring\_Report.pdf` | Generated PDF report. |



\## 5. Installation



Install Python, then install the required libraries:



```bash

python -m pip install openpyxl reportlab

```



\## 6. How to Run



Open a terminal in the project folder.



Run the monitoring program:



```bash

python tree\_monitor.py

```



Generate the PDF report:



```bash

python generate\_pdf\_report.py

```



The programs use the Excel workbook in the project folder.



\## 7. Important Data Note



The initial workbook contains demonstration data for testing the monitoring system. These figures are not verified field records from GreenRise CBO tree-growing activities. Replace them with actual field data before using the outputs as official project reports.



\## 8. Project Purpose



This system supports GreenRise CBO's commitment to environmental sustainability, community participation and evidence-based tree-growing initiatives in Sensi Ward.



\*\*People Rise. Nature Revives. Futures Thrive.\*\*



\*GreenRise CBO\*



