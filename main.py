from fastapi import FastAPI
from schemas import Coin, url
import os
from dotenv import load_dotenv
import requests
from fastapi.responses import FileResponse

load_dotenv()


api_key = os.getenv("API_KEY")


app = FastAPI()



@app.get("/")
def read_index():
    return FileResponse("index.html")

@app.post("/",status_code=201)
def home(coin: Coin):
    

    headers = {"x-cg-pro-api-key": api_key}
    params = {"vs_currencies":"usd","ids":coin.name}
    data = requests.get(url=url, params=params, headers=headers).json()

    return data[coin.name.lower()]["usd"]