import streamlit as st

st.set_page_config(
    page_title="Diabetes Risk Screening System",
    page_icon="🩺",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: #081725;
    color: #F2F7FA;
}
h1, h2, h3 {
    color: #42E6C2 !important;
}
div[data-testid="stForm"] {
    background: #102B40;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #268BD2;
}
.stButton button, .stFormSubmitButton button {
    background: #42E6C2;
    color: #081725;
    font-weight: bold;
    border-radius: 8px;
    width: 100%;
}
div[data-testid="stMetric"] {
    background: #102B40;
    padding: 15px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

MEMBERS = [
    "1. OMAJAJAH AUSTIN EDESIRI - ENG2413083",
    "2. OMONDIAGBE GODSENT OSAZUWA - ENG2413088",
    "3. ONYESOMAZUN FIDEL EBUBECHUKWU - ENG2413106",
    "4. OSAGIE MAXWELL - ENG2413109",
    "5. SUCCESS FAVOUR - ENG2413136",
    "6. SUNDAY DESTINY - ENG2413139",
    "7. ZAKKA MUSA AWERINA - ENG2413162",
    "8. ADE IYOBOSA DESTINY - ENG2412811",
    "9. AIDOYEN DESIRE - ENG2415573",
    "10. AMOS DESMOND OGECHUKWU - ENG2412834",
    "11. AMORORE MIRACLE IGHOYOTA - ENG2412835"
]

st.markdown("## UNIVERSITY OF DELTA, AGBOR")
st.caption("FACULTY OF ENGINEERING | ELECTRICAL ENGINEERING")
st.divider()

st.title("🩺 DIABETES MELLITUS")
st.subheader("Risk Screening & Assessment System")
st.write(
    "An educational system demonstrating the assessment "
    "of selected factors associated with Type 2 diabetes risk."
)

with st.expander("PROJECT TEAM – GROUP C"):
    for member in MEMBERS:
        st.write(member)

st.divider()
st.markdown("### 01 — Patient Information")

with st.form("diabetes_assessment"):
    name = st.text_input("Patient's full name")
    age = st.number_input("Age", min_value=1, max_value=120, value=25)
    gender = st.selectbox(
        "Gender", ["Male", "Female", "Prefer not to say"]
    )

    col1, col2 = st.columns(2)
    with col1:
        weight = st.number_input(
            "Weight (kg)", min_value=1.0,
            max_value=300.0, value=65.0
        )
    with col2:
        height = st.number_input(
            "Height (metres)", min_value=0.5,
            max_value=2.5, value=1.70
        )

    st.markdown("### 02 — Health Risk Factors")
    family = st.checkbox("Family history of diabetes")
    hypertension = st.checkbox("History of high blood pressure")
    inactivity = st.checkbox("Little or no physical activity")
    previous_glucose = st.checkbox(
        "Previously informed of high blood glucose"
    )

    gestational = False
    if gender == "Female":
        gestational = st.checkbox(
            "History of diabetes during pregnancy"
        )

    submitted = st.form_submit_button("ANALYSE SCREENING FACTORS")

if submitted:
    if not name.strip():
        st.error("Please enter the patient's name.")
    else:
        bmi = weight / (height ** 2)
        score = 0
        factors = []

        if age >= 45:
            score += 1
            factors.append("Age 45 years or above")
        if bmi >= 30:
            score += 2
            factors.append("BMI of 30 or above")
        elif bmi >= 25:
            score += 1
            factors.append("BMI between 25 and 29.9")
        if family:
            score += 2
            factors.append("Family history of diabetes")
        if hypertension:
            score += 1
            factors.append("High blood pressure")
        if inactivity:
            score += 1
            factors.append("Physical inactivity")
        if previous_glucose:
            score += 3
            factors.append("Previous high blood glucose")
        if gestational:
            score += 2
            factors.append("History of gestational diabetes")

        st.session_state["result"] = {
            "name": name.strip(),
            "age": age,
            "gender": gender,
            "bmi": bmi,
            "score": score,
            "factors": factors
        }

if "result" in st.session_state:
    result = st.session_state["result"]
    st.divider()
    st.markdown("## 03 — Screening Report")
    st.success("Assessment completed.")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Patient", result["name"])
    with col2:
        st.metric("BMI", f'{result["bmi"]:.1f}')

    st.metric("Illustrative Risk Points", result["score"])

    if result["score"] <= 2:
        level = "LOWER SCREENING SCORE"
        advice = (
            "Maintain healthy lifestyle habits and attend "
            "routine health checks."
        )
    elif result["score"] <= 5:
        level = "MODERATE SCREENING SCORE"
        advice = (
            "Consider discussing diabetes screening with "
            "a qualified healthcare professional."
        )
    else:
        level = "HIGHER SCREENING SCORE"
        advice = (
            "Arrange a medical assessment with a qualified "
            "healthcare professional."
        )

    st.subheader(level)
    st.write("### Identified factors")
    if result["factors"]:
        for factor in result["factors"]:
            st.write("•", factor)
    else:
        st.write("No additional risk factors were selected.")

    st.info(advice)
    st.warning(
        "IMPORTANT: This is an educational prototype using "
        "illustrative scoring rules. It is not a clinically "
        "validated predictive model and cannot diagnose diabetes. "
        "Diagnosis requires appropriate laboratory tests and "
        "clinical assessment."
    )

    if st.button("START NEW ASSESSMENT"):
        del st.session_state["result"]
        st.rerun()

st.divider()
st.caption(
    "GROUP C | UNIVERSITY OF DELTA, AGBOR | "
    "ELECTRICAL ENGINEERING PROJECT"
)
