# Netflix Data Analysis

## Project Overview
This project explores the Netflix Titles dataset to understand trends in Netflix content such as content growth over time, distribution of movies vs TV shows, and which countries produce the most Netflix content.

The goal of this project is to practice **Exploratory Data Analysis (EDA)** using Python.

## Dataset
Source: Kaggle – Netflix Titles Dataset

The dataset contains information about Netflix movies and TV shows including:

- Title
- Director
- Cast
- Country
- Release Year
- Duration
- Genre

Dataset size:
- Rows: 8807
- Columns: 12

## Tools and Libraries
This project was implemented using:

- Python
- Pandas
- Matplotlib

## Data Cleaning
The following preprocessing steps were performed:

- Removed rows with missing values in the **duration** column
- Filled missing **country** values with `"Unknown"`
- Extracted numeric duration values from the `duration` column

## Analysis Performed

The following analyses were performed on the dataset:

- Distribution of Movies vs TV Shows on Netflix
- Netflix content growth by release year
- Top countries producing Netflix content
- Most common genres on Netflix
- Average movie duration

## Key Insights

- Netflix contains significantly more Movies than TV Shows.
- The number of titles released increased rapidly after 2015.
- The United States produces the highest number of Netflix titles.
- Drama and International Movies are among the most common genres.
Example:

```python
df["duration_num"] = df["duration"].str.extract("(\d+)").astype(int)
```

## Author
Sarthak Gandhi