from flask import Blueprint, request, jsonify
from app.services import recommend_movies
from app.models import movies, ratings, preds_df   # load data

# Define a Blueprint for recommendation routes
recommend_bp = Blueprint("recommend", __name__)

@recommend_bp.route("/recommend", methods=["GET"])
def recommend():
    try:
        # get user_id from query params (example: /recommend?user_id=1)
        user_id = int(request.args.get("user_id", 1))
        num = int(request.args.get("num", 10))

        # call service
        result = recommend_movies(user_id, num)
        user_history = result["watched"]
        recommendations = result["recommendations"]

        # format response as JSON
        response = {
            "user_id": user_id,
            "history": user_history,
            "recommendations": recommendations,
        }

        return jsonify(response)

    except Exception as e:
        return jsonify({"error": str(e)}), 500
