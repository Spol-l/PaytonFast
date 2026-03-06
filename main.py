from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from starlette.responses import HTMLResponse, JSONResponse, Response, PlainTextResponse

app=FastAPI()

@app.get("/")
def read_root():
    data = {"message":"Hello ABOBA.com"}
    json_data = jsonable_encoder(data)
    return JSONResponse(content=json_data)
@app.get("/contact")
def contact():
    data="вы попали на страницу контакт"
    return PlainTextResponse(content=data,media_type="text/plain")
@app.get("/text",response_class=PlainTextResponse)
def root_text():
    return "Hello ABOBBBBBOOOOO.cooommm"
@app.get("/users/{id}")
def get_user(id: int):
    return {"id_users":id}
