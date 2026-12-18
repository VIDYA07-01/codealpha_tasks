#TASK 2
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr

df = pd.read_csv("Teen_Mental_Health_Dataset.csv")

#first 5 data
print(df.head())

#shape = dimensions of dataset
print("data set shape:",df.shape)

#column name
print("Column Names:",df.columns.tolist())

#data information
print("dataset information:")
df.info()

#statistical information
print("statistical summary:" )
print(df.describe(include="all"))#all categorical column

#DATA QULITY CHECK
#missing values
print("missing values:",df.isnull().sum())

#duplicates
print("Duplicate values:",df.duplicated().sum())

#unique values
print("unique values:",df.nunique())


# Outlier Detection using IQR method

print("\nOUTLIER DETECTION")
numerical_columns=[
    "age",
    "daily_social_media_hours",
    "sleep_hours",
    "physical_activity",
    "anxiety_level",
    "addiction_level",
    "stress_level"
]
for column in numerical_columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR
    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]
    print("\nColumn:", column)
    print("Number of outliers:", len(outliers))
#gender distribution
print("\ngender distribution", df["gender"].value_counts())
print("\ngender percentage", df["gender"].value_counts(normalize=True)*100)

#identify categorial data
categorical_columns = df.select_dtypes(include=["object","string","category"]).columns

for column in categorical_columns:
    print("\nColumn", column)
    print(df[column].value_counts())

#univarite analysis
for column in numerical_columns:
    print("\n",column,"Analytics")
    print("Average :",df[column].mean())
    print("Median :",df[column].median())
    print(" Minimum :",df[column].min())
    print(" Maximum :",df[column].max())

#Depression label analysis
print("\nDipression label distibution")
print(df["depression_label"].value_counts())
print("\n dipression label percentage")
print(df["depression_label"].value_counts(normalize=True)*100)

#correlation
correlation = df["daily_social_media_hours"].corr(df["sleep_hours"])
print("correlation between social media usage and sleep hours:", round(correlation,3))

correlation2 = df["stress_level"].corr(df["anxiety_level"])
print("correlation between stress and anxiety:", round(correlation2,3))


# Hypothesis Testing

correlation, p_value = pearsonr(
    df["daily_social_media_hours"],
    df["sleep_hours"]
)

print("\nHYPOTHESIS TESTING")
print("Correlation:", round(correlation, 3))
print("P-value:", round(p_value, 4))

if p_value < 0.05:
    print("Reject the null hypothesis.")
    print("There is a statistically significant linear relationship.")
else:
    print("Fail to reject the null hypothesis.")
    print("There is not enough evidence of a linear relationship.")

#Bivariate analysis
# social media vs sleep hours
plt.figure(figsize=(8,5))
sns.regplot(
    data= df,
    x="daily_social_media_hours",
    y= "sleep_hours",
    scatter_kws={"alpha": 0.3, "s":18},
    line_kws={"color":"red"}
)
plt.title("Social media usage VS Sleep hours")
plt.xlabel("Daily socialmedia usage(Hours)")
plt.ylabel("sleep hours")
plt.tight_layout()
plt.savefig("Visualization/usage_vs_sleep.png",dpi=200)
plt.show()

#divide usage into three categories
df["usage_tier"]=pd.cut(
    df["daily_social_media_hours"],
    bins=[0,3,5.5,24],
    labels=["low(<3h)","medium(3-5.5h)","high(>5.5h)"],
    include_lowest=True
)
plt.figure(figsize=(8,5))
sns.boxplot(
    data= df,
    x="usage_tier",
    y= "sleep_hours",
)
plt.title(" Sleep hours vs social media usage level")
plt.xlabel("Daily usage")
plt.ylabel("sleep hours")
plt.tight_layout()
plt.savefig("Visualization/sleep_by_usage_tier.png",dpi=200)
plt.show()

#gender vs platform usage
plt.figure(figsize=(8,5))
ax= sns.countplot(
    data = df,
    x="gender",
    hue ="platform_usage"
)
ax.set_title("Social media usage by gender")
ax.set_xlabel("Gender")
ax.set_ylabel("number of participants")

for container in ax.containers:
    ax.bar_label(container,fontsize=9)
plt.legend(title = "platform")
plt.tight_layout()
plt.savefig("Visualization/platform_by_gender.png",dpi=200)
plt.show()

#stress level by social media
ct=pd.crosstab(
    df["anxiety_level"],
    df["stress_level"]
).sort_index(ascending=False)
plt.figure(figsize=(7.5,5.5))
sns.heatmap(
    ct,
    annot=True,
    fmt="d",
    cmap="Blues"
)
plt.title(" Stress level vs anxiety level")
plt.ylabel("Anxiety level")
plt.xlabel("Stress level")
plt.tight_layout()
plt.savefig("Visualization/stress_by_anxiety.png",dpi=200)
plt.show()

#platform usage vs social iteraction
plt.figure(figsize=(8,5))
ax= sns.countplot(
    data = df,
    x="platform_usage",
    hue ="social_interaction_level",
    hue_order=["low","medium","high"]
)
ax.set_title("Intraction level by platform")
ax.set_xlabel("Social media platform")
ax.set_ylabel("number of participants")

for container in ax.containers:
    ax.bar_label(container,fontsize=9)
plt.legend(title = "Interaction level")
plt.tight_layout()
plt.savefig("Visualization/platform_by_interaction.png",dpi=200)
plt.show()


# #heatmap
numric_df = df.select_dtypes(include="number")
correlation_matrix = numric_df.corr()

