import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

authors = pd.read_csv("gutenberg_authors.csv")
languages = pd.read_csv("gutenberg_languages.csv")
metadata = pd.read_csv("gutenberg_metadata.csv")



def plot_translations(over="birth_century"):


    # Merge metadata with authors (on gutenberg_author_id)
    df = metadata.merge(authors, on="gutenberg_author_id", how="left")

    # Merge with languages (on gutenberg_id)
    df = df.merge(languages, on="gutenberg_id", how="left")

    # Ensure birthdate is numeric (convert from string or leave as int)
    df["birth_year"] = pd.to_numeric(df["birthdate"], errors="coerce")

    # Drop missing years
    df = df.dropna(subset=["birth_year"])

    # Compute birth century
    df["birth_century"] = (df["birth_year"] // 100) * 100

    # Count unique languages per author
    author_langs = df.groupby(["gutenberg_author_id", "birth_century"])["total_languages"].nunique().reset_index(name="total_languages")

    # Average number of languages by century
    century_avg = author_langs.groupby("birth_century")["total_languages"].mean().reset_index()

    # Plot
    plt.figure(figsize=(10,6))
    sns.barplot(data=century_avg, x="birth_century", y="total_languages", ci=95)
    plt.xlabel("Birth Century")
    plt.ylabel("Average Number of Languages (per Author)")
    plt.title("Average Translation Count by Author Birth Century")
    plt.show()
