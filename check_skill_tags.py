import pandas as pd
import re

# Read the two files
jobs = pd.read_csv("job-descriptions-tagged.csv").fillna("")
skills = pd.read_csv("skill-list.csv")["skill"].tolist()

# Some tags use short names or a different spelling.
aliases = {
    "excel": "Microsoft Excel",
    "node": "Node.js",
    "js": "JavaScript",
    "ml": "Machine Learning",
    "financial modeling": "Financial Modelling",
    "postgres": "PostgreSQL",
    "api": "REST APIs",
    "social media": "Social Media Marketing"
}

def clean_tag(tag):
    tag = tag.strip()
    if tag.lower() in aliases:
        return aliases[tag.lower()]
    for skill in skills:
        if tag.lower() == skill.lower():
            return skill
    return None

def get_skills(description):
    found = []
    # Look for the skill names from the approved list.
    for skill in sorted(skills, key=len, reverse=True):
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"
        for match in re.finditer(pattern, description, re.I):
            found.append((match.start(), match.end(), skill))

    # Also accept a few clear short forms used in the descriptions.
    short_forms = {
        "Microsoft Excel": r"(?<!\w)Excel(?!\w)",
        "Node.js": r"(?<!\w)Node(?!\w)",
        "JavaScript": r"(?<!\w)JS(?!\w)",
        "Machine Learning": r"(?<!\w)ML(?!\w)",
        "Financial Modelling": r"(?<!\w)Financial Modeling(?!\w)",
        "PostgreSQL": r"(?<!\w)Postgres(?!\w)",
        "Social Media Marketing": r"(?<!\w)Social Media(?!\w)"
    }

    for skill, pattern in short_forms.items():
        for match in re.finditer(pattern, description, re.I):
            found.append((match.start(), match.end(), skill))

    # Do not count "Research" separately inside "User Research".
    final_found = []
    for item in found:
        start, end, skill = item
        part_of_longer_name = False
        for other_start, other_end, other_skill in found:
            if (other_start <= start and other_end >= end
                    and other_end - other_start > end - start):
                part_of_longer_name = True
        if not part_of_longer_name:
            final_found.append(item)

    result = {}
    for start, end, skill in sorted(final_found):
        left = description.rfind(".", 0, start) + 1
        right = description.find(".", end)
        if right == -1:
            right = len(description)
        sentence = description[left:right].lower()

        if "plus" in sentence or "bonus" in sentence or "nice to have" in sentence:
            kind = "Optional"
        else:
            kind = "Required"

        result[skill] = kind

    return result

results = []

for _, row in jobs.iterrows():
    expected = get_skills(row["description"])
    model_tags = [tag.strip() for tag in row["model_tags"].split(";") if tag.strip()]

    correct = []
    wrong = []
    missing = []

    for tag in model_tags:
        cleaned = clean_tag(tag)
        if cleaned is not None and cleaned in expected:
            correct.append(tag)
        else:
            wrong.append(tag)

    for skill, kind in expected.items():
        if kind == "Required":
            found_in_tags = any(clean_tag(tag) == skill for tag in model_tags)
            if not found_in_tags:
                missing.append(skill)

    results.append({
        "jd_id": row["jd_id"],
        "correct_tags": "; ".join(correct),
        "wrong_tags": "; ".join(wrong),
        "missing_required_skills": "; ".join(missing)
    })

labels = pd.DataFrame(results)
labels.to_csv("job_skill_labels.csv", index=False)

print("Descriptions checked:", len(jobs))
print("Correct tags:", sum(len(x.split("; ")) for x in labels["correct_tags"] if x))
print("Wrong tags:", sum(len(x.split("; ")) for x in labels["wrong_tags"] if x))
print("Labels saved to job_skill_labels.csv")
