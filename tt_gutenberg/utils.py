import pandas as pd

def load_gutenberg_df():
    url = "https://raw.githubusercontent.com/rfordatascience/tidytuesday/refs/heads/main/data/2025/2025-06-03/gutenberg_authors.csv"
    print("Loading data from:", url)
    return pd.read_csv(url)

load_gutenberg_df()