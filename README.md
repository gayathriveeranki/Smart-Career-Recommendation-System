# Smart Career Recommendation System

A beginner-friendly Python and Streamlit project that suggests career paths by comparing a user's skills, interests, and academic performance with a small career dataset.

## Features
- Collects skills, interests, academic score, and experience level.
- Calculates a transparent weighted match score.
- Shows the top career suggestions with short explanations.
- Displays a comparison chart.
- Allows recommendations to be downloaded as a CSV file.

## Technology
- Python
- Pandas
- Streamlit
- Matplotlib
- Rule-based weighted matching

## Important note
This is an educational prototype, not a validated career assessment tool. Its recommendations depend on the sample career dataset and matching rules. It does not predict job placement or guarantee career suitability.

## Run locally

1. Install Python 3.10 or later.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. (Optional) Create and activate a virtual environment.
5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Start the app:

   ```bash
   streamlit run app.py
   ```

7. Open the local URL shown in the terminal, usually `http://localhost:8501`.

## Project structure

```text
Smart-Career-Recommendation-System/
├── app.py
├── recommender.py
├── career_data.csv
├── requirements.txt
├── schema.sql
└── README.md
```

## Future improvements
- Replace the sample dataset with a larger, reviewed career dataset.
- Add user accounts and save profiles in MySQL.
- Add verified course and certification links.
- Evaluate recommendation quality with feedback from users.
- Build a separate Power BI report using exported recommendation data.
