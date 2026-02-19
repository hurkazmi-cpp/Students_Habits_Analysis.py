# Student Habits & Academic Performance Analysis

## 📌 Project Objective
This project investigates how various lifestyle habits—such as sleep, diet, social media usage, and part-time jobs—correlate with academic performance (`exam_score`). Using Python and the Pandas library, the goal is to identify key drivers of success and provide actionable recommendations for students to improve their grades.

## 📊 Dataset
The analysis is based on `Students_habits.csv`, which includes data points on:
* **Academic Metrics:** Exam scores and study hours.
* **Lifestyle Habits:** Sleep hours, social media usage, and diet quality.
* **Demographics/Background:** Gender and parental education level.
* **Extracurriculars:** Part-time job status and participation in activities.

## 🛠️ Data Processing & Cleaning
To ensure accurate results, the following steps were taken:
1. **Handling Missing Values:** Filled missing parental education data with "Unknown" and removed rows missing the target variable (`exam_score`).
2. **Data Consistency:** Capped unrealistic values (e.g., ensuring hours per day did not exceed 24).
3. **Encoding:** Converted categorical data (Gender, Job Status, Diet Quality) into numerical formats for correlation analysis.

## 📈 Key Insights
Based on the data analysis, the following trends were identified:
* **Strongest Success Factors:** `study_hours` and `mental_health_rating` show a strong positive correlation with higher exam scores.
* **Primary Distractions:** `social_media_hours` and `netflix_hours` exhibit a significant negative correlation with performance.
* **Work-Life Balance:** Students without part-time jobs averaged scores around **70**, while those with jobs averaged closer to **65**, regardless of gender.

## 💡 Recommendations
1. **Limit Screen Time:** Reducing social media and entertainment usage can directly improve focus and academic outcomes.
2. **Prioritize Wellbeing:** Students should focus on mental health and consistent study routines over taking on intensive part-time work during the semester.

## 🚀 How to Run
1. Ensure you have Python installed.
2. Install the required library:
   ```bash
   pip install pandas
