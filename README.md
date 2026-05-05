# Netflix Movies and TV Shows Data Analysis

## Overview

This study focuses on analyzing the Netflix Movies and TV Shows dataset using Python. The goal is to explore the dataset, extract meaningful insights, and visualize patterns using data analysis and plotting techniques.

The analysis is performed using the libraries `pandas` for data manipulation and `matplotlib` for data visualization. Various types of graphs such as pie charts, bar charts, line plots, box plots, and histograms are generated to better understand the dataset.

---

## Dataset

The dataset used in this study contains information about Netflix content, including:

* Title
* Type (Movie or TV Show)
* Director
* Country
* Date added to Netflix
* Release year
* Rating
* Duration
* Genre (listed_in)

The dataset file used is:

netflix_titles.csv

---

## Technologies Used

* Python
* pandas
* matplotlib

---

## Project Structure

Netflix_Project/

* data/

  * netflix_titles.csv
* images/

  * (all generated graphs are saved here)
* main.py
* README.md

---

## Data Cleaning

Before performing analysis, the following preprocessing steps were applied:

* Removed rows with missing values in country, rating, and duration columns.
* Converted the "date_added" column into datetime format.
* Extracted year and month from the date_added column.
* Cleaned the duration column to extract numeric values for analysis.

---

## Visualizations and Insights

### 1. Movies vs TV Shows (Pie Chart)

This chart shows the proportion of Movies and TV Shows available on Netflix.

It helps in understanding the overall content distribution. Typically, Netflix contains more movies than TV shows, which reflects its early focus on film content.

---

### 2. Top 10 Countries Producing Content (Bar Chart)

This graph displays the countries that contribute the most content to Netflix.

The data is processed by splitting multiple countries listed in a single entry. This visualization highlights which regions dominate Netflix’s content production.

---

### 3. Top Genres on Netflix (Bar Chart)

This graph shows the most common genres available on Netflix.

It provides insight into audience preferences and the type of content Netflix prioritizes, such as dramas, comedies, or documentaries.

---

### 4. Content Added Over Years (Line Plot)

This plot represents how many titles were added to Netflix each year.

It helps identify growth trends. A sharp increase in recent years indicates rapid content expansion.

---

### 5. Ratings Distribution (Bar Chart)

This graph shows the distribution of content ratings such as TV-MA, PG, and others.

It helps understand the target audience of Netflix. A higher count of mature ratings indicates a focus on adult viewers.

---

### 6. Movies vs TV Shows Over Time (Grouped Line Plot)

This visualization compares how the number of Movies and TV Shows added has changed over the years.

It helps identify whether Netflix is shifting focus from movies to TV shows or maintaining a balance.

---

### 7. Movie Duration Distribution (Box Plot)

This box plot shows the spread of movie durations.

It helps identify:

* Median duration
* Range of durations
* Presence of outliers (very short or very long movies)

---

### 8. Movie Duration Histogram

This histogram shows how movie durations are distributed.

It helps understand which duration range is most common, such as 90–120 minutes.

---

### 9. Movie vs TV Show Duration Comparison (Box Plot)

This comparison shows how movie durations differ from TV show durations (in seasons).

It highlights differences in content format and length.

---

### 10. Average Movie Duration Over Years (Line Plot)

This graph shows how the average duration of movies has changed over time.

It helps identify trends such as whether movies are becoming longer or shorter.

---

### 11. Content Added by Month (Bar Chart)

This graph shows how many titles were added in each month.

It helps identify seasonal patterns, such as whether Netflix releases more content during specific times of the year.

---

### 12. Old vs New Content (Pie Chart)

This chart compares older content (more than 10 years old) with newer content.

It provides insight into whether Netflix focuses more on recent releases or older titles.

---

### 13. Top Directors (Bar Chart)

This graph shows the most frequent directors on Netflix.

It highlights influential creators and those with the highest number of titles on the platform.

---

## How to Run the Project

1. Install required libraries:

pip install pandas matplotlib numpy seaborn

2. Place the dataset inside the data folder.

3. Run the script:

python main.py

4. All graphs will be saved in the images folder.

---
