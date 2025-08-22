import pickle
import pandas as pd

# Load saved model predictions
with open("preds.pkl", "rb") as f:
    preds_df = pickle.load(f)

# Load movies and ratings data
movies = pd.read_csv("movies.csv")
ratings = pd.read_csv("ratings.dat", sep="::", engine="python",
                      names=["userId", "movieId", "rating", "timestamp"])
