import streamlit as st
from src.cdss_engine import DRUG_CLASSES, FOOD_HERB_ITEMS, PatientProfile, evaluate_regimen

st.set_page_config(page_title="WahabGuard • Pharmacist CDSS", page_icon="🛡️", layout="wide")
st.title("🛡️ WahabGuard — Pharmacist-Centred Clinical Decision Support System")
st.caption("Rule-Based Detection & Patient-Specific Prioritization of Drug–Drug, Drug–Food, Drug–Herb & Drug–Lab Interactions (v1.2)")
st.warning("⚠️ **Academic Research Prototype Disclaimer:** Not a certified medical device. Intended strictly for research validation and educational demonstration.")

with st.sidebar:
    st.header("1. Active Regimen & Diet/Herbs")
    meds = st.multiselect("Select Prescribed Medicines", options=sorted(DRUG_CLASSES.keys()), default=["Warfarin", "Ibuprofen"])
    food_herbs = st.multiselect("Select Food / Herbal Supplements", options=FOOD_HERB_ITEMS, default=["Garlic"])
    st.header("2. Patient Demographics & Status")
    age = st.number_input("Age (years)", min_value=1, max_value=110, value=68)
    pregnant = st.checkbox("Pregnant", value=False)
    lactating = st.checkbox("Lactating", value=False)
    comorbidities = st.multiselect("Comorbidities", options=["Atrial Fibrillation", "Heart Failure", "Chronic Kidney Disease", "Diabetes Mellitus", "Hypertension", "Bipolar Disorder"], default=["Atrial Fibrillation", "Chronic Kidney Disease"])
    st.header("3. Clinical Laboratory Panel")
    egfr = st.number_input("eGFR (mL/min/1.73m²)", min_value=5.0, max_value=140.0, value=42.0, step=2.0)
    inr = st.number_input("INR", min_value=0.8, max_value=12.0, value=2.8, step=0.1)
    potassium = st.number_input("Serum K⁺ (mmol/L)", min_value=2.5, max_value=7.5, value=4.5, step=0.1)
    alt = st.number_input("ALT (U/L)", min_value=5.0, max_value=500.0, value=28.0, step=5.0)

patient = PatientProfile(age=age, pregnant=pregnant, lactating=lactating, egfr=egfr, inr=inr, potassium=potassium, alt=alt, comorbidities=comorbidities)
alerts = evaluate_regimen(meds, food_herbs, patient)
st.subheader(f"Interaction Audit Results ({len(alerts)} Clinical Alert(s) Detected)")

if not alerts:
    st.success("✅ No high-risk interactions triggered for the selected regimen and patient parameters.")
else:
    for idx, alert in enumerate(alerts, start=1):
        sev = alert["severity"]
        badge = "🚨 CONTRAINDICATED" if sev == "Contraindicated" else ("🔴 MAJOR" if sev == "Major" else "🟠 MODERATE")
        with st.container(border=True):
            st.markdown(f"### {idx}. {badge} — `{alert['agents']}` *({alert['type']} • Rule {alert['rule_id']})*")
            for adj in alert["patient_adjustments"]:
                st.warning(f"⚡ **Patient-Specific Escalation:** {adj}")
            st.markdown(f"**Pharmacological Mechanism:** {alert['mechanism']}")
            st.markdown(f"**Clinical Management & Monitoring:** {alert['management']}")
            st.caption(f"📚 **Evidence Level:** {alert['evidence']}")
            st.checkbox(f"Pharmacist Clinical Review & Intervention Documented ({alert['rule_id']})", key=f"ack_{idx}_{alert['rule_id']}")
