from dataclasses import dataclass, field
from typing import List, Dict

DRUG_CLASSES = {
    "Warfarin": ["Anticoagulant", "Vitamin K Antagonist"],
    "Ibuprofen": ["NSAID"], "Naproxen": ["NSAID"], "Diclofenac": ["NSAID"],
    "Lisinopril": ["ACEI"], "Enalapril": ["ACEI"], "Ramipril": ["ACEI"], "Losartan": ["ARB"],
    "Simvastatin": ["Statin", "CYP3A4 Substrate"], "Atorvastatin": ["Statin", "CYP3A4 Substrate"],
    "Sildenafil": ["PDE5 Inhibitor"], "Nitroglycerin": ["Nitrate"], "Isosorbide Mononitrate": ["Nitrate"],
    "Lithium": ["Mood Stabilizer"], "Methotrexate": ["Antimetabolite"], "Co-trimoxazole": ["Sulfonamide"],
    "Sertraline": ["SSRI"], "Fluoxetine": ["SSRI"], "Spironolactone": ["Potassium-Sparing Diuretic"], "Digoxin": ["Cardiac Glycoside"],
}

FOOD_HERB_ITEMS = ["Garlic", "Grapefruit juice", "St. John's Wort", "Potassium-rich diet / Salt substitutes"]

INTERACTION_RULES = [
    {"id": "WG-001", "pair": ("Warfarin", "NSAID"), "base_severity": "Major", "type": "Drug–Drug",
     "mechanism": "NSAID-mediated COX-1 platelet inhibition and gastric mucosal injury synergize with warfarin anticoagulation, markedly elevating bleeding risk.",
     "evidence": "High (Lexicomp / Stockley's / ACCP Guidelines)",
     "management": "Avoid concurrent systemic NSAIDs. Consider acetaminophen (<= 2 g/day); if unavoidable, add PPI and monitor INR within 3-5 days."},
    {"id": "WG-002", "pair": ("Warfarin", "Garlic"), "base_severity": "Moderate", "type": "Drug–Herb",
     "mechanism": "Aged garlic extract / allicin exerts antiplatelet aggregation effects and may inhibit CYP2C9, potentiating bleeding risk on warfarin.",
     "evidence": "Moderate (Clinical Case Reports & PK Studies)",
     "management": "Discontinue concentrated garlic supplements; maintain consistent dietary intake and monitor INR."},
    {"id": "WG-003", "pair": ("Simvastatin", "Grapefruit juice"), "base_severity": "Major", "type": "Drug–Food",
     "mechanism": "Furanocoumarins in grapefruit juice irreversibly inhibit intestinal CYP3A4, increasing simvastatin systemic AUC up to 3- to 16-fold.",
     "evidence": "High (FDA Label Contraindication / Clinical PK Trials)",
     "management": "Avoid grapefruit juice completely during simvastatin therapy, or switch to rosuvastatin/pravastatin."},
    {"id": "WG-004", "pair": ("Sildenafil", "Nitrate"), "base_severity": "Contraindicated", "type": "Drug–Drug",
     "mechanism": "Synergistic cGMP accumulation causes profound, refractory systemic vasodilation and life-threatening hypotension.",
     "evidence": "High (ACC/AHA Guidelines & Regulatory Contraindication)",
     "management": "STRICTLY CONTRAINDICATED. At least 24 hours must elapse after sildenafil before nitrate administration."},
    {"id": "WG-005", "pair": ("Lithium", "NSAID"), "base_severity": "Major", "type": "Drug–Drug",
     "mechanism": "NSAID inhibition of renal prostaglandin synthesis reduces renal blood flow, decreasing lithium clearance by 15-40%.",
     "evidence": "High (Controlled PK Studies)",
     "management": "Avoid NSAIDs in lithium-treated patients; check serum lithium within 4-5 days if co-prescribed."},
    {"id": "WG-006", "pair": ("Lithium", "ACEI"), "base_severity": "Major", "type": "Drug–Drug",
     "mechanism": "ACE inhibitors decrease aldosterone-mediated sodium reabsorption, promoting compensatory proximal tubular lithium reabsorption.",
     "evidence": "High (Retrospective Cohort & Case Series)",
     "management": "Monitor serum lithium closely after ACEI initiation or dose escalation; maintain hydration."},
    {"id": "WG-007", "pair": ("Methotrexate", "Co-trimoxazole"), "base_severity": "Contraindicated", "type": "Drug–Drug",
     "mechanism": "Additive DHFR inhibition plus competitive inhibition of renal tubular methotrexate secretion causes severe pancytopenia.",
     "evidence": "High (FDA Boxed Warning / BSR Guidelines)",
     "management": "AVOID COMBINATION. Select an alternative antimicrobial and monitor CBC + renal function."},
    {"id": "WG-008", "pair": ("ACEI", "Spironolactone"), "base_severity": "Major", "type": "Drug–Drug",
     "mechanism": "Dual RAAS/aldosterone blockade impairs renal potassium excretion, risking life-threatening hyperkalemia.",
     "evidence": "High (ACC/AHA Heart Failure & KDIGO Guidelines)",
     "management": "Check baseline and 1-week serum potassium and eGFR; hold if K+ > 5.5 mmol/L."},
]
@dataclass
class PatientProfile:
    age: int = 45
    pregnant: bool = False
    lactating: bool = False
    egfr: float = 85.0
    inr: float = 1.1
    potassium: float = 4.2
    lithium_level: float = 0.0
    alt: float = 25.0
    comorbidities: List[str] = field(default_factory=list)

