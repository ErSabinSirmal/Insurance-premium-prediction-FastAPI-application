from pydantic import BaseModel, field_validator, Field, computed_field
from typing import Literal, Annotated

# pydantic model for input data.

class UserInput(BaseModel):

    age:Annotated[int, Field(..., gt=0, lt=120, description="Age of the user",examples = [30] )]

    weight:
    height:
    income_lpa:
    smoker:
    city:
    occupation: