# Bayesian Network for Medical Diagnosis
# Estimates disease probability based on observed symptoms
# Uses simple conditional probability tables (CPTs)
 
# P(Disease)
P_disease = {"flu": 0.10, "cold": 0.20, "healthy": 0.70}
 
# P(Symptom | Disease) — each symptom independently conditioned on disease
CPT = {
    "fever": {
        "flu":     0.90,
        "cold":    0.30,
        "healthy": 0.02,
    },
    "cough": {
        "flu":     0.70,
        "cold":    0.80,
        "healthy": 0.10,
    },
    "fatigue": {
        "flu":     0.80,
        "cold":    0.40,
        "healthy": 0.05,
    },
    "sore_throat": {
        "flu":     0.50,
        "cold":    0.70,
        "healthy": 0.03,
    },
}
 
def infer(symptoms_present, symptoms_absent=None):
    if symptoms_absent is None:
        symptoms_absent = []
    posteriors = {}
    for disease, prior in P_disease.items():
        likelihood = prior
        for s in symptoms_present:
            likelihood *= CPT[s][disease]
        for s in symptoms_absent:
            likelihood *= (1 - CPT[s][disease])
        posteriors[disease] = likelihood
 
    total = sum(posteriors.values())
    return {d: round(p / total, 4) for d, p in posteriors.items()}
 
def main():
    present = ["fever", "fatigue"]
    absent  = ["sore_throat"]
    print("Observed symptoms  :", present)
    print("Absent  symptoms   :", absent)
    result = infer(present, absent)
    print("\nDiagnosis probabilities:")
    for disease, prob in sorted(result.items(),
                                 key=lambda x: -x[1]):
        print(f"  {disease:<10}: {prob:.2%}")
 
main()