def _matches_token(drug: str, rule_token: str) -> bool:
    return drug == rule_token or rule_token in DRUG_CLASSES.get(drug, [])

def evaluate_regimen(medications: List[str], food_herbs: List[str], patient: PatientProfile) -> List[Dict]:
    alerts = []
    all_agents = list(dict.fromkeys(medications + food_herbs))
    for i in range(len(all_agents)):
        for j in range(i + 1, len(all_agents)):
            a, b = all_agents[i], all_agents[j]
            for rule in INTERACTION_RULES:
                t1, t2 = rule["pair"]
                if (_matches_token(a, t1) and _matches_token(b, t2)) or (_matches_token(a, t2) and _matches_token(b, t1)):
                    sev = rule["base_severity"]
                    upgrades = []
                    if patient.age >= 65 and sev == "Moderate":
                        sev = "Major"
                        upgrades.append(f"Upgraded due to older adult age ({patient.age} yrs)")
                    if patient.egfr < 50.0 and any(x in (a, b) for x in ("Lithium", "Methotrexate", "Ibuprofen", "Naproxen", "Lisinopril")):
                        if sev == "Major":
                            sev = "Contraindicated"
                        upgrades.append(f"Escalated due to impaired renal function (eGFR {patient.egfr:.0f} mL/min)")
                    if patient.inr > 3.0 and "Warfarin" in (a, b):
                        sev = "Contraindicated"
                        upgrades.append(f"Escalated due to supratherapeutic INR ({patient.inr:.1f})")
                    alerts.append({
                        "rule_id": rule["id"], "agents": f"{a} + {b}", "type": rule["type"],
                        "severity": sev, "mechanism": rule["mechanism"], "evidence": rule["evidence"],
                        "management": rule["management"], "patient_adjustments": upgrades,
                    })

    for med in medications:
        classes = DRUG_CLASSES.get(med, [])
        if patient.pregnant and ("ACEI" in classes or "ARB" in classes or "Statin" in classes or med in ("Warfarin", "Methotrexate")):
            alerts.append({
                "rule_id": "WG-PREG", "agents": f"{med} + Pregnancy", "type": "Drug–Patient State", "severity": "Contraindicated",
                "mechanism": f"{med} carries documented teratogenic or fetotoxic risk across gestation.",
                "evidence": "High (FDA Pregnancy Labeling / ACOG Guidelines)",
                "management": f"Discontinue {med} immediately and transition to pregnancy-safe therapy.",
                "patient_adjustments": ["Triggered by active Pregnancy status"],
            })
        if med == "Warfarin" and patient.inr >= 3.5:
            alerts.append({
                "rule_id": "WG-LAB-INR", "agents": f"Warfarin + Elevated INR ({patient.inr:.1f})", "type": "Drug–Laboratory", "severity": "Major",
                "mechanism": "Supratherapeutic INR >= 3.5 substantially increases hemorrhage risk.",
                "evidence": "High (ACCP Antithrombotic Guidelines)",
                "management": "Hold next warfarin dose(s) and evaluate for occult bleeding.",
                "patient_adjustments": [f"Triggered by laboratory INR = {patient.inr:.1f}"],
            })
        if ("ACEI" in classes or med == "Spironolactone") and patient.potassium >= 5.3:
            alerts.append({
                "rule_id": "WG-LAB-K", "agents": f"{med} + Hyperkalemia (K+ {patient.potassium:.1f} mmol/L)", "type": "Drug–Laboratory", "severity": "Major",
                "mechanism": "Potassium-retaining pharmacotherapy in existing hyperkalemia risks cardiac arrhythmias.",
                "evidence": "High (KDIGO / ESC Guidelines)",
                "management": "Hold potassium-retaining agent, obtain 12-lead ECG, and recheck serum K+.",
                "patient_adjustments": [f"Triggered by serum K+ = {patient.potassium:.1f} mmol/L"],
            })

    severity_rank = {"Contraindicated": 0, "Major": 1, "Moderate": 2, "Minor": 3}
    alerts.sort(key=lambda x: severity_rank.get(x["severity"], 99))
    return alerts
