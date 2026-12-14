# Job Description Skill-Tag Check

## Check used
I reviewed all 50 job descriptions against the supplied list of 54 skills. A tag is correct when the skill is clearly mentioned in the description and is in the approved skill list. A tag is wrong when it is not in the list or the description does not support it. A required skill is missed when it is clearly asked for in the description but is not present in the model tags.

I counted skills described as required, used every day, or needed as part of the role. I treated phrases such as “plus”, “bonus” and “nice to have” as optional. Optional skills can be correct tags if the model includes them, but leaving them out is not counted as a miss. I accepted clear naming variations such as Excel = Microsoft Excel, Node = Node.js, JS = JavaScript, ML = Machine Learning, Postgres = PostgreSQL, and Financial Modeling = Financial Modelling. I did not guess broad or related skills.

## Results
- Reviewed: **50 of 50 job descriptions**.
- Model tags checked: **200**.
- Correct tags: **172 of 200 (86.0% tag precision)**.
- Wrong tags: **28 of 200**.
- Required skills found in descriptions: **179**.
- Required skills missed: **25 of 179**.
- Required-skill coverage: **86.0% (154 of 179)**.

Precision tells us how many model tags were supported. Coverage tells us how many required skills the model picked up. They measure different things.

## Three ways it fails
1. **Tags outside the approved skill list:** the model adds general qualities instead of skills. Examples: JD001 (Teamwork), JD003 (Leadership), JD008 (Time Management).
2. **A listed skill is added without evidence in the description:** examples: JD007 (Kubernetes), JD018 (Blockchain), JD041 (Machine Learning).
3. **A required skill is missed:** examples: JD002 (React), JD010 (Interviewing and HR Operations), JD043 (REST APIs and PostgreSQL).

## First fix
I would first restrict the model's output to the approved skill list and make it check the description for evidence before adding a tag. I would also keep required and optional skills separate. I would test the change on the same 50 descriptions, compare precision and required-skill coverage with these baseline numbers, and manually review any remaining errors. The fix is useful only if wrong tags go down without increasing missed required skills.

## Tool-use note
AI assistance was used to help organise the checking code, structure the labels and improve the wording. The supplied CSV files were used for the assessment. The matching rules and outputs should be reviewed before submission.
