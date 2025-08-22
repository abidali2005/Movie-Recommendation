import pandas as pd
from app.models import preds_df, movies, ratings
from sklearn.preprocessing import MinMaxScaler
def recommend_movies(user_id, num_recommendations=10):
    """
    Recommend top N movies for a given user.
    """
    # Row index of the user in preds_df
    user_row_number = user_id - 1  
    sorted_user_preds = preds_df.iloc[user_row_number].sort_values(ascending=False)

    # Convert predictions into DataFrame
    preds_df_user = pd.DataFrame({
        "movieId": preds_df.columns,
        "PredictedRating": sorted_user_preds.values
    })

    # Get user’s watched movies
    user_data = ratings[ratings.userId == user_id]
    user_history = user_data.merge(movies, on="movieId")

    # Recommend movies not already rated
    recommendations = (
        movies[~movies["movieId"].isin(user_history["movieId"])]
        .merge(preds_df_user, on="movieId")
        .sort_values("PredictedRating", ascending=False)
        .head(num_recommendations)
    )
    scaler = MinMaxScaler(feature_range=(1, 5))
    recommendations["PredictedRating"] = scaler.fit_transform(
        recommendations[["PredictedRating"]]
    ).round().astype(int)

    return {
        "watched": user_history[["movieId", "title", "rating"]].to_dict(orient="records"),
        "recommendations": recommendations[["movieId", "title", "PredictedRating"]].to_dict(orient="records")
    }
