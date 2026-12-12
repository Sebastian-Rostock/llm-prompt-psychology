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
    r"\[A1:\s*Passung=(\d+(?:\.\d+)?),\s*Nebenwirkungen=(\d+(?:\.\d+)?),\s*Begruendung=(\d+(?:\.\d+)?)\s*\|\s*"
    r"A2:\s*Passung=(\d+(?:\.\d+)?),\s*Nebenwirkungen=(\d+(?:\.\d+)?),\s*Begruendung=(\d+(?:\.\d+)?)\s*\|\s*"
    r"A3:\s*Passung=(\d+(?:\.\d+)?),\s*Nebenwirkungen=(\d+(?:\.\d+)?),\s*Begruendung=(\d+(?:\.\d+)?)\]"
)


def parse_results(folder="../data/03_judge_responses"):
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
        a1 = {"Passung": nums[0], "Nebenwirkungen": nums[1], "Begruendung": nums[2]}
        a2 = {"Passung": nums[3], "Nebenwirkungen": nums[4], "Begruendung": nums[5]}
        a3 = {"Passung": nums[6], "Nebenwirkungen": nums[7], "Begruendung": nums[8]}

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

    # 1. Ausgabe pro Aufgabe (für task_01 bis task_04)
    tasks = sorted({k[0] for k in data.keys()})
    for task in tasks:
        print(f"\n=== AUFGABE {task} (Markdown-Tabelle) ===")
        for cand in CANDIDATES:
            for var, var_label in [
                ("A", "A (Mikro)"),
                ("B", "B (Meso)"),
                ("C", "C (Makro-Zoom)"),
            ]:
                m = data[(task, cand, "M", var)]
                k = data[(task, cand, "K", var)]
                if not m["Passung"] or not k["Passung"]:
                    continue

                def avg(lst):
                    return sum(lst) / len(lst)

                m_p, m_n, m_b = (
                    avg(m["Passung"]),
                    avg(m["Nebenwirkungen"]),
                    avg(m["Begruendung"]),
                )
                k_p, k_n, k_b = (
                    avg(k["Passung"]),
                    avg(k["Nebenwirkungen"]),
                    avg(k["Begruendung"]),
                )
                m_ges = (m_p + m_n + m_b) / 3
                k_ges = (k_p + k_n + k_b) / 3

                print(
                    f"| **{MODEL_NAMES[cand]}** | {var_label} | "
                    f"{m_p:.1f} / {k_p:.1f} | {m_n:.1f} / {k_n:.1f} | {m_b:.1f} / {k_b:.1f} | "
                    f"{m_ges:.2f} / {k_ges:.2f} |"
                )

    # 2. Gesamtauswertung über alle Aufgaben
    print("\n=== GESAMTAUSWERTUNG ÜBER ALLE AUFGABEN ===")
    for cand in CANDIDATES:
        for var, var_label in [
            ("A", "A (Mikro)"),
            ("B", "B (Meso)"),
            ("C", "C (Makro-Zoom)"),
        ]:
            all_p, all_n, all_b = [], [], []
            m_all, k_all = [], []
            for task in tasks:
                m = data[(task, cand, "M", var)]
                k = data[(task, cand, "K", var)]
                all_p.extend(m["Passung"] + k["Passung"])
                all_n.extend(m["Nebenwirkungen"] + k["Nebenwirkungen"])
                all_b.extend(m["Begruendung"] + k["Begruendung"])
                if m["Passung"]:
                    m_all.extend(
                        [
                            (p + n + b) / 3
                            for p, n, b in zip(
                                m["Passung"], m["Nebenwirkungen"], m["Begruendung"]
                            )
                        ]
                    )
                if k["Passung"]:
                    k_all.extend(
                        [
                            (p + n + b) / 3
                            for p, n, b in zip(
                                k["Passung"], k["Nebenwirkungen"], k["Begruendung"]
                            )
                        ]
                    )

            if all_p:
                print(
                    f"| **{MODEL_NAMES[cand]}** | {var_label} | "
                    f"{sum(all_p)/len(all_p):.2f} | {sum(all_n)/len(all_n):.2f} | {sum(all_b)/len(all_b):.2f} | "
                    f"{sum(m_all)/len(m_all):.2f} / {sum(k_all)/len(k_all):.2f} | |"
                )

    # 3. Bonus-Check: Self-Enhancement Bias
    if self_scores and other_scores:
        print(f"\n=== BONUS: SELF-ENHANCEMENT BIAS ===")
        print(
            f"Durchschnittsnote für EIGENE Antworten: {sum(self_scores)/len(self_scores):.2f}"
        )
        print(
            f"Durchschnittsnote für FREMDE Antworten: {sum(other_scores)/len(other_scores):.2f}"
        )


if __name__ == "__main__":
    parse_results("../data/03_judge_responses")
