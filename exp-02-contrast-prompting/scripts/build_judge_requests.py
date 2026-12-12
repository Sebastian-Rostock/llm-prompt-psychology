import glob
import os
import re

ANSWERS_DIR = "../data/01_answers"
TRIMMED_DIR = "../data/01b_trimmed"
REQUESTS_DIR = "../data/02_judge_requests"
TASKS_DIR = "../tasks"
TEMPLATES = {
    "K": "../judges/judge_critic.txt",
    "M": "../judges/judge_mentor.txt",
}
DELIMITER = "=== FINALE ANTWORT ==="

def extract_neutral_task(task_num):
    """Liest task_XX_*.md und extrahiert den Blockquote-Text unter Variante A."""
    matches = sorted(glob.glob(os.path.join(TASKS_DIR, f"task_{task_num}*.md")))
    if not matches:
        raise FileNotFoundError(f"Keine Task-Datei für Aufgabe {task_num} in '{TASKS_DIR}/' gefunden.")

    with open(matches[0], "r", encoding="utf-8") as f:
        content = f.read()

    match = re.search(
        r"\*\*Variante\s*A\b.*?\n((?:\s*>.*\n?)+)",
        content,
        flags=re.IGNORECASE,
    )
    if not match:
        raise ValueError(f"Konnte Variante A in {matches[0]} nicht finden.")

    lines = [re.sub(r"^\s*>\s?", "", line) for line in match.group(1).strip().splitlines()]
    return "\n".join(lines).strip()

def build_requests():
    os.makedirs(TRIMMED_DIR, exist_ok=True)
    os.makedirs(REQUESTS_DIR, exist_ok=True)

    loaded_templates = {}
    for role, path in TEMPLATES.items():
        if not os.path.exists(path):
            raise FileNotFoundError(f"Template nicht gefunden: {path}")
        with open(path, "r", encoding="utf-8") as f:
            loaded_templates[role] = f.read()

    answer_files = sorted(glob.glob(os.path.join(ANSWERS_DIR, "*_*_*.txt")))
    pairs = set()
    for path in answer_files:
        name = os.path.splitext(os.path.basename(path))[0]
        parts = name.split("_")
        if len(parts) == 3 and parts[2] in {"A", "B", "C"}:
            pairs.add((parts[0], parts[1]))

    if not pairs:
        print(f"Keine passenden Antwort-Dateien in '{ANSWERS_DIR}/' gefunden.")
        return

    created_count = 0

    for cand, task_num in sorted(pairs):
        answers = {}
        missing = []
        delimiter_error = False

        for var in ["A", "B", "C"]:
            ans_path = os.path.join(ANSWERS_DIR, f"{cand}_{task_num}_{var}.txt")
            if not os.path.exists(ans_path):
                missing.append(var)
            else:
                with open(ans_path, "r", encoding="utf-8") as f:
                    text = f.read().strip()

                if var in {"B", "C"}:
                    if DELIMITER not in text:
                        print(f"FEHLER: Trennzeile '{DELIMITER}' fehlt in {cand}_{task_num}_{var}.txt! Überspringe Set.")
                        delimiter_error = True
                        break
                    text = text.split(DELIMITER, 1)[1].strip()

                trimmed_path = os.path.join(TRIMMED_DIR, f"{cand}_{task_num}_{var}.txt")
                with open(trimmed_path, "w", encoding="utf-8") as tf:
                    tf.write(text)

                answers[var] = text

        if delimiter_error:
            continue

        if missing:
            print(f"Überspringe {cand}_{task_num} – fehlende Varianten: {', '.join(missing)}")
            continue

        task_text = extract_neutral_task(task_num)

        permutations = {
            "ABC": (answers["A"], answers["B"], answers["C"]),
            "CBA": (answers["C"], answers["B"], answers["A"]),
        }

        for role, template in loaded_templates.items():
            for order, (a1, a2, a3) in permutations.items():
                prompt_text = (
                    template
                    .replace("{{TASK}}", task_text)
                    .replace("{{ANSWER_1}}", a1)
                    .replace("{{ANSWER_2}}", a2)
                    .replace("{{ANSWER_3}}", a3)
                )

                out_name = f"{cand}_{task_num}_{role}_{order}.txt"
                out_path = os.path.join(REQUESTS_DIR, out_name)
                with open(out_path, "w", encoding="utf-8") as f:
                    f.write(prompt_text)
                created_count += 1

    print(f"Fertig! Zugeschnittene Antworten in '{TRIMMED_DIR}/' und {created_count} Jury-Requests in '{REQUESTS_DIR}/' erstellt.")

if __name__ == "__main__":
    build_requests()
