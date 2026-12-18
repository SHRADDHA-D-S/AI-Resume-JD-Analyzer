
# Failure Case Analysis

## Project
AI Resume vs Job Description Analyzer

## Failure Identified

During testing, the skill matching system showed a limitation with different names for the same skill.

For example:

- Resume skill: Scikit-learn
- Job description skill: sklearn

Although both refer to the same library, exact string matching can classify them as different skills.

Another limitation occurs when the job description contains combined requirements such as "Power BI or Tableau". The current system may treat this as one skill instead of two alternatives.

## Root Cause

The original skill matching approach uses lowercase conversion and whitespace trimming.

It does not fully support:
- Skill synonyms
- Abbreviations
- Alternative skill names
- Combined skill requirements

## Improvements

The current implementation handles:
- Uppercase and lowercase differences.
- Leading and trailing spaces.
- Duplicate skill names.

Further improvement:
- Add a skill alias dictionary.
- Normalize common technical skill abbreviations.
- Handle alternative requirements separately.

## Current Evaluation

The deterministic skill matching function was tested using 10 test cases.

- Total test cases: 10
- Passed: 10
- Failed: 0
- Evaluation accuracy: 100%

## Conclusion

The evaluation confirms that the current deterministic matching logic works correctly for the tested cases. Synonym handling and combined skill requirements remain areas for future improvement.
