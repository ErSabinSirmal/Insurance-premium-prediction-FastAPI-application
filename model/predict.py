
def predict_output(user_input: dict) -> dict:
    """
    Temporarily generate a dummy health insurance
    premium prediction.

    This function is only for testing the FastAPI API.
    It does not use a trained machine learning model.

    Args:
        user_input (dict): Validated user information.

    Returns:
        dict: Dummy prediction response.
    """

    # Temporary dummy prediction
    predicted_class = "medium"

    # Temporary confidence score
    confidence = 0.85

    # Temporary probabilities for each class
    class_probs = {
        "low": 0.10,
        "medium": 0.85,
        "high": 0.05
    }

    # Return prediction results
    return {
        "premium_category": predicted_class,
        "confidence": confidence,
        "class_probabilities": class_probs
    }
