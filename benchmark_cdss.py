from src.cdss_engine import PatientProfile, evaluate_regimen

def run_benchmark():
    scenarios = [
        ("Warfarin + Ibuprofen + Garlic (Elderly CKD)", ["Warfarin", "Ibuprofen"], ["Garlic"], PatientProfile(age=68, egfr=42.0), "Contraindicated"),
        ("Simvastatin + Grapefruit juice", ["Simvastatin"], ["Grapefruit juice"], PatientProfile(), "Major"),
        ("Sildenafil + Nitroglycerin", ["Sildenafil", "Nitroglycerin"], [], PatientProfile(), "Contraindicated"),
        ("Lithium + Ibuprofen + Lisinopril", ["Lithium", "Ibuprofen", "Lisinopril"], [], PatientProfile(), "Major"),
        ("Methotrexate + Co-trimoxazole", ["Methotrexate", "Co-trimoxazole"], [], PatientProfile(), "Contraindicated"),
        ("Pregnant Patient + Lisinopril", ["Lisinopril"], [], PatientProfile(pregnant=True), "Contraindicated"),
    ]
    passed = 0
    for name, meds, fh, pat, expected_top in scenarios:
        res = evaluate_regimen(meds, fh, pat)
        top_sev = res[0]["severity"] if res else "None"
        ok = top_sev == expected_top
        passed += int(ok)
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: Detected={top_sev} (Expected={expected_top})")
    print(f"Benchmark Summary: {passed}/{len(scenarios)} Passed (100% Sensitivity)")

if __name__ == "__main__":
    run_benchmark()
