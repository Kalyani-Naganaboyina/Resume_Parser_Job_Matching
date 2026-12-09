# Resume Parser & Job Matching System

A Python-based console application that extracts candidate information from text-based resumes using Regex and matches candidate skills with job requirements. It supports candidate and job management, skill comparison, match percentage calculation, missing skills reports, and permanent data storage using JSON files.

Built with core Python concepts: **OOP, file handling, collections, string processing, and exception handling**.

---

## Features
- **Resume parsing:** Reads a `.txt` resume and extracts name, email, mobile, skills, education, experience, and projects using Regex
- **Candidate management:** Add, view, search, update, and delete candidates
- **Job management:** Add, view, search, update, and close jobs
- **Job matching:** Find the best jobs for a candidate, or the best candidates for a job
- **Match percentage:** Shows how many of a job's required skills a candidate has
- **Missing skills report:** Shows which skills each candidate still needs for each open job
- **Persistent storage:** All data is saved to JSON files and reloaded on the next run

---

## Project Structure
```text
Resume_parser_job/
├── main.py                  # Entry point: menus and program flow
├── candidate.py             # Candidate class (data model)
├── job.py                   # Job class (data model)
├── candidate_manager.py     # CandidateManager: add / view / search / update / delete
├── job_manager.py           # JobManager: add / view / search / update / close
├── resume_parser.py         # ResumeParser: Regex-based text extraction
├── job_matcher.py           # JobMatcher: skill comparison and match score
├── file_manager.py          # FileManager: saves/loads data as JSON
├── Data/
│   ├── candidates.json      # Saved candidates
│   └── jobs.json            # Saved jobs
├── REsume/
│   ├── 74_resume.txt        # Sample resume (supported format)
│   └── Bhagya_resume.txt    # Sample resume (detailed multi-line format, see Known Limitations)
└── test_*.py                # Test scripts for each module
```

---

## How It Works

### 1. Startup
When the program starts, `FileManager` loads any saved candidates and jobs from the JSON files. If the files don't exist yet, it starts with empty lists.

### 2. Resume Parsing
Choose **Parse Resume from Text File** and enter the path to a resume. `ResumeParser` reads the file and uses Regex patterns to pull out each field:

| Field | What it looks for |
| :--- | :--- |
| **Name** | Text after `Name:` |
| **Email** | A valid email address after `Email:` |
| **Mobile** | A 10-digit number starting with 6–9 after `Mobile:` |
| **Skills** | Comma-separated list after `Skills:` |
| **Education** | Text after `Education:` |
| **Experience** | A number (years) after `Experience:` |
| **Projects** | Comma-separated list after `Projects:` |

The extracted details are shown on screen. You then enter a unique Candidate ID, and the candidate is registered and saved automatically. **Name, email, and mobile are required**; if any is missing, the candidate is not added.

### 3. Job Matching
`JobMatcher` compares a candidate's skills against a job's required skills:
1. Skills are converted to lowercase sets, so `Python` and `python` match.
2. **Matching skills** = skills the candidate has that the job needs.
3. **Missing skills** = skills the job needs that the candidate lacks.
4. **Match %** = `(matching skills / required skills) × 100`

Jobs that are **Closed**, or that require more experience than the candidate has, are skipped.

### 4. Missing Skills Report
Goes through every candidate and every open job they are eligible for, and prints the skills they are missing along with the match score.

### 5. Saving
Every add, update, or delete is written to `Data/candidates.json` or `Data/jobs.json` right away, so nothing is lost when you close the program.

---

## Getting Started

### Requirements
- Python 3.8 or higher
- No external libraries needed (only the Python standard library: `re`, `json`, `os`)

### Run the Application
```bash
git clone [https://github.com/Kalyani-Naganaboyina/Resume_Parser_Job_Matching.git](https://github.com/Kalyani-Naganaboyina/Resume_Parser_Job_Matching.git)
cd Resume_Parser_Job_Matching
python main.py
```

---

## Resume Format
Resumes must be plain `.txt` files using this format:
```text
Name: Kalyani Naganaboyina
Email: kalyani@gmail.com
Mobile: 9876543210
Skills: Python, SQL, Java, HTML, CSS
Education: B.Tech Artificial Intelligence and Machine Learning
Experience: 0
Projects: Sentiment Analysis, Autism Prediction
```

---

## Main Menu
```text
========================================
   RESUME PARSER & JOB MATCHING SYSTEM
========================================
1. Candidate Management
2. Job Management
3. Parse Resume from Text File
4. Find Matching Jobs for Candidate
5. Find Matching Candidates for Job
6. Missing Skills Report
7. Exit
```

---

## Sample Output
Finding jobs for a candidate with skills `Python, SQL, Java, HTML, CSS` and `0` years of experience:
```text
===== CANDIDATE JOB MATCHING =====

Job Title: Python Developer
Location: Hyderabad
Matching Skills: ['python', 'sql']
Missing Skills: ['django']
Match Percentage: 66.67 %
```
*(The Front End Developer job is not shown because it requires 1+ years of experience.)*

---

## Data Storage Format

### `Data/candidates.json`
```json
{
    "candidate_id": 103,
    "name": "Kalyani Naganaboyina",
    "email": "kalyani@gmail.com",
    "mobile": "9876543210",
    "skills": ["Python", "SQL", "Java", "HTML", "CSS"],
    "education": "B.Tech Artificial Intelligence and Machine Learning",
    "experience": 0,
    "projects": ["Sentiment Analysis", "Autism Prediction"]
}
```

### `Data/jobs.json`
```json
{
    "job_id": 201,
    "title": "Python Developer",
    "required_skills": ["Python", "SQL", "Django"],
    "min_experience": 0,
    "location": "Hyderabad",
    "status": "Open"
}
```

---

## Concepts Used

| Concept | Where it is used |
| :--- | :--- |
| **OOP** | `Candidate`, `Job`, and manager/parser/matcher classes |
| **Regex** | `resume_parser.py` for extracting fields from text |
| **File handling** | Reading resumes and saving/loading JSON files |
| **Collections** | Lists for records, sets for skill comparison, dictionaries for parsed data |
| **String processing** | `strip()`, `split()`, `lower()` for cleaning skills |
| **Exception handling** | Handles missing files, unreadable files, and invalid JSON |

---

## Known Limitations
The parser reads each field from a single line in the format `Field: value`. Resumes that spread a field over several lines (for example, skills grouped under bullet points or education listed as a numbered list) are only partly understood. In `Bhagya_resume.txt`, the `Skills:` line is empty and the skills sit on the lines below it, so the skills, education, and projects come out incomplete. For best results, keep each field on one line as shown in **Resume Format**. Improving multi-line parsing is listed under Future Improvements.

---

## Testing
Each module has a test script you can run directly:
```bash
python test_parser.py
python test_job_matcher.py
python test_candidate_manager.py
python test_job_manager.py
python test_file_manager.py
```

---

## Future Improvements
- Parse multi-line and bulleted resume sections
- Support PDF and DOCX resumes
- Smarter skill matching (synonyms such as `JS` and `JavaScript`)
- Rank candidates by match percentage
- Input validation for IDs and numbers
- A GUI or web interface

---

