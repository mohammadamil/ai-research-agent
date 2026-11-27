
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from xml.sax.saxutils import escape
import os
import re


def clean_filename(name):

    name = str(name).lower()

    name = re.sub(
        r'[^a-zA-Z0-9 ]',
        '',
        name
    )

    name = name.replace(" ", "_")

    return name[:80] or "AI_Report"


def create_pdf(data, topic="AI_Report"):

    folder = "reports"

    os.makedirs(
        folder,
        exist_ok=True
    )

    filename = clean_filename(topic)

    pdf_path = os.path.join(
        folder,
        f"{filename}.pdf"
    )

    doc = SimpleDocTemplate(
        pdf_path,
        rightMargin=45,
        leftMargin=45,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    styles["BodyText"].leading = 15
    styles["BodyText"].spaceAfter = 8

    content = []

    # Report title
    title = Paragraph(
        escape(f"AI Research Report: {topic}"),
        styles["Title"]
    )

    content.append(title)
    content.append(Spacer(1, 20))

    # Convert report data to safe PDF paragraphs
    if not isinstance(data, str):
        data = str(data)

    for line in data.split("\n"):

        line = line.strip()

        if not line:
            content.append(Spacer(1, 8))
            continue

        # Escape special HTML/XML characters
        safe_line = escape(line)

        # Basic heading formatting
        if line.startswith("#"):
            heading_text = escape(line.lstrip("#").strip())

            content.append(
                Paragraph(
                    heading_text,
                    styles["Heading2"]
                )
            )

        elif line.startswith(("- ", "* ", "• ")):
            bullet_text = escape(line[2:].strip())

            content.append(
                Paragraph(
                    "&#8226; " + bullet_text,
                    styles["BodyText"]
                )
            )

        elif line.startswith("##"):
            content.append(
                Paragraph(
                    safe_line,
                    styles["Heading2"]
                )
            )

        else:
            content.append(
                Paragraph(
                    safe_line,
                    styles["BodyText"]
                )
            )

    # Generate PDF
    doc.build(content)

    print("PDF generated:", pdf_path)

    return pdf_path
