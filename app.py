
import streamlit as st
import json
import os

FILE = "requests.json"

st.set_page_config(
    page_title="AttendEase",
    page_icon="📚",
    layout="wide"
)

def load_requests():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)

def save_requests(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

st.title("📚 AttendEase")
st.subheader("Digital Club Attendance Approval System")
st.divider()

panel = st.sidebar.selectbox(
    "Choose Your Panel",
    ["Student Panel", "Club Incharge Panel",
     "HOD Panel", "Mentor Panel"]
)

requests = load_requests()

if panel == "Student Panel":
    st.header("🎓 Student Panel")

    with st.form("student_form"):
        name = st.text_input("Student Name")
        enrollment = st.text_input("Enrollment Number")
        branch = st.text_input("Branch")
        semester = st.text_input("Semester")
        section = st.text_input("Section")
        club = st.text_input("Club Name")
        event = st.text_input("Event Name")
        event_date = st.date_input("Event Date")
        class_missed = st.text_input("Class Missed")

        submitted = st.form_submit_button("Submit Request")

        if submitted:
            if not all([name, enrollment, branch, semester,
                        section, club, event, class_missed]):
                st.error("Please fill all fields.")
            else:
                data = {
                    "request_id": "AT" + str(len(requests)+1).zfill(3),
                    "name": name,
                    "enrollment": enrollment,
                    "branch": branch,
                    "semester": semester,
                    "section": section,
                    "club": club,
                    "event": event,
                    "event_date": str(event_date),
                    "class_missed": class_missed,
                    "status": "SUBMITTED"
                }

                requests.append(data)
                save_requests(requests)
                st.success("Request submitted successfully!")
                st.write("Request ID:", data["request_id"])

    st.divider()
    st.subheader("Track Your Request")

    enrollment_search = st.text_input("Enter Enrollment Number")

    if st.button("Track"):
        found = [
            r for r in requests
            if r["enrollment"] == enrollment_search
        ]

        if found:
            for r in found:
                st.info(
                    f'{r["request_id"]} — {r["status"]}'
                )
        else:
            st.warning("No request found.")

elif panel == "Club Incharge Panel":
    st.header("🏢 Club Incharge Panel")
    pending = [r for r in requests if r["status"] == "SUBMITTED"]

    if not pending:
        st.info("No pending requests.")

    for r in pending:
        with st.container(border=True):
            st.write(f'**{r["name"]}** | {r["request_id"]}')
            st.write(f'Event: {r["event"]}')
            st.write(f'Class missed: {r["class_missed"]}')

            c1, c2 = st.columns(2)

            if c1.button("Approve", key="club_a_"+r["request_id"]):
                r["status"] = "ACCEPTED"
                save_requests(requests)
                st.rerun()

            if c2.button("Reject", key="club_r_"+r["request_id"]):
                r["status"] = "REJECTED"
                save_requests(requests)
                st.rerun()

elif panel == "HOD Panel":
    st.header("👨‍💼 HOD Panel")
    pending = [r for r in requests if r["status"] == "ACCEPTED"]

    if not pending:
        st.info("No pending requests.")

    for r in pending:
        with st.container(border=True):
            st.write(f'**{r["name"]}** | {r["request_id"]}')
            st.write(f'Event: {r["event"]}')

            c1, c2 = st.columns(2)

            if c1.button("Approve", key="hod_a_"+r["request_id"]):
                r["status"] = "HOD_APPROVED"
                save_requests(requests)
                st.rerun()

            if c2.button("Reject", key="hod_r_"+r["request_id"]):
                r["status"] = "HOD_REJECTED"
                save_requests(requests)
                st.rerun()

elif panel == "Mentor Panel":
    st.header("👩‍🏫 Mentor Panel")
    pending = [r for r in requests if r["status"] == "HOD_APPROVED"]

    if not pending:
        st.info("No pending requests.")

    for r in pending:
        with st.container(border=True):
            st.write(f'**{r["name"]}** | {r["request_id"]}')
            st.write(f'Class missed: {r["class_missed"]}')

            if st.button("Mark Completed", key="mentor_"+r["request_id"]):
                r["status"] = "COMPLETED"
                save_requests(requests)
                st.success("Request completed!")
                st.rerun()

st.divider()
st.caption("AttendEase | Digital Club Attendance Approval System")
