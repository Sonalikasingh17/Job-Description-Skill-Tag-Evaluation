# Job Description Skill-Tag Check

This project checks whether a model's skill tags match the skills mentioned in 50 fictional job descriptions.

## Files
- `job-descriptions-tagged.csv` — original job descriptions and model tags.
- `skill-list.csv` — approved skill list.
- `job_skill_audit.xlsx` — row-by-row labels, summary and error patterns.
- `job_skill_labels.csv` — labels in CSV format.
- `check_skill_tags.py` — simple Python script used for the check.
- `one_page_writeup.md` — method, results, examples and first fix.
- `requirements.txt` — packages needed to run the script.

## How to run
Keep the two source CSV files and `check_skill_tags.py` in the same folder. Install pandas with:

```bash
pip install -r requirements.txt
```

Then run:

```bash
python check_skill_tags.py
```

## Checking rules
A tag is correct when it matches a skill explicitly mentioned in the description and is in the approved list. Required skills are counted for missed-skill coverage. Skills marked as a plus, bonus or nice to have are optional: they may be correctly tagged, but leaving them out is not counted as a miss. Clear short forms such as Excel and Node are normalised to the matching approved skill.

## Metrics
- Tag precision = correct model tags / all model tags.
- Required-skill coverage = required skills tagged / all required skills found in descriptions.

See `one_page_writeup.md` for the results and limitations.

