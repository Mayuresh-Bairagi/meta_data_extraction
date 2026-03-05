import fitz

def extract_header(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    doc.close()
    return text

if __name__ == "__main__":
    pdf_path = r"C:\Users\mayur\Downloads\archive (3)\supreme_court_judgments\2016\State_Of_Jammu_And_Kashmir_And_Ors_vs_District_Bar_Association_Bandipora_on_8_December_2016_1.PDF"
    header_text = extract_header(pdf_path)
    print(header_text)