# 📊 Project Timesheet Status Reporter

## 1. Project Overview

Project Timesheet Status Reporter is an AI-powered application developed using Python, Streamlit, Pandas, and Groq API.

The application analyzes employee timesheet data, calculates project budget utilization, identifies unusual working hours, and generates AI-powered project status reports and weekly status emails.

## 2. Objectives

- Automate timesheet data analysis.
- Calculate project-wise working hours.
- Monitor project budget utilization.
- Identify unusual working hours.
- Detect duplicate timesheet entries.
- Validate dates and working hours.
- Generate AI-powered project reports.
- Generate professional weekly status emails.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | User interface |
| Pandas | Dataset processing |
| Groq API | AI report generation |
| CSV | Timesheet dataset storage |
| Visual Studio Code | Development environment |

## 4. Main Features

### CSV Dataset Upload
Upload employee timesheet data in CSV format and preview the records.

### Data Validation
Checks required columns, empty datasets, invalid dates, and invalid working hours.

### Duplicate Entry Detection
Identifies repeated timesheet entry IDs.

### Project Budget Analysis
Calculates total working hours and budget utilization percentage.

### Project Status Classification

- Green: Budget usage below 80%.
- Amber: Budget usage from 80% to 100%.
- Red: Budget usage above 100%.
- Invalid Budget: Budget is zero or invalid.

### Unusual Working Hours Detection
Identifies entries exceeding 12 working hours.

### AI Project Status Report
Generates a professional project report using Groq AI.

### Weekly Status Email Generator
Creates professional weekly project status emails.

## 5. Project Structure

```text
Project-Timesheet-Status-Reporter/
│
├── app.py
├── generate_data.py
├── requirements.txt
├── README.md
├── test-log.md
├── .gitignore
├── .env.example
│
├── data/
│   └── timesheets.csv
│
├── prompts/
│   └── prompts.md
│
└── .streamlit/
    └── secrets.toml
```

## 6. Dataset Information

The application uses a CSV dataset containing these seven columns:

| Column | Description |
|---|---|
| entry_id | Unique timesheet entry ID |
| employee | Employee identifier |
| project | Project name |
| task | Work performed |
| date | Timesheet date |
| hours | Hours worked |
| budget_hours | Allocated project budget |

## 7. Installation and Execution

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project folder

```bash
cd Project-Timesheet-Status-Reporter
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Groq API Key

Create `.streamlit/secrets.toml` and add:

```toml
GROQ_API_KEY = "your_actual_groq_api_key"
```

Never upload your actual API key to GitHub.

### Step 5: Run the application

```bash
streamlit run app.py
```

## 8. Testing

The application was tested with different CSV datasets covering:

1. Normal dataset.
2. Empty dataset.
3. Missing columns.
4. Zero budget.
5. Budget exceeding 100%.
6. Working hours above 12.
7. Duplicate entry IDs.
8. Invalid dates.
9. Negative working hours.
10. Valid dataset.

Refer to `test-log.md` for test execution details and verification results.

## 9. Expected Outcome

The application provides an interactive dashboard for timesheet analysis, project budget monitoring, data validation, AI-generated reporting, and weekly email preparation.

## 10. Conclusion

Project Timesheet Status Reporter demonstrates how Generative AI and data analysis can simplify project monitoring and reporting. It combines automated data validation, budget analysis, and AI-powered communication in one application.

## 11. Future Enhancements

- MongoDB database integration.
- Employee login and authentication.
- Interactive project dashboards.
- Automated weekly report scheduling.
- PDF report generation.
- Advanced project performance analytics.