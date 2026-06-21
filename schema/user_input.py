#Pydantic model to validate incoming data
from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Literal, Annotated
from config.city_tier import tier_1_cities, tier_2_cities

class UserInput(BaseModel):
   age: Annotated[int, Field(..., gt=0,lt=120,description='Age of the user')]
   weight: Annotated[float, Field(..., gt=0,description='weight of the user in kg')]
   height: Annotated[float, Field(..., gt=0,lt=2.5, description='height of the user in meters')]
   income_lpa:  Annotated[float, Field(..., gt=0, description='Annual salary of the user in LPA')]
   smoker: Annotated[bool, Field(..., description='Is user a somker')]
   city: Annotated[str, Field(..., description='The city that user belong to')]
   occupation: Annotated[Literal[0,1,2,3,4,5,6,7,8,9,10], Field(..., description='Occupation of the user')]

   @field_validator('city')
   @classmethod
   def normalize_city(cls, v:str) -> str:
      v = v.strip().title()
      return v

   @computed_field
   @property
   def bmi(self) -> float:
       bmi = self.weight/(self.height**2)
       return bmi
    
   @computed_field
   @property
   def lifestyle_risk(self) -> int:
       if self.smoker and self.bmi > 30:
            return 2
       elif self.smoker and self.bmi > 27:
            return 1
       else:
            return 0

   @computed_field
   @property 
   def age_group(self)->int:
       if self.age < 25:
        return 0
       elif self.age < 45:
        return 1
       elif self.age < 60:
        return 2
       else:
        return 3
       

   @computed_field
   @property  
   def city_tier(self)->int:
       if self.city in tier_1_cities:
        return 1
       elif self.city in tier_2_cities:
        return 2
       else:
        return 3