plt.figure(figsize=(10,7))
sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    center=0,
    vmin=-1,
    vmax=1
)
plt.title("correlation Heatmap of teen mental health")
plt.xticks(rotation=45,ha="right")
plt.tight_layout()
plt.savefig("Visualization/correlation_heatmap.png",dpi=200,bbox_inches="tight")
plt.show()

# # EDA KEY FINDINGS
print("\n===== EDA KEY FINDINGS =====")

# Age range
print("1. Age Range:",
      df["age"].min(), "to", df["age"].max(), "years")

# Average values
print("2. Average Daily Social Media Usage:",
      round(df["daily_social_media_hours"].mean(), 2), "hours")

print("3. Average Sleep Duration:",
      round(df["sleep_hours"].mean(), 2), "hours")

print("4. Average Stress Level:",
      round(df["stress_level"].mean(), 2))

print("5. Average Anxiety Level:",
      round(df["anxiety_level"].mean(), 2))

print("6. Average Addiction Level:",
      round(df["addiction_level"].mean(), 2))

# Depression distribution
print("\n7. Depression Label Distribution:")
print(df["depression_label"].value_counts())

# Average statistics by depression label
cols = [
    "daily_social_media_hours",
    "sleep_hours",
    "stress_level",
    "anxiety_level"
]

print("\n8. Average Statistics by Depression Label:")

print(
    df.groupby("depression_label")[cols]
    .mean()
    .round(2)
)

print("\nEDA Completed Successfully!")

#------------------------------------------------------------------------------------------------------------------------
                                                     #TASK 3
#-------------------------------------------------------------------------------------------------------------------------

#  Age Distribution
plt.figure(figsize=(8, 5))
sns.histplot(
    data=df,
    x="age",
    discrete=True,
    color="skyblue"
)
plt.title("Age Distribution of Teenagers")
plt.xlabel("Age (Years)")
plt.ylabel("Number of Participants")
plt.tight_layout()
plt.savefig(
    "Visualization/age_distribution.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

#  Daily Social Media Usage Distribution

plt.figure(figsize=(8, 5))
sns.histplot(
    data=df,
    x="daily_social_media_hours",
    bins=10,
    kde=True
)
plt.title("Daily Social Media Usage Distribution")
plt.xlabel("Daily Social Media Usage (Hours)")
plt.ylabel("Number of Participants")

plt.tight_layout()
plt.savefig(
    "Visualization/social_media_usage_distribution.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

#  Sleep Hours Distribution

plt.figure(figsize=(8, 5))
sns.histplot(
    data=df,
    x="sleep_hours",
    bins=6,
    kde=True
)
plt.title("Sleep Hours Distribution Among Teenagers")
plt.xlabel("Sleep Hours")
plt.ylabel("Number of Teenagers")
plt.tight_layout()
plt.savefig(
    "Visualization/sleep_hours_distribution.png",
    dpi=300
)
plt.show()

#  Stress Level Distribution

plt.figure(figsize=(8, 5))
sns.countplot(
    data=df,
    x="stress_level",
    color="skyblue"
)
plt.title("Stress Level Distribution Among Teenagers")
plt.xlabel("Stress Level")
plt.ylabel("Number of Teenagers")
plt.tight_layout()
plt.savefig("Visualization/stress_level_distribution.png", dpi=300)
plt.show()

#  Anxiety Level Distribution

plt.figure(figsize=(8, 5))
sns.countplot(
    data=df,
    x="anxiety_level",
    color="skyblue"
)
plt.title("Anxiety Level Distribution Among Teenagers")
plt.xlabel("Anxiety Level")
plt.ylabel("Number of Teenagers")
plt.tight_layout()
plt.savefig("Visualization/anxiety_level_distribution.png", dpi=300)
plt.show()

#  Physical Activity Distribution

plt.figure(figsize=(8, 5))
sns.histplot(
    data=df,
    x="physical_activity",
    bins=8,
    kde=True,
    color="skyblue"
)
plt.title("Physical Activity Distribution Among Teenagers")
plt.xlabel("Physical Activity Level")
plt.ylabel("Number of Teenagers")
plt.tight_layout()
plt.savefig("Visualization/physical_activity_distribution.png", dpi=300)
plt.show()

#Depression Label Distribution

plt.figure(figsize=(8, 5))
sns.countplot(
    data=df,
    x="depression_label",
    color="skyblue"
)
plt.title("Depression Label Distribution")
plt.xlabel("Depression Label")
plt.ylabel("Number of Teenagers")
plt.xticks([0, 1], ["No (0)", "Yes (1)"])
plt.tight_layout()
plt.savefig("Visualization/depression_label_distribution.png", dpi=300)
plt.show()

# Check all saved visualization files

import os

files = os.listdir("Visualization")

print("Saved Visualization Files:")

for file in files:
    print(file)

    
# FINAL FINDINGS

print("\nPROJECT FINDINGS")
print("----------------")

print("1. The dataset contains 1200 teenage participants.")

print("2. Average daily social media usage is approximately 4.54 hours.")

print("3. Average sleep duration is approximately 6.45 hours.")

print("4. The depression label is highly imbalanced.")

print("5. Social media usage and sleep hours show a very weak linear correlation.")

print("\nPROJECT CONCLUSION")
print("------------------")
print("This project explored a dataset containing 1200 teenage participants.")

print("Exploratory Data Analysis helped us understand the dataset,")
print("identify patterns, and check data quality.")

print("Data visualization helped us present the information")
print("using different charts and graphs.")

print("The analysis showed that social media usage, sleep,")
print("stress, and other factors can be explored together.")

print("However, correlation does not prove cause and effect.")

print("The findings are based only on the available dataset")
print("and should not be treated as medical conclusions.")

print("\nProject completed successfully!")