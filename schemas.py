from pydantic import BaseModel, Field




url = "https://api.coingecko.com/api/v3/simple/price"

class Coin(BaseModel):
    name: str
