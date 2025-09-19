from ingestion import PDFIngestionpipeline
import os

if __name__ == "__main__":
    pdf_folder = "Somay_lal_cv.pdf"  # Corrected folder path
    pipeline = PDFIngestionpipeline(pdf_folder, chunk_size=300, chunk_overlap=50)
    all_chunks = pipeline.run()

    print(f"✅ Total chunks created: {len(all_chunks)}")
    if all_chunks:
        print(f"🔎 First chunk sample:\n{all_chunks[0]}")
    else:
        print("⚠️ No chunks were created.")