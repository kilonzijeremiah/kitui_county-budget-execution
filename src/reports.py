
import io
import pandas as pd

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet


def generate_excel_report(df):
    """Generate an Excel budget forecast report."""

    output = io.BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(
            writer,
            sheet_name="Budget Forecast",
            index=False
        )

    output.seek(0)

    return output


def generate_pdf_report(df):
    """Generate a PDF budget forecast report."""

    output = io.BytesIO()

    document = SimpleDocTemplate(
        output,
        pagesize=landscape(A4)
    )

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "KITUI COUNTY",
            styles["Title"]
        )
    )

    elements.append(
        Paragraph(
            "Quarterly Budget Execution Forecast Report",
            styles["Heading2"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            f"Number of departments: {df['department'].nunique()}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 15))

    report_data = [
        [
            "Department",
            "Financial Year",
            "Quarter",
            "Predicted Execution (%)"
        ]
    ]

    for _, row in df.iterrows():
        report_data.append([
            str(row["department"]),
            str(row["financial_year_start"]),
            f"Q{row['quarter_number']}",
            f"{row['predicted_execution_rate_pct']:.2f}%"
        ])

    table = Table(
        report_data,
        repeatRows=1
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("PADDING", (0, 0), (-1, -1), 8),
        ])
    )

    elements.append(table)

    document.build(elements)

    output.seek(0)

    return output
