import csv, pathlib
def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
def load_sample(data_dir):
    d = pathlib.Path(data_dir)
    return {
        "campaigns": read_csv(d/"sample_campaigns.csv"),
        "search_terms": read_csv(d/"sample_search_terms.csv"),
        "creatives": read_csv(d/"sample_creatives.csv"),
        "landing_feed": read_csv(d/"sample_landing_feed.csv"),
        "competitors": read_csv(d/"sample_competitors.csv"),
    }
