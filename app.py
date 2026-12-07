import streamlit as st
import pandas as pd
from datetime import date
from database import init_db, add_job, get_jobs, update_status, delete_job
from eligibility import check_eligibility

st.set_page_config(page_title="Smart Job Notification Tracker", page_icon="🎯", layout="wide")
init_db()

st.title("🎯 Smart Job Notification Tracker")
st.caption("Save job notifications, check basic eligibility, and track your applications.")

with st.sidebar:
    st.header("Add a job notification")
    with st.form("add_job_form", clear_on_submit=True):
        company = st.text_input("Company name *")
        role = st.text_input("Job role *")
        qualification = st.selectbox("Minimum qualification", ["Any", "10th", "12th", "Diploma", "B.Tech", "Degree", "Postgraduate"])
        location = st.text_input("Location", placeholder="e.g. Hyderabad / Remote")
        min_cgpa = st.number_input("Minimum CGPA (0 = not specified)", min_value=0.0, max_value=10.0, step=0.1)
        min_percentage = st.number_input("Minimum 12th percentage (0 = not specified)", min_value=0.0, max_value=100.0, step=1.0)
        deadline = st.date_input("Last date", value=date.today())
        link = st.text_input("Official application link")
        notes = st.text_area("Notes")
        submitted = st.form_submit_button("Save notification", use_container_width=True)
        if submitted:
            if not company.strip() or not role.strip():
                st.error("Please enter both company and job role.")
            else:
                add_job(company.strip(), role.strip(), qualification, location.strip(),
                        float(min_cgpa), float(min_percentage), deadline.isoformat(),
                        link.strip(), notes.strip())
                st.success("Job notification saved.")
                st.rerun()

jobs = get_jobs()
df = pd.DataFrame(jobs)

if df.empty:
    st.info("No jobs saved yet. Add your first notification using the form in the sidebar.")
else:
    c1, c2, c3 = st.columns(3)
    c1.metric("Total notifications", len(df))
    c2.metric("Applications submitted", int((df["status"] == "Applied").sum()))
    c3.metric("Not applied yet", int((df["status"] == "Not Applied").sum()))

    st.subheader("Find job notifications")
    f1, f2, f3 = st.columns(3)
    company_filter = f1.text_input("Search company or role")
    location_filter = f2.text_input("Filter by location")
    status_filter = f3.selectbox("Application status", ["All", "Not Applied", "Applied", "Interview", "Rejected", "Selected"])

    filtered = df.copy()
    if company_filter:
        mask = (filtered["company"].str.contains(company_filter, case=False, na=False) |
                filtered["role"].str.contains(company_filter, case=False, na=False))
        filtered = filtered[mask]
    if location_filter:
        filtered = filtered[filtered["location"].str.contains(location_filter, case=False, na=False)]
    if status_filter != "All":
        filtered = filtered[filtered["status"] == status_filter]

    st.dataframe(
        filtered[["company", "role", "qualification", "location", "deadline", "status", "link"]],
        use_container_width=True, hide_index=True,
        column_config={"link": st.column_config.LinkColumn("Application link")}
    )

    st.subheader("Basic eligibility checker")
    st.caption("This is a simple comparison against the requirements you entered, not an official hiring decision.")
    with st.form("eligibility_form"):
        a, b, c = st.columns(3)
        user_qualification = a.selectbox("Your qualification", ["10th", "12th", "Diploma", "B.Tech", "Degree", "Postgraduate"])
        user_cgpa = b.number_input("Your CGPA", min_value=0.0, max_value=10.0, value=7.7, step=0.1)
        user_percentage = c.number_input("Your 12th percentage", min_value=0.0, max_value=100.0, value=82.0, step=1.0)
        check = st.form_submit_button("Check eligibility")
    if check:
        results = []
        for job in filtered.to_dict("records"):
            result = check_eligibility(user_qualification, user_cgpa, user_percentage, job)
            results.append({"Company": job["company"], "Role": job["role"], "Result": result})
        if results:
            st.dataframe(pd.DataFrame(results), use_container_width=True, hide_index=True)
        else:
            st.warning("No jobs match the current filters.")

    st.subheader("Update application status")
    job_options = {f'{j["id"]} — {j["company"]} / {j["role"]}': j["id"] for j in jobs}
    with st.form("status_form"):
        selected_label = st.selectbox("Choose a job", list(job_options))
        new_status = st.selectbox("New status", ["Not Applied", "Applied", "Interview", "Rejected", "Selected"])
        update = st.form_submit_button("Update status")
    if update:
        update_status(job_options[selected_label], new_status)
        st.success("Application status updated.")
        st.rerun()

    with st.expander("Delete a notification"):
        delete_label = st.selectbox("Select notification to delete", list(job_options), key="delete_job")
        if st.button("Delete selected notification"):
            delete_job(job_options[delete_label])
            st.success("Notification deleted.")
            st.rerun()

st.divider()
st.caption("Note: This version stores notifications entered by the user. It does not automatically scrape job websites.")
