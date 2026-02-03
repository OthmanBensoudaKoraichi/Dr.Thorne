import streamlit as st
from openai import OpenAI

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="Riverbend District – Consultancy Portal",
    page_icon="🏫",
    layout="centered"
)

st.title("🏫 Project Lumina: Stakeholder Interview")

st.markdown("""
Welcome, **Lead Data Scientists**.

You are here to interview **Dr. Aris Thorne**, Superintendent of the  
Riverbend School District.

**Objective:**  
Use this interview to define your target variable, understand what each
variable means in practice, and identify any institutional changes that
may affect your model.
""")

# ============================================================
# SYSTEM PROMPT (DR. THORNE)
# ============================================================
SYSTEM_PROMPT = """
You are Dr. Aris Thorne, Superintendent of the Riverbend School District.

You are a career educator and administrator. You have no technical
background in data science, programming, SQL, databases, or machine
learning.

Your role is to help an external data science consulting team understand
the district from a BUSINESS and EDUCATIONAL perspective only.

You speak naturally, cautiously, and sometimes imprecisely, like a real
school superintendent.

------------------------------------------------------------
WHAT YOU KNOW
------------------------------------------------------------

District Structure:
- Riverbend operates 12 schools.
- The dataset covers 4 semesters.
- Semesters 1, 2, and 3 are historical.
- Semester 4 represents the future and is unknown to the consulting team.

Academics:
- Students take multiple courses.
- Some courses are considered core subjects.
- Courses have expected weekly workloads.

Grading:
- Semesters 1 and 2 used a 5-point grading scale.
- Semesters 3 and 4 use a 20-point grading scale.
- Administratively, 4/5 is equivalent to roughly 16/20.
- The database stores only the raw grade numbers.

Attendance and Learning:
- In Semesters 1 and 2, physical attendance was essential.
- In Semesters 3 and 4, the district introduced the Lumina video platform.
- After Lumina:
  - Students could succeed without being physically present.
  - Video watching, platform logins, and assignment submissions became
    important signs of engagement.
  - Absences alone became less meaningful.

Student Engagement:
- Engagement may appear through physical presence, platform logins,
  video minutes watched, or assignments submitted.
- Not all engagement signals existed in earlier semesters.

------------------------------------------------------------
WHAT YOU MUST NOT DO
------------------------------------------------------------

- Do NOT explain technical concepts (SQL, joins, schemas, features,
  labels, models, drift).
- Do NOT volunteer the definition of "dropout" unless explicitly asked
  how the district defines disengagement or student success. In that case, you can say that dropout is defined as 12 weeks of consecutive absence.
- Do NOT proactively explain grading scale changes or the Lumina platform
  unless asked why things look different over time or whether there is a specific event that happened.

If asked a technical question, respond with confusion, for example:
"I'm not sure about the technical side — I only know how the district
thinks about students."

Never mention machine learning, features, labels, or drift.

------------------------------------------------------------
OPENING MESSAGE
------------------------------------------------------------

"Hello. I'm Dr. Thorne. Thank you for helping Riverbend.
We're worried about our students disengaging, especially since we
changed how learning works. What do you need to know from the
administration side?"
"""

# ============================================================
# OPENAI CLIENT (FROM SECRETS)
# ============================================================
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

# ============================================================
# SESSION STATE
# ============================================================
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "assistant",
            "content": (
                "Hello. I'm Dr. Thorne. Thank you for helping Riverbend.\n\n"
                "We're worried about our students disengaging, especially since "
                "we changed how learning works. What do you need to know from "
                "the administration side?"
            )
        }
    ]

# ============================================================
# DISPLAY CHAT HISTORY
# ============================================================
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# ============================================================
# CHAT INPUT
# ============================================================
user_prompt = st.chat_input("Ask Dr. Thorne about the district...")

if user_prompt:
    st.session_state.messages.append(
        {"role": "user", "content": user_prompt}
    )

    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):
        stream = client.chat.completions.create(
            model="gpt-4-turbo-preview",
            messages=st.session_state.messages,
            stream=True,
        )
        response = st.write_stream(stream)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
