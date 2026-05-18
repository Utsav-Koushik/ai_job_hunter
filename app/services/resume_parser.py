import PyPDF2
from docx import Document


class ResumeParser:
    @staticmethod
    def parse_pdf(file_path: str) -> str:
        """Extract text from PDF resume."""
        text = ""
        try:
            with open(file_path, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text += page.extract_text() or ""
        except Exception as e:
            print(f"Error parsing PDF: {e}")
        return text

    @staticmethod
    def parse_docx(file_path: str) -> str:
        """Extract text from DOCX resume."""
        text = ""
        try:
            doc = Document(file_path)
            for para in doc.paragraphs:
                text += para.text + "\n"
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        text += cell.text + " "
        except Exception as e:
            print(f"Error parsing DOCX: {e}")
        return text

    @staticmethod
    def parse_resume(file_path: str) -> str:
        """Parse resume based on file type."""
        if file_path.lower().endswith('.pdf'):
            return ResumeParser.parse_pdf(file_path)
        elif file_path.lower().endswith(('.docx', '.doc')):
            return ResumeParser.parse_docx(file_path)
        return ""

    @staticmethod
    def extract_resume_sections(resume_text: str) -> dict:
        """Extract key sections from resume."""
        sections = {
            "contact": "",
            "summary": "",
            "experience": "",
            "education": "",
            "skills": "",
            "projects": "",
            "certifications": ""
        }

        lines = resume_text.split('\n')
        current_section = None

        for line in lines:
            lower_line = line.lower()
            if any(keyword in lower_line for keyword in ['contact', 'personal info']):
                current_section = "contact"
            elif any(keyword in lower_line for keyword in ['summary', 'objective', 'profile']):
                current_section = "summary"
            elif any(keyword in lower_line for keyword in ['experience', 'work history']):
                current_section = "experience"
            elif any(keyword in lower_line for keyword in ['education', 'academic']):
                current_section = "education"
            elif any(keyword in lower_line for keyword in ['skills', 'technical']):
                current_section = "skills"
            elif any(keyword in lower_line for keyword in ['projects', 'portfolio']):
                current_section = "projects"
            elif any(keyword in lower_line for keyword in ['certification', 'awards']):
                current_section = "certifications"

            if current_section:
                sections[current_section] += line + "\n"

        return sections
