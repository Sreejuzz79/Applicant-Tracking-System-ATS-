# AI-Powered ATS Resume Scanner

A lightweight, domain-independent Applicant Tracking System (ATS) that analyzes resumes against job descriptions to provide actionable insights for improving candidate-job alignment. The application identifies missing keywords, calculates ATS compatibility scores, extracts required skills, generates tailored resume bullet points, and supports OCR for scanned documents.

**Technology Stack:** Streamlit, spaCy, scikit-learn, pdfminer, python-docx, Tesseract OCR

---

## Overview

This application serves as a comprehensive resume optimization tool designed to help job seekers understand how their resumes perform against modern ATS platforms. By analyzing the semantic relationship between resume content and job descriptions, it provides concrete recommendations for improving visibility in automated screening processes.

### Key Capabilities

**Intelligent Keyword Extraction**  
The system employs advanced natural language processing techniques to identify relevant skills and qualifications from job descriptions. Using spaCy NLP pipelines, frequency analysis, noun chunk extraction, and noise filtering algorithms, the tool automatically recognizes domain-specific terminology without relying on predefined skill databases. This approach ensures compatibility across diverse industries including technology, engineering, finance, healthcare, and business operations.

**ATS Compatibility Scoring**  
Resume-job description alignment is quantified using TF-IDF vectorization and cosine similarity metrics, mirroring the evaluation methods employed by enterprise ATS platforms such as Workday, Taleo, and Greenhouse. This scoring mechanism provides users with a realistic assessment of their resume's performance in automated screening systems.

**Skills Gap Analysis**  
The application identifies qualifications present in the job description but absent from the resume, enabling targeted optimization efforts. This feature helps candidates understand which keywords and competencies should be incorporated to improve their application strength.

**Resume Enhancement Suggestions**  
Detected skill gaps are automatically transformed into professionally formatted bullet points that can be directly integrated into resume documents. These suggestions maintain recruiter-friendly language and formatting conventions.

**Multi-Format Document Processing**  
The system supports comprehensive document parsing including digital PDFs, Microsoft Word documents (DOCX), scanned PDFs, and image files (PNG/JPEG). Optical character recognition capabilities ensure accessibility for photographed or scanned resume submissions.

**Intuitive User Interface**  
Built on Streamlit, the application provides a clean, modern interface that simplifies the analysis workflow. Users can obtain comprehensive insights through a streamlined process requiring only job description input and resume upload.

---

## Project Structure

```
ats/
│
├── app.py                    # Main application interface
├── requirements.txt          # Python dependencies
│
├── src/
│   ├── extractor.py         # Document text extraction (PDF/DOCX/OCR)
│   ├── parser.py            # Job description skill extraction and filtering
│   ├── matcher.py           # TF-IDF scoring and skill gap analysis
│   └── suggester.py         # Resume bullet point generation
│
└── assets/                   # Optional media resources
```

---

## Installation

### Environment Setup

Creating a virtual environment is recommended to maintain dependency isolation:

```bash
python -m venv venv
venv\Scripts\activate    # Windows
source venv/bin/activate # macOS/Linux
```

### Dependency Installation

Install required packages using pip:

```bash
pip install -r requirements.txt
```

### Language Model Download

Download the spaCy English language model:

```bash
python -m spacy download en_core_web_sm
```

### Requirements File

```
streamlit
spacy
scikit-learn
pdfminer.six
python-docx
pytesseract
Pillow
```

---

## Usage

Launch the application using Streamlit:

```bash
streamlit run app.py
```

The application will start a local server and provide a URL (typically `http://localhost:8501`) that can be accessed through any web browser.

---

## Technical Architecture

### Processing Pipeline

The application implements a multi-stage analysis pipeline that processes resume and job description documents through the following phases:

**Text Extraction Phase**  
Document content is extracted using format-appropriate parsing libraries. PDF files are processed through pdfminer.six, Word documents through python-docx, and image-based documents through Tesseract OCR. This modular approach ensures robust handling of diverse document formats.

**Skill Identification Phase**  
Job description text undergoes natural language processing to identify relevant skills and qualifications. The system employs noun phrase extraction, frequency analysis, and contextual filtering to distinguish meaningful technical terms from common business language.

**Similarity Computation Phase**  
Resume and job description texts are converted into TF-IDF vector representations and compared using cosine similarity metrics. This mathematical approach quantifies the semantic alignment between the two documents, producing a normalized compatibility score.

**Gap Analysis Phase**  
Extracted job description skills are cross-referenced against resume content to identify missing qualifications. This comparative analysis highlights specific keywords and competencies that would strengthen the application.

**Suggestion Generation Phase**  
Identified skill gaps are transformed into professionally formatted bullet points using template-based generation. The output maintains industry-standard resume writing conventions while incorporating the missing keywords naturally.

### Domain Independence

The system's architecture is intentionally domain-agnostic, learning required qualifications directly from each job description rather than relying on predefined skill taxonomies. This design enables effective analysis across diverse professional fields including software development, artificial intelligence and machine learning, civil and mechanical engineering, electrical engineering, financial services, human resources, marketing and communications, and architectural design.

---

## Use Cases and Applications

This tool serves multiple constituencies within the job search ecosystem. Individual job seekers can leverage it to optimize their resumes for specific opportunities, understanding how their qualifications align with employer requirements. Career counselors and resume writing services can use it to provide data-driven feedback to clients. Recruitment professionals can employ it to understand how their job descriptions will be interpreted by automated systems. Academic career centers can integrate it into student professional development programs.

---

## Future Enhancement Opportunities

The current implementation provides a solid foundation that could be extended with additional capabilities such as industry-specific skill databases for enhanced extraction accuracy, machine learning models trained on successful application patterns, integration with job board APIs for automated job description retrieval, comparative analysis across multiple job descriptions simultaneously, historical tracking of resume optimization efforts over time, and deployment as a web service with user authentication and data persistence.

---

## Technical Considerations

**Storage APIs:**  
The current implementation operates entirely in-memory without persistent storage. Browser storage APIs (localStorage, sessionStorage) are not utilized in the Streamlit environment.

**External Dependencies:**  
The application relies on Tesseract OCR for image-based document processing, which must be installed separately on the host system. Installation instructions vary by operating system and should be referenced from the official Tesseract documentation.

---

## Project Purpose

This project was developed to address a common challenge in modern job seeking: understanding and optimizing for automated resume screening systems. By simulating real-world ATS behavior and providing actionable feedback, the tool helps candidates present their qualifications more effectively. From a technical perspective, it demonstrates practical applications of natural language processing, information retrieval, and user interface design within the Python ecosystem.

---

## Author

**Sreejesh M S**  
Python Developer | AI Enthusiast | BCA Student

Specializing in natural language processing, resume optimization, machine learning, and practical software tool development.

**GitHub:** [https://github.com/Sreejuzz](https://github.com/Sreejuzz)  
**LinkedIn:** [https://www.linkedin.com/in/sreejesh-m-s-b37837b0/](https://www.linkedin.com/in/sreejesh-m-s-b37837b0/)

---

## Contributing

Contributions are welcome. Please submit issues and pull requests through the GitHub repository. For significant changes, please open an issue first to discuss the proposed modifications.

---

## License

This project is available for use under standard open-source licensing terms. Please refer to the LICENSE file in the repository for specific details.

---

*If you find this project valuable, please consider starring the repository on GitHub to support continued development.*