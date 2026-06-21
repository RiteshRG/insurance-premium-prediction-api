from pydantic import BaseModel, Field
from typing import Dict


class PredictionResponse(BaseModel):
    predicted_category : str = Field(
        ..., description="The predicted insurance Premium category", example="High"

    )

    confidence: float = Field(..., description="Model's confidence score fro the predicted class (range: 0 to 1)")

    class_probabilities: Dict[str,str] = Field(
        ...,
        description="Probability distribution across all the possible classes",
        example= {
      "Low": 0.04,
      "Medium": 0.07,
      "High": 0.89
    }


    )
