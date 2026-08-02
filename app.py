import streamlit as st

st.set_page_config(page_title="Blood Pressure Checker", page_icon="🩺", layout="centered")

st.title("🩺 Blood Pressure Category Checker")
st.write(
    "Enter your Systole (top number) and Diastole (bottom number) readings "
    "to find out your blood pressure category."
)

col1, col2 = st.columns(2)

with col1:
    systole = st.number_input(
        "Systole reading",
        min_value=0,
        max_value=300,
        value=120,
        step=1,
        help="The top number in a blood pressure reading."
    )

with col2:
    diastole = st.number_input(
        "Diastole reading",
        min_value=0,
        max_value=300,
        value=80,
        step=1,
        help="The bottom number in a blood pressure reading."
    )

def classify_bp(systole: int, diastole: int) -> tuple[str, str]:
    """
    Returns a tuple of (category, message_type) where message_type is
    one of: 'error', 'warning', 'info', 'success'
    """
    # Comprehensive invalid input check (less than 40 or greater than 200)
    if systole < 40 or systole > 200 or diastole < 40 or diastole > 200:
        return (
            "Invalid Input: Readings should be between 40 and 200 for both Systole and Diastole.",
            "error",
        )
    # High 3 (Hypertensive Crisis - most severe, check first)
    elif systole > 180 or diastole > 120:
        return "High 3 — Hypertensive Crisis", "error"
    # High 2 (Hypertension Stage 2)
    elif systole >= 140 or diastole >= 90:
        return "High 2 — Hypertension Stage 2", "error"
    # High 1 (Hypertension Stage 1)
    elif systole >= 130 or diastole >= 81:
        return "High 1 — Hypertension Stage 1", "warning"
    # Elevated (Systolic 120-129 AND Diastolic < 80)
    elif systole >= 120 and diastole < 80:
        return "Elevated", "warning"
    # Low (Systolic < 90 OR Diastolic < 60)
    elif systole < 90 or diastole < 60:
        return "Low", "warning"
    # Normal
    elif systole < 120 and diastole < 80:
        return "Normal", "success"
    else:
        return "Unclassified Reading (Review ranges/unusual combination)", "info"


if st.button("Check my Blood Pressure", type="primary"):
    try:
        systole_int = int(systole)
        diastole_int = int(diastole)
        category, msg_type = classify_bp(systole_int, diastole_int)

        if msg_type == "error":
            st.error(category)
        elif msg_type == "warning":
            st.warning(category)
        elif msg_type == "success":
            st.success(category)
        else:
            st.info(category)

    except ValueError:
        st.error("Invalid Input: Please enter integer values.")

st.divider()
st.caption(
    "⚠️ This tool is for general informational purposes only and is not a "
    "substitute for professional medical advice. Please consult a doctor "
    "for any health concerns."
)
