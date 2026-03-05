from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import date

class LegalMetadata(BaseModel):
    case_title: str = Field(..., description="Full name of the case, e.g., 'State of Haryana vs. Bhajan Lal'")
    decision_date: Optional[date] = Field(None, description="The date of judgment in YYYY-MM-DD format")
    court: str = "Supreme Court of India"
    jurisdiction: str = Field(..., description="e.g., Appellate, Original, Writ, or Criminal Jurisdiction")
    judges: List[str] = Field(..., description="List of names of the presiding judges")
    bench_strength: int = Field(..., description="The number of judges on the bench")
    citation: Optional[str] = Field(None, description="Official citation (e.g., 2024 INSC 123) or null")
    legal_domain: str = Field(..., description="Primary area of law, e.g., Constitutional, Criminal, Tax")
    statutes_mentioned: List[str] = Field(default_factory=list, description="Acts mentioned, e.g., 'Code of Criminal Procedure, 1973'")
    articles_mentioned: List[str] = Field(default_factory=list, description="Specific Articles of the Constitution of India")