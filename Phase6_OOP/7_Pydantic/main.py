from email.policy import default
from pydantic import BaseModel,Field

class AssistantConfig(BaseModel):

    name: str 
    model: str 

    temperature: float = Field(ge=0,le=2)
    max_token: int  = Field(gt=2)
    
    description: str | None = None
    default_parameter:str = "Mai default hu"

# Normal Python class → You generally define __init__() yourself.

# Pydantic BaseModel → Pydantic provides initialization and validation
# based on your declared fields.


config = AssistantConfig(
    name="Tejas AI",
    model="example-model",
    temperature = 0.7,
    max_token=1000
)

print(config.name)
print(config.temperature)
print(config.default_parameter)

config_data = config.model_dump()

print(config_data)

json_data = config.model_dump_json()

print(json_data)