
import pandas as pd
import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="Project Timesheet Status Reporter",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Project Timesheet Status Reporter")
st.write(
    "An AI-powered application to analyze employee timesheets "
    "and generate weekly project status reports."
)

REQUIRED_COLUMNS = [
    "entry_id", "employee", "project", "task",
    "date", "hours", "budget_hours"
]


def get_groq_client():
    return Groq(api_key=st.secrets["GROQ_API_KEY"])


def validate_dataset(df):
    missing_columns = [
        col for col in REQUIRED_COLUMNS if col not in df.columns
    ]

    if missing_columns:
        return False, f"Missing columns: {missing_columns}"

    if df.empty:
        return False, "The uploaded CSV file is empty."

    return True, "Dataset is valid!"


def analyze_timesheets(df):
    project_summary = df.groupby("project").agg(
        total_hours=("hours", "sum"),
        budget_hours=("budget_hours", "first")
    ).reset_index()

    project_summary["budget_used"] = (
        project_summary["total_hours"]
        / project_summary["budget_hours"].replace(
            0, float("nan")
        )
    ) * 100

    def get_status(percentage):
        if pd.isna(percentage):
            return "Invalid Budget"
        elif percentage < 80:
            return "Green"
        elif percentage <= 100:
            return "Amber"
        else:
            return "Red"

    project_summary["status"] = (
        project_summary["budget_used"].apply(get_status)
    )

    unusual_entries = df[df["hours"] > 12]

    return project_summary, unusual_entries


def generate_ai_report(project_summary):
    client = get_groq_client()

    project_data = project_summary.to_string(index=False)

    prompt = f"""
You are an AI project status reporting assistant.

Analyze the following project information:

{project_data}

Instructions:
1. Summarize the work status of each project.
2. Explain project budget usage.
3. Use exactly the Green, Amber, Red, or Invalid Budget
   status supplied by Python.
4. Do not change or contradict Python-calculated statuses.
5. Highlight projects that need attention.
6. Suggest suitable next steps.
7. Do not rank or judge individual employees.
8. For Invalid Budget, explain that the budget must be reviewed.
9. Do not invent project progress or achievements.

Generate a professional weekly project status report.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a professional project reporting assistant."
            },
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


def generate_weekly_email(project_summary):
    client = get_groq_client()

    project_data = project_summary.to_string(index=False)

    prompt = f"""
You are a professional project manager.

Create a professional weekly project status email.

Project information:
{project_data}

Include:
1. A suitable email subject.
2. A professional greeting.
3. Summary of project progress.
4. Budget usage and project statuses.
5. Projects requiring attention.
6. Recommended next steps.
7. A professional closing.

Instructions:
- Use only the supplied project information.
- Do not change Python-calculated project statuses.
- Do not rank or judge employees.
- Explain Invalid Budget projects clearly.
- Do not invent project progress or achievements.

Generate a professional and clear weekly status email.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a professional business email writer."
            },
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


# Dataset Upload
st.subheader("📁 Upload Timesheet Dataset")

