from pydantic import Field, BaseModel, ConfigDict
from typing import Optional, List

#pydantic model for prediction response

class PredictionResponse(BaseModel):
    premium_category: str = Field(..., description="Predicted health insurance premium category", examples=["medium"])
    confidence: float = Field(...,ge=0,le=1, description="Confidence level of the prediction", examples=[0.85])
    class_probabilities: Optional[List[float]] = Field(None, description="Probabilities for each class label", examples=[{"low": 0.1, "medium": 0.2, "high": 0.7}])

    model_config = ConfigDict(
            json_schema_extra={
                "example": {
                    "premium_category": "medium",
                    "confidence": 0.85,
                    "class_probabilities": {
                        "low": 0.1,
                        "medium": 0.2,
                        "high": 0.7
                    }
                }
            }
        )