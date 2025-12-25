from pydantic import BaseModel

# we put Request into its own file, to prevent circular dependencies that occur when it's in server.py
class Request(BaseModel):
    prompt: str
    max_tokens: int
    temperature: float
    stream: bool