# 🤖 AI Resume Analyzer

An AI-powered Resume Analyzer that helps users evaluate their resumes, receive personalized feedback, and improve their chances of getting shortlisted for jobs. The application analyzes uploaded resumes, compares them with job descriptions, identifies missing skills, and generates a detailed report with actionable suggestions.

---

## 🚀 Features

- 📄 Upload Resume (PDF)
- 🤖 AI-powered resume analysis
- 🎯 Job Description matching
- 📊 ATS (Applicant Tracking System) score estimation
- 💡 Personalized improvement suggestions
- 🔍 Skill gap analysis
- 📥 Download analysis report as PDF
- 🌐 Clean and responsive web interface

---

## 🛠️ Tech Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask

### AI & NLP
- Google Gemini API (or your AI model)
- PDF Text Extraction

### Libraries
- Flask
- PyPDF2 / pdfplumber
- ReportLab
- python-dotenv

---

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   └── index.html
│
├── uploads/
│
├── reports/
│
├── app.py
├── requirements.txt
├── .env
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/AI-Resume-Analyzer.git
```

### 2. Navigate to the project

```bash
cd AI-Resume-Analyzer
```

### 3. Create a virtual environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=your_api_key_here
```

### 6. Run the application

```bash
python app.py
```

The application will start at:

```
http://127.0.0.1:5000
```

---

## 📖 How It Works

1. Upload your resume in PDF format.
2. (Optional) Enter a Job Description.
3. The AI extracts resume content.
4. Skills and keywords are analyzed.
5. ATS compatibility is evaluated.
6. Improvement suggestions are generated.
7. Download the final report.

---

## 📸 Screenshots

Add screenshots here.

```
Home Page
Analysis Report
ATS Score Dashboard
```

---

## 🔮 Future Improvements

- Resume Builder
- Cover Letter Generator
- LinkedIn Profile Analysis
- Multi-language Support
- Resume Templates
- Interview Question Generator

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push the branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Vansh Chaudhary**

B.Tech CSE | Python Developer | AI Enthusiast

---

## ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.

Happy Coding! 🚀