
from pypdf import PdfWriter
import os


def merge_pdfs():

    print("\n====== PDF MERGER TOOL ======")

    folder = input("Enter PDF folder path: ").strip().strip('"')

    if not os.path.isdir(folder):
        print("Invalid folder path!")
        return

    pdf_files = sorted(
        file for file in os.listdir(folder)
        if file.lower().endswith(".pdf")
    )

    if len(pdf_files) < 2:
        print("At least two PDF files are required!")
        return

    writer = PdfWriter()
    merged_count = 0

    for file in pdf_files:
        path = os.path.join(folder, file)

        try:
            writer.append(path)
            merged_count += 1
            print("Added:", file)

        except Exception as error:
            print(f"Skipped {file}: {error}")

    if merged_count == 0:
        print("No valid PDF files found!")
        writer.close()
        return

    os.makedirs("output", exist_ok=True)

    output_path = os.path.join("output", "merged.pdf")

    try:
        with open(output_path, "wb") as output_file:
            writer.write(output_file)

        print("\nPDFs merged successfully!")
        print("Total PDFs:", merged_count)
        print("Saved at:", os.path.abspath(output_path))

    except Exception as error:
        print("Error saving PDF:", error)

    finally:
        writer.close()


merge_pdfs()
