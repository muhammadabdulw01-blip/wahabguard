# WahabGuard
**Pharmacist-Centred Digital Decision-Support Application for Medication Interaction Checking**

**Developed by: Muhammad Abdul Wahab**

## Overview
WahabGuard is a fully functional research prototype of a rule-based clinical decision-support system for community and hospital pharmacists. It detects and prioritises drug–drug, drug–food, drug–herb and selected drug–laboratory interactions using patient-specific factors.

### Key Features (v1.2)
- **500+ medicines** with brand-name synonyms (searchable)
- Detailed **Pregnancy** (trimester-specific) and **Lactation** status
- **28 comorbidities** including AF, HF, CKD, diabetes, psychiatric, neurological, oncology, transplant, etc.
- Expanded **laboratory panel**: INR, creatinine, eGFR, K⁺, Na⁺, HbA1c, RBS, FBS, Haemoglobin, WBC, Platelets, ALT, AST, Bilirubin, Albumin, TSH, Digoxin, Lithium, Phenytoin, CRP
- **70 curated high-risk interaction rules** with class-level matching (NSAIDs, SSRIs, ACEIs, ARBs, Statins, Thiazides, Carbapenems, Iron)
- Patient-specific severity adjustment (renal impairment, age, pregnancy/lactation, lab values, comorbidities)
- Transparent mechanism, evidence level, monitoring and management recommendations
- Pharmacist acknowledgement & referral buttons (audit-ready design)
- Clear research-prototype disclaimers

### How to Run
1. Open `index.html` in any modern browser (Chrome, Firefox, Edge, Safari).
2. No installation or server required.
3. Search and select medicines, set patient factors, enter labs, then click **Check Interactions**.

### Suggested Demo Scenarios
- Warfarin + Ibuprofen + Garlic + moderate renal impairment + age 68
- Simvastatin + Grapefruit juice
- Sildenafil + Nitrates (contraindicated)
- Lithium + Ibuprofen + ACE inhibitor
- Methotrexate + Co-trimoxazole
- Pregnant patient on ACE inhibitor or statin (patient-specific upgrade)

### Technical Notes
- Single-file HTML + Tailwind CSS (CDN) + Vanilla JavaScript
- Transparent rule-based engine (no black-box AI in core)
- Designed according to the research proposal principles: rule-first, pharmacist oversight, evidence citation, version awareness

### Disclaimer
This is an **academic research prototype only**.  
It is **not** a certified medical device and must never be used for real patient care without formal validation, regulatory approval and institutional governance.  
Always verify with primary literature, national guidelines and clinical judgement.

### Developer
**Muhammad Abdul Wahab**  
Research prototype for the project:  
*Development and Validation of a Pharmacist-Centred Digital Decision-Support Application for Detection and Management of Drug–Drug, Drug–Food, Drug–Herb, and Drug–Laboratory Test Interactions*

---
WahabGuard v1.2 • 2026
