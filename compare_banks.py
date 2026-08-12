from main import analyze_pitch, print_analysis, recall_context

DIRECTOR = "Meera Iyer"
PITCH = "Osric Bellweather returns from death to train a new apprentice."

BANKS = ["fifth-age-universe", "demo-empty-universe"]

for bank_id in BANKS:
    print(f"\n########## BANK: {bank_id} ##########")
    pitch_facts, director_facts = recall_context(bank_id, PITCH, DIRECTOR)
    try:
        analysis = analyze_pitch(DIRECTOR, PITCH, pitch_facts, director_facts)
    except RuntimeError as e:
        print(f"Analysis failed: {e}")
        continue
    print_analysis(analysis)
