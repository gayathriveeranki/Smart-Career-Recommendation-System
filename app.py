import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from recommender import recommend_careers

st.set_page_config(page_title="Smart Career Recommendation System", page_icon="🎯", layout="wide")

st.title("🎯 Smart Career Recommendation System")
st.write("Explore career paths based on your skills, interests, and academic performance.")

careers = pd.read_csv("career_data.csv")

with st.sidebar:
    st.header("Your profile")
    name = st.text_input("Your name (optional)")
    skills_text = st.text_area(
        "Your skills (comma-separated)",
        placeholder="Python, SQL, Communication"
    )
    interests_text = st.text_area(
        "Your interests (comma-separated)",
        placeholder="Data analysis, Artificial intelligence"
    )
    academic_score = st.slider("Academic performance (%)", 0, 100, 75)
    experience = st.selectbox("Experience level", ["Beginner", "Intermediate", "Advanced"])
    submit = st.button("Recommend careers", type="primary", use_container_width=True)

st.info("Tip: Enter at least one skill and one interest to get more relevant recommendations.")

if submit:
    skills = [item.strip() for item in skills_text.split(",") if item.strip()]
    interests = [item.strip() for item in interests_text.split(",") if item.strip()]

    if not skills or not interests:
        st.warning("Please enter at least one skill and one interest.")
    else:
        results = recommend_careers(
            careers=careers,
            skills=skills,
            interests=interests,
            academic_score=academic_score,
            experience=experience
        )

        st.subheader(f"Recommended career paths{', ' + name if name else ''}")
        st.caption("These are learning and exploration suggestions, not guarantees of employment or admission.")

        top = results.head(5)
        cols = st.columns(3)
        for i, (_, row) in enumerate(top.iterrows()):
            with cols[i % 3]:
                st.metric(row["career"], f'{row["match_score"]:.0f}% match')
                st.write("**Why it may fit:**")
                st.write(row["reason"])
                st.write("**Suggested next step:**")
                st.write(row["next_step"])

        st.subheader("Match score comparison")
        chart_data = top.set_index("career")["match_score"]
        st.bar_chart(chart_data, y_label="Match score (%)")

        with st.expander("View all recommendations"):
            display = results[["career", "match_score", "required_skills", "related_interests", "reason"]].copy()
            display["match_score"] = display["match_score"].map(lambda x: f"{x:.1f}%")
            st.dataframe(display, use_container_width=True, hide_index=True)

        st.download_button(
            "Download recommendations as CSV",
            data=results.to_csv(index=False).encode("utf-8"),
            file_name="career_recommendations.csv",
            mime="text/csv"
        )
else:
    st.subheader("How it works")
    st.markdown("""
    1. Enter your current skills and interests.
    2. Select your academic performance and experience level.
    3. The recommendation engine compares your profile with career profiles.
    4. Review match scores, explanations, and suggested next steps.
    """)
    st.subheader("Career areas included")
    st.write(", ".join(careers["career"].tolist()))
