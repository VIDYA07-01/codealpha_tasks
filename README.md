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
