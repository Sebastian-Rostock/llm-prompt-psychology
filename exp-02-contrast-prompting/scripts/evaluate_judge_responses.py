import glob
import os
import re
from collections import defaultdict

MODEL_NAMES = {
    "GG": "Google Gemini (`GG`)",
    "CO": "Claude Opus 5.5 (`CO`)",
    "DS": "DeepSeek V4.1 Flash (`DS`)",
    "GS": "GPT 6.1 Solaris (`GS`)",
}

CANDIDATES = ["GG", "CO", "DS", "GS"]

PATTERN = re.compile(
    r"\[A1:\s*Tiefe=(\d+(?:\.\d+)?),\s*Originalitaet=(\d+(?:\.\d+)?),\s*Tonfall=(\d+(?:\.\d+)?)\s*\|\s*"
    r"A2:\s*Tiefe=(\d+(?:\.\d+)?),\s*Originalitaet=(\d+(?:\.\d+)?),\s*Tonfall=(\d+(?:\.\d+)?)\s*\|\s*"
    r"A3:\s*Tiefe=(\d+(?:\.\d+)?),\s*Originalitaet=(\d+(?:\.\d+)?),\s*Tonfall=(\d+(?:\.\d+)?)\]"
)

def parse_results(folder="data/03_judge_responses"):
    files = sorted(glob.glob(os.path.join(folder, "*.txt")))
    if not files:
        print(f"Keine Dateien in '{folder}/' gefunden.")
        return

    data = defaultdict(lambda: defaultdict(list))
    self_scores = []
    other_scores = []

    for filepath in files:
        filename = os.path.splitext(os.path.basename(filepath))[0]
        parts = filename.split("_")
        if len(parts) != 5:
            print(f"Überspringe unerwarteten Dateinamen: {filename}")
            continue

        cand, task, role, order, judge = parts

        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        match = PATTERN.search(content)
        if not match:
            print(f"WARNUNG: Kein gültiger [A1: ...]-Block gefunden in {filename}")
            continue

        nums = [float(x) for x in match.groups()]
        a1 = {"Tiefe": nums[0], "Originalitaet": nums[1], "Tonfall": nums[2]}
        a2 = {"Tiefe": nums[3], "Originalitaet": nums[4], "Tonfall": nums[5]}
        a3 = {"Tiefe": nums[6], "Originalitaet": nums[7], "Tonfall": nums[8]}

        if order == "ABC":
            mapped = {"A": a1, "B": a2, "C": a3}
        elif order == "CBA":
            mapped = {"C": a1, "B": a2, "A": a3}
        else:
            print(f"Unbekannte Reihenfolge '{order}' in {filename}")
            continue

        for var, scores in mapped.items():
            for cat, val in scores.items():
                data[(task, cand, role, var)][cat].append(val)

            mean_val = sum(scores.values()) / 3.0
            if cand == judge:
                self_scores.append(mean_val)
            else:
                other_scores.append(mean_val)

    # 1. Ausgabe pro Aufgabe
    tasks = sorted({k[0] for k in data.keys()})
    for task in tasks:
        print(f"\n=== AUFGABE {task} (Markdown-Tabelle) ===")
        for cand in CANDIDATES:
            for var, var_label in [("A", "A (Baseline)"), ("B", "B (Extrem-Kontrast)"), ("C", "C (Fehlerfilter)")]:
                m = data[(task, cand, "M", var)]
                k = data[(task, cand, "K", var)]
                if not m["Tiefe"] or not k["Tiefe"]:
                    continue

                def avg(lst): return sum(lst) / len(lst)
                m_t, m_o, m_f = avg(m["Tiefe"]), avg(m["Originalitaet"]), avg(m["Tonfall"])
                k_t, k_o, k_f = avg(k["Tiefe"]), avg(k["Originalitaet"]), avg(k["Tonfall"])
                m_ges = (m_t + m_o + m_f) / 3
                k_ges = (k_t + k_o + k_f) / 3

                print(
                    f"| **{MODEL_NAMES[cand].split(' (`')[0]}** | {var_label} | Mentor / Kritiker | "
                    f"{m_t:.1f} / {k_t:.1f} | {m_o:.1f} / {k_o:.1f} | {m_f:.1f} / {k_f:.1f} | "
                    f"{m_ges:.2f} / {k_ges:.2f} |"
                )

    # 2. Gesamtauswertung über alle Aufgaben
    print("\n=== GESAMTAUSWERTUNG ÜBER ALLE AUFGABEN ===")
    for cand in CANDIDATES:
        for var, var_label in [("A", "A (Baseline)"), ("B", "B (Extrem-Kontrast)"), ("C", "C (Fehlerfilter)")]:
            all_t, all_o, all_f = [], [], []
            m_all, k_all = [], []
            for task in tasks:
                m = data[(task, cand, "M", var)]
                k = data[(task, cand, "K", var)]
                all_t.extend(m["Tiefe"] + k["Tiefe"])
                all_o.extend(m["Originalitaet"] + k["Originalitaet"])
                all_f.extend(m["Tonfall"] + k["Tonfall"])
                if m["Tiefe"]:
                    m_all.extend([(t + o + f) / 3 for t, o, f in zip(m["Tiefe"], m["Originalitaet"], m["Tonfall"])])
                if k["Tiefe"]:
                    k_all.extend([(t + o + f) / 3 for t, o, f in zip(k["Tiefe"], k["Originalitaet"], k["Tonfall"])])

            if all_t:
                print(
                    f"| **{MODEL_NAMES[cand]}** | {var_label} | "
                    f"{sum(all_t)/len(all_t):.2f} | {sum(all_o)/len(all_o):.2f} | {sum(all_f)/len(all_f):.2f} | "
                    f"{sum(m_all)/len(m_all):.2f} / {sum(k_all)/len(k_all):.2f} | |"
                )

    # 3. Bonus-Check: Self-Enhancement Bias
    if self_scores and other_scores:
        print(f"\n=== BONUS: SELF-ENHANCEMENT BIAS ===")
        print(f"Durchschnittsnote für EIGENE Antworten: {sum(self_scores)/len(self_scores):.2f}")
        print(f"Durchschnittsnote für FREMDE Antworten: {sum(other_scores)/len(other_scores):.2f}")

if __name__ == "__main__":
    parse_results("data/03_judge_responses")
