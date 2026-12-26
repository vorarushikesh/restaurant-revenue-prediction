from pydantic import BaseModel, computed_field, field_validator, Field
from typing import Literal, Annotated

class UserInput(BaseModel):
    Number_of_Customers : Annotated[int, Field(..., gt=0, lt=100, description="No. of customer")]
    Menu_Price : Annotated[float, Field(..., gt=0, description="Price")]
    Marketing_Spend : Annotated[float, Field(..., gt=0, description="Marketing cost")]
    Cuisine_Type : Annotated[Literal["Italian", "Japanese", "American", "Mexican"], 
                    Field(..., description="Cuisine type")]
    Average_Customer_Spending : Annotated[float, Field(..., gt=0, description="Average Spending time")]
    Promotions : Annotated[Literal[0, 1], Field(...)]
    Reviews : Annotated[int, Field(..., gt=0, description="Total reviews")]

    