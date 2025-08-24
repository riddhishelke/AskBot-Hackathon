from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def create_pdf(filename):
    c = canvas.Canvas(filename, pagesize=letter)
    c.setFont("Helvetica", 12)

    text = """
    Hackathon Project Demo
    ----------------------

    This is a sample PDF document to test our LangChain ingestion pipeline.

    We are building an AI-powered tool that can read documents, split them into chunks,
    create embeddings, and store them in a vector database.

    Later, we will use this database to answer questions about the content of documents.
    """

    # Write the text into the PDF
    for i, line in enumerate(text.strip().split("\n")):
        c.drawString(72, 720 - (15 * i), line)

    c.save()
    print(f"PDF '{filename}' created successfully!")

if __name__ == "__main__":
    create_pdf("sample_document.pdf")
