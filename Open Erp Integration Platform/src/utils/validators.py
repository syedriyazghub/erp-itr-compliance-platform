from pydantic import BaseModel, validator

class EmailValidator(BaseModel):
    email: str

    @validator("email")
    def check_email(cls, v):
        if "@" not in v:
            raise ValueError("Invalid email address")
        return v
