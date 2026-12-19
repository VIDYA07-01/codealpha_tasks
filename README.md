Teen Mental Health Data Analysis

About the Project

This project focuses on analyzing a Teen Mental Health dataset containing 1,200 participants. The main objective is to explore the dataset and understand patterns related to social media usage, sleep, physical activity, stress, anxiety, and depression labels.

I used Python libraries to perform Exploratory Data Analysis (EDA), statistical analysis, and data visualization.

Tools and Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Visual Studio Code

Task 2: Exploratory Data Analysis (EDA)

In this task, I explored the dataset to understand its structure, identify patterns, and check data quality.

The following activities were performed:

- Loaded and viewed the dataset.
- Checked the number of rows and columns.
- Examined column names and data types.
- Generated statistical summaries.
- Checked missing values and duplicate records.
- Analyzed numerical and categorical columns.
- Studied relationships between selected variables.
- Performed correlation analysis and hypothesis testing.
- Checked for potential outliers.

Task 3: Data Visualization

In this task, I created different charts and graphs using Matplotlib and Seaborn to understand and present the data clearly.

The visualizations include:

- Age Distribution
- Daily Social Media Usage Distribution
- Sleep Hours Distribution
- Stress Level Distribution
- Anxiety Level Distribution
- Physical Activity Distribution
- Depression Label Distribution
- Social Media Usage vs Sleep Hours
- Sleep Hours by Social Media Usage Level
- Social Media Platform Usage by Gender
- Stress Level vs Anxiety Level
- Correlation Heatmap

Key Findings

During my analysis, I observed a few interesting patterns in the Teen Mental Health dataset.

1. Social Media Usage and Sleep: The average daily social media usage was around 4.54 hours, while the average sleep duration was around 6.45 hours. I also checked the relationship between these two variables. The correlation was -0.009, which shows almost no linear relationship in this dataset.

2. Stress and Anxiety: The average stress level was 5.45, and the average anxiety level was 5.64. These values helped me understand the overall stress and anxiety levels recorded in the dataset.

3. Depression Label Distribution: I noticed that most records belonged to label 0, while only a small number belonged to label 1. This shows that the dataset has an imbalance in its depression labels.

4. Social Media Platforms: Instagram had the highest number of users compared to TikTok and the use of both platforms.

5. Sleep and Depression Labels: When comparing the average sleep hours, I found that records with label 1 had lower average sleep hours than records with label 0.

All generated visualization images are stored in the "Visualization" folder.

Key Findings

Based on the analysis, the following findings were observed:

- The dataset contains 1,200 participants aged between 13 and 19 years.
- Average daily social media usage is approximately 4.54 hours.
- Average sleep duration is approximately 6.45 hours.
- Average stress level is 5.45.
- Average anxiety level is 5.64.
- The depression label is highly imbalanced, with 1,169 records labelled 0 and 31 records labelled 1.
- Participants with depression label 1 have higher average social media usage, stress, and anxiety scores, and lower average sleep duration in this dataset.
- Social media usage and sleep hours show a very weak linear correlation.

Project Structure

Teen_Mental_Health_analysis/
│
├── .gitignore
├── mental_health_analysis.py
├── Teen_Mental_Health_Dataset.csv
├── README.md
│
└── Visualization/
    ├── age_distribution.png
    ├── social_media_usage_distribution.png
    ├── sleep_hours_distribution.png
    ├── stress_level_distribution.png
    ├── anxiety_level_distribution.png
    ├── physical_activity_distribution.png
    ├── depression_label_distribution.png
    └── Other analysis charts

Conclusion

Through this project, I learned how to explore a dataset, perform data quality checks, calculate statistical values, analyze relationships, and create visualizations using Python.

The analysis helped me understand patterns among different variables in the dataset. It also gave me practical experience with Pandas, NumPy, Matplotlib, Seaborn, and statistical analysis.

The results show associations and differences within this dataset, but they do not prove cause and effect. The depression labels should not be treated as medical diagnoses.

Learning Outcomes

- Gained practical experience in Exploratory Data Analysis.
- Learned how to work with real-world-style datasets using Pandas.
- Practiced statistical analysis and correlation.
- Learned to create charts using Matplotlib and Seaborn.
- Improved my understanding of data interpretation and visualization.
