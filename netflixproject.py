

import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("netflix_titles.csv")

# Dataset overview
print(df.shape)
print(df.info())

# Missing values
print(df.isnull().sum())

# Data cleaning
df.dropna(subset=["duration"], inplace=True)
df["country"] = df["country"].fillna("Unknown")

# Type distribution
print(df["type"].value_counts())

#Extract numeric values.
df["duration_num"] = df["duration"].str.extract("(\d+)").astype(int)
#average movie length
print(df[df["type"] == "Movie"]["duration_num"].mean())
#maximum movie length
print(df[df["type"] == "Movie"]["duration_num"].max())
#average tv shows length
print(df[df["type"] == "TV Show"]["duration_num"].mean())


#Movies vs TV Shows
type_counts = df["type"].value_counts()

plt.figure()
plt.bar(type_counts.index, type_counts.values)
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Type")
plt.ylabel("Count")
plt.show()

#Netflix Growth Over Time
year_counts = df["release_year"].value_counts().sort_index()

plt.figure()
plt.plot(year_counts.index, year_counts.values)
plt.title("Netflix Content Growth Over Time")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.show()

#Top Countries
top_countries = df["country"].value_counts().head(10)

plt.figure()
plt.barh(top_countries.index, top_countries.values)
plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Number of Titles")
plt.show()