uploaded_file = st.file_uploader(
    "Choose your timesheets CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        is_valid, message = validate_dataset(df)

        if is_valid:

            st.success(message)

            # Date Validation
            st.subheader("📅 Date Validation")

            parsed_dates = pd.to_datetime(
                df["date"],
                errors="coerce"
            )

            invalid_date_rows = df[parsed_dates.isna()]

            if not invalid_date_rows.empty:

                st.error(
                    "Invalid dates detected! Please correct the date values."
                )

                st.dataframe(
                    invalid_date_rows,
                    use_container_width=True
                )

                st.warning(
                    "Please correct the invalid dates and upload the CSV again."
                )

            else:

                st.success("All dates are valid!")

                df["date"] = parsed_dates

                # Numeric Validation
                df["hours"] = pd.to_numeric(
                    df["hours"], errors="coerce"
                )

                df["budget_hours"] = pd.to_numeric(
                    df["budget_hours"], errors="coerce"
                )

                if df[["hours", "budget_hours"]].isnull().any().any():

                    st.error(
                        "Hours and budget_hours must contain valid numbers."
                    )

                else:

                    # Negative Hours Validation
                    st.subheader("⏱️ Working Hours Validation")

                    negative_hours = df[df["hours"] < 0]

                    if not negative_hours.empty:

                        st.error(
                            "Negative working hours detected! "
                            "Hours cannot be less than zero."
                        )

                        st.dataframe(
                            negative_hours,
                            use_container_width=True
                        )

                        st.warning(
                            "Please correct negative working hours "
                            "and upload the CSV again."
                        )

                    else:

                        st.success(
                            "All working hours are valid!"
                        )

                        # Duplicate Entry Detection
                        st.subheader("🔍 Duplicate Entry Detection")

                        duplicate_entries = df[
                            df["entry_id"].duplicated(keep=False)
                        ]

                        if not duplicate_entries.empty:

                            duplicate_ids = (
                                duplicate_entries["entry_id"]
                                .drop_duplicates()
                                .tolist()
                            )

                            st.warning(
                                f"Duplicate entry IDs detected: {duplicate_ids}"
                            )

                            st.dataframe(
                                duplicate_entries,
                                use_container_width=True
                            )

                        else:
                            st.success("No duplicate entry IDs found.")

                        # Dataset Preview
                        st.subheader("📋 Timesheet Data Preview")

                        st.dataframe(
                            df.head(10),
                            use_container_width=True
                        )

                        # Project Analysis
                        project_summary, unusual_entries = (
                            analyze_timesheets(df)
                        )

                        # Project Status
                        st.subheader("📊 Project Status Summary")

                        st.dataframe(
                            project_summary,
                            use_container_width=True
                        )

                        # Budget Chart
                        st.subheader("📈 Project Budget Usage")

                        chart_data = (
                            project_summary
                            .set_index("project")["budget_used"]
                        )

                        st.bar_chart(chart_data)

                        # Unusual Hours Detection
                        st.subheader("⚠️ Entries Above 12 Hours")

                        if not unusual_entries.empty:

                            st.warning(
                                "Some entries exceed 12 hours. Please review them."
                            )

                            st.dataframe(
                                unusual_entries,
                                use_container_width=True
                            )

                        else:
                            st.success(
                                "No entries above 12 hours found."
                            )

                        # AI Project Report
                        st.subheader("🤖 AI Project Status Report")

                        if st.button("Generate AI Report"):

                            try:
                                with st.spinner(
                                    "Generating AI project report..."
                                ):

                                    ai_report = generate_ai_report(
                                        project_summary
                                    )

                                st.markdown(ai_report)

                                st.download_button(
                                    label="Download AI Report",
                                    data=ai_report,
                                    file_name="weekly_project_status_report.txt",
                                    mime="text/plain"
                                )

                            except Exception as e:
                                st.error(
                                    f"AI report generation failed: {e}"
                                )

                        st.divider()

                        # Weekly Email Generator
                        st.subheader("📧 Weekly Status Email Generator")

                        st.write(
                            "Generate a professional weekly project "
                            "status email automatically using AI."
                        )

                        if st.button("Generate Weekly Status Email"):

                            try:
                                with st.spinner(
                                    "Generating weekly status email..."
                                ):

                                    weekly_email = generate_weekly_email(
                                        project_summary
                                    )

                                st.session_state["weekly_email"] = weekly_email

                            except Exception as e:
                                st.error(
                                    f"Email generation failed: {e}"
                                )

                        if "weekly_email" in st.session_state:

                            st.markdown("### 📩 Email Preview")

                            st.text_area(
                                "Generated Weekly Status Email",
                                value=st.session_state["weekly_email"],
                                height=350
                            )

                            st.download_button(
                                label="Download Weekly Status Email",
                                data=st.session_state["weekly_email"],
                                file_name="weekly_status_email.txt",
                                mime="text/plain"
                            )

        else:
            st.error(message)

    except Exception as e:
        st.error(f"Error processing CSV file: {e}")

else:
    st.info("Please upload your timesheets.csv file to begin.")
