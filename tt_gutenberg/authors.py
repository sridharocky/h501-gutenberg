from .utils import load_gutenberg_df

def list_authors(by_languages=True, alias=True):
    """
    Return list of author aliases sorted by translation count.
    """
    df = load_gutenberg_df()

    # Keep only rows with alias if requested
    if alias and "alias" in df.columns:
        df = df[df["alias"].notna()]

    # Use translation_count column if present, else just count rows
    if "translation_count" in df.columns:
        counts = df.groupby("alias")["translation_count"].sum()
    else:
        counts = df.groupby("alias").size()

    counts = counts.sort_values(ascending=False)
    #print(counts.head())
    print(counts.index.tolist())
    return counts.index.tolist()

list_authors(by_languages=True, alias=True)
print("Loaded and ran list_authors function")
