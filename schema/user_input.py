from pydantic import BaseModel, field_validator, Field, computed_field
from typing import Literal, Annotated
from config.city_tier import tier_1_cities, tier_2_cities

# pydantic model for input data.

class UserInput(BaseModel):

    age: Annotated[int, Field(..., gt=0, lt=120, description="Age of the user",examples = [30] )]
    weight: Annotated[float,Field(..., gt=0, description="Weight of the user in kg", examples=[70.0])]
    height: Annotated[float,Field(...,gt=0,lt=2.5, description="Height of the users in meters",examples=[1.75])]
    income_lpa: Annotated[float,Field(...,gt=0,description="Income of the user in lakhs per anum",examples=[10.0])]
    smoker: Annotated[bool,Field(...,description="Is the user a smoker??",examples=[False])]
    city: Annotated[str,Field(...,description="City of the user",examples=["New York"])]
    occupation: Annotated[Literal['retired','freelancer','student','government_job','business_owner','unemployed','private_job'],Field(...,description="Occupation of the user",examples=["business_owner"])]

    @field_validator('city')
    @classmethod

    def validate_my_city(cls, v) ->str:
        v = v.strip().title()
        return v

    @computed_field
    @property   # This allows us to access the function
    #like an attribute instead of calling it like a regular method.
    def bmi(self) ->float:
        return self.weight / (self.height ** 2)

    @computed_field
    @property

    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi>30:
            return "high"
        elif self.smoker or self.bmi >24.9:
            return "medium"
        else:
            return "low"

    @computed_field
    @property

    def age_group(self)->str:
        if self.age < 25:
            return "young"
        elif self.age <45:
            return "adult"
        elif 45 <= self.age <= 65:
            return "middle aged"
        else:
            return "senior"

    @computed_field
    @property 

    def city_tier(self)->int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3
        