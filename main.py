import pandas as pd
import matplotlib.pyplot as plt
import os

# Create images folder
os.makedirs("images", exist_ok=True)

# -------------------------------
# Load dataset
# -------------------------------
df = pd.read_csv("data/netflix_titles.csv")

# -------------------------------
# Data Cleaning
# -------------------------------
df.dropna(subset=['country', 'rating', 'duration'], inplace=True)

df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['year_added'] = df['date_added'].dt.year
df['month_added'] = df['date_added'].dt.month

# -------------------------------
# PIE CHART → Movies vs TV Shows
# -------------------------------
type_counts = df['type'].value_counts()

plt.figure()
type_counts.plot(kind='pie', autopct='%1.1f%%')
plt.title("Movies vs TV Shows")
plt.ylabel("")
plt.savefig("images/pie_movies_tvshows.png")
plt.close()

# -------------------------------
# BAR → Top Countries
# -------------------------------
countries = df['country'].str.split(',').explode()
top_countries = countries.value_counts().head(10)

plt.figure()
top_countries.plot(kind='bar')
plt.title("Top 10 Countries")
plt.xticks(rotation=45)
plt.savefig("images/bar_countries.png")
plt.close()

# -------------------------------
# BAR → Top Genres
# -------------------------------
genres = df['listed_in'].str.split(',').explode()
top_genres = genres.value_counts().head(10)

plt.figure()
top_genres.plot(kind='bar')
plt.title("Top Genres")
plt.xticks(rotation=45)
plt.savefig("images/bar_genres.png")
plt.close()

# -------------------------------
# LINE → Content Added Over Years
# -------------------------------
year_counts = df['year_added'].value_counts().sort_index()

plt.figure()
year_counts.plot(kind='line', marker='o')
plt.title("Content Added Over Years")
plt.xlabel("Year")
plt.ylabel("Count")
plt.savefig("images/line_years.png")
plt.close()

# -------------------------------
# BAR → Ratings Distribution
# -------------------------------
ratings = df['rating'].value_counts()

plt.figure()
ratings.plot(kind='bar')
plt.title("Ratings Distribution")
plt.xticks(rotation=45)
plt.savefig("images/ratings.png")
plt.close()

# -------------------------------
# GROUPED LINE → Movies vs TV Shows Trend
# -------------------------------
type_year = df.groupby(['year_added', 'type']).size().unstack()

plt.figure()
type_year.plot()
plt.title("Movies vs TV Shows Over Years")
plt.xlabel("Year")
plt.ylabel("Count")
plt.savefig("images/type_trend.png")
plt.close()

# -------------------------------
# BOX + HIST → Movie Duration
# -------------------------------
movies = df[df['type'] == 'Movie'].copy()
movies['duration'] = movies['duration'].str.replace(' min', '').astype(float)

# Boxplot
plt.figure()
plt.boxplot(movies['duration'])
plt.title("Movie Duration Distribution")
plt.ylabel("Minutes")
plt.savefig("images/boxplot_duration.png")
plt.close()

# Histogram
plt.figure()
plt.hist(movies['duration'], bins=20)
plt.title("Movie Duration Histogram")
plt.xlabel("Minutes")
plt.ylabel("Frequency")
plt.savefig("images/hist_duration.png")
plt.close()

# -------------------------------
# BOX → Movie vs TV Duration Comparison
# -------------------------------
tv = df[df['type'] == 'TV Show'].copy()
tv['duration'] = tv['duration'].str.replace(' Seasons', '').str.replace(' Season', '')
tv['duration'] = tv['duration'].astype(float)

plt.figure()
plt.boxplot([movies['duration'], tv['duration']], labels=['Movies', 'TV Shows'])
plt.title("Duration Comparison")
plt.savefig("images/duration_comparison.png")
plt.close()

# -------------------------------
# LINE → Avg Movie Duration Over Years
# -------------------------------
avg_duration = movies.groupby('release_year')['duration'].mean()

plt.figure()
avg_duration.plot()
plt.title("Average Movie Duration Over Years")
plt.xlabel("Year")
plt.ylabel("Minutes")
plt.savefig("images/avg_duration.png")
plt.close()

# -------------------------------
# BAR → Monthly Content Addition
# -------------------------------
monthly = df['month_added'].value_counts().sort_index()

plt.figure()
monthly.plot(kind='bar')
plt.title("Content Added by Month")
plt.xlabel("Month")
plt.ylabel("Count")
plt.savefig("images/monthly.png")
plt.close()

# -------------------------------
# PIE → Old vs New Content
# -------------------------------
df['content_age'] = 2026 - df['release_year']

old = df[df['content_age'] > 10].shape[0]
new = df[df['content_age'] <= 10].shape[0]

plt.figure()
plt.pie([old, new], labels=['Old (>10 yrs)', 'New'], autopct='%1.1f%%')
plt.title("Old vs New Content")
plt.savefig("images/old_vs_new.png")
plt.close()

# -------------------------------
# TOP DIRECTORS
# -------------------------------
directors = df['director'].dropna().str.split(',').explode()
top_directors = directors.value_counts().head(10)

plt.figure()
top_directors.plot(kind='bar')
plt.title("Top Directors")
plt.xticks(rotation=45)
plt.savefig("images/top_directors.png")
plt.close()

# -------------------------------
# PRINT INSIGHTS
# -------------------------------
print("Top 5 Countries:\n", top_countries.head())
print("\nTop 5 Genres:\n", top_genres.head())
print("\nTop Ratings:\n", ratings.head())

print("\nAnalysis Completed. Graphs saved in 'images' folder.")