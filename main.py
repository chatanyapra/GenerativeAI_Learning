from model import model
from pydantic import BaseModel, Field


# 1️⃣ Define structure
class Person(BaseModel):
    name: str = Field(description="Name of the person")
    age: int = Field(description="Age of the person")
    city: str = Field(description="City where the person lives")


# 2️⃣ Attach structured output directly to model
structured_model = model.with_structured_output(Person)


# 3️⃣ Run example
if __name__ == "__main__":
    text_input = "Rahul is 22 years old and lives in Delhi."

    result = structured_model.invoke(text_input)

    print("Structured Output:")
    print(result)