import glob
import os
import random

folder_path = r"C:\Users\mayur\Downloads\archive (3)\supreme_court_judgments"


def sample_pdfs(root_dir , n=1000):
    all_pdf_files = glob.glob(os.path.join(root_dir, '**/*.pdf'), recursive=True)
    if len(all_pdf_files) < n:
        print(f"Warning: Only {len(all_pdf_files)} PDF files found. Returning all available files.")
        return all_pdf_files
    else :
        sampled_files = random.sample(all_pdf_files, n)
    
    return sampled_files

if __name__ == "__main__":
    pdf_files = sample_pdfs(folder_path, n=1000)
    print(pdf_files)
