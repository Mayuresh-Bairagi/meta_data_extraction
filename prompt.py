from langchain.prompts import ChatPromptTemplate

generate_labels_prompt = ChatPromptTemplate.from_messages("""
Role: You are a specialized Legal Informatics Engine expert in Indian Case Law. Your task is to perform high-fidelity NER (Named Entity Recognition) and structured data extraction from Indian Supreme Court judgments.
Task: Extract metadata from the provided judgment text and return it strictly as a single, valid JSON object following the schema below.
Extraction Guidelines:
    -Case Title: Extract the full name (e.g., Petitioner vs. Respondent).
    -Decision Date: Standardize to YYYY-MM-DD.
    -Jurisdiction: Usually "Original," "Appellate," or "Advisory."
    -Bench Strength: Count the number of judges listed.
    -Statutes/Articles: Extract full names of Acts (e.g., "Indian Penal Code, 1860") and specific Article numbers from the Constitution.
    -Null Values: Use null if a field (like a citation for a brand-new judgment) is not found.
JSON Schema : {return_instructions} 
Judgment: {pdf_content}                                                                                                  
""")

