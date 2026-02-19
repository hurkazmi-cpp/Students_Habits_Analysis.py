# Importing pandas
import pandas as pd

# Loading data into the dataframe
data = pd.read_csv("Students_habits.csv")

# Checking for missing values
print(" --- Missing Values --- ")
missingVal = data.isna().sum()
print(f"Missing values per column:\n{missingVal}\n")

# Checking for duplicates
print(" --- Duplicates --- ")
duplicates = data.duplicated().sum()
print(f"Duplicate count: {duplicates}\n")

# Checking for data types
print(" --- Data Types --- ")
print(data.info())
print()

# Summarizing stats
print(" --- Summary Stats --- ")
print(data.describe())
print()

# Handling missing values
data['parental_education_level'] = data['parental_education_level'].fillna('Unknown')
data.dropna(subset=['exam_score'], inplace=True)

# Fixing inconsistencies
data = data[data['social_media_hours'] <= 24]
data = data[data['study_hours_per_day'] <= 24]
data = data[data['exam_score'] <= 100]

# Encoding categorical variables
data['part_time_job'] = data['part_time_job'].replace({'Yes' : 1, 'No' : 0})
data['extracurricular_participation'] = data['extracurricular_participation'].replace({'Yes' : 1, 'No' : 0})
data['diet_quality'] = data['diet_quality'].replace({'Poor' : 0, 'Fair' : 1, 'Good' : 2})
data['gender'] = data['gender'].replace({'Male' : 0, 'Female' : 1, 'Other' : 2})
data['parental_education_level'] = data['parental_education_level'].replace({'High School' : 0, 'Bachelor' : 1, 'Master' : 2, 'Unknown' : -1})
data['internet_quality'] = data['internet_quality'].replace({'Poor' : 0, 'Average' : 1, 'Good' : 2})

# Droping the student_id column before taking correlation of the dataframe
data = data.drop('student_id', axis=1)

# Calculating correlation
correlation = data.corr()

# Analysing the correlation with exam_score
print(" --- Correlation with Exam Score --- ")
corr_with_exam_score = correlation.sort_values(by='exam_score')
print(corr_with_exam_score)
print()

# Group comparisons
display_data = data.copy()
display_data['part_time_job'] =  display_data['part_time_job'].replace({1 : 'Yes', 0 : 'No'})
display_data['extracurricular_participation'] =  display_data['extracurricular_participation'].replace({1 : 'Yes', 0 : 'No'})
display_data['gender'] = display_data['gender'].replace({0 : 'Male', 1 : 'Female', 2 : 'Other'})
print(" --- Group Comparisons --- ")
grouping = display_data.groupby(['gender', 'part_time_job', 'extracurricular_participation'])['exam_score'].mean()
print(grouping)
print()

# Key Insights and Recommendations
print(" --- Key Insights --- ")
print()
print("1. netflix hours and social media hours have a strong negative correaltion with the exam score")
print("2. gender and extracurricular participation have a very weak positive correaltion with the exam score")
print("3. Whereas factors like mental health rating and study hours have a very strong positive correlation with the exam score")
print("4. By looking at the grouped data, we can see that the individuals (regardless of their gender) who dont have a part time job(~ 70) have a better average score as compared to the individuals having a part time job(~ 65)")
print()
print(" --- Recommendations --- ")
print()
print("1. Students should limit their screen time to improve their concentration on exams")
print("2. If possible, students should prioritize their mental health and study hours over taking on a part time job")
