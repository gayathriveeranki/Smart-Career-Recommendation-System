import re
import pandas as pd

def _normalise_items(items):
    return {re.sub(r"\s+", " ", item.strip().lower()) for item in items if item.strip()}

def _overlap(user_items, career_items):
    """Return the fraction of career keywords matched by the user's input."""
    if not career_items:
        return 0.0
    user_set = _normalise_items(user_items)
    career_set = _normalise_items(career_items.split(","))
    if not user_set:
        return 0.0
    # Allow partial keyword matches, e.g. "machine learning" matches "learning".
    matched = sum(
        1 for target in career_set
        if any(target in item or item in target for item in user_set)
    )
    return matched / len(career_set)

def recommend_careers(careers, skills, interests, academic_score, experience):
    results = careers.copy()
    scores = []
    reasons = []

    for _, career in results.iterrows():
        skill_score = _overlap(skills, career["required_skills"])
        interest_score = _overlap(interests, career["related_interests"])
        academic_fit = min(float(academic_score) / max(float(career["recommended_academic_score"]), 1), 1.0)

        # Weighted profile matching: skills 50%, interests 35%, academics 15%.
        total = (skill_score * 0.50 + interest_score * 0.35 + academic_fit * 0.15) * 100
        scores.append(round(total, 1))

        matched_skills = [
            s.strip() for s in career["required_skills"].split(",")
            if any(s.strip().lower() in u.lower() or u.lower() in s.strip().lower() for u in skills)
        ]
        matched_interests = [
            s.strip() for s in career["related_interests"].split(",")
            if any(s.strip().lower() in u.lower() or u.lower() in s.strip().lower() for u in interests)
        ]
        explanation = []
        if matched_skills:
            explanation.append("matching skills: " + ", ".join(matched_skills[:3]))
        if matched_interests:
            explanation.append("related interests: " + ", ".join(matched_interests[:3]))
        if academic_fit >= 0.8:
            explanation.append("academic score meets the suggested level")
        reasons.append("; ".join(explanation) if explanation else "Consider exploring the skills and interests listed for this path.")

    results["match_score"] = scores
    results["reason"] = reasons
    results = results.sort_values("match_score", ascending=False).reset_index(drop=True)
    return results
