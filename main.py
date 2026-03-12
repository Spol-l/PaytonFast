from fastapi import FastAPI, Path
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
@app.get("/users_id/{id}")
def get_user(id: int):
    return {"id_users":id}
@app.get("/users/admin")
def get_admin():
    return{"Hello":"Aboba"}
@app.get("/users/{name}")
def users(name: str):
    return{"user_name":name}
@app.get("/users_name/{name}")
def users(name:str =Path(min_length=3, max_length=20)):
    return {"name":name}
@app.get("/users_age/{age}")
def users(age:int =Path(ge=18, lt=111)):
    return {"age":age}
@app.get("/user/add")
def get_mode(name, age):
    return {"users_name":name,"user_age":age}
@app.get("/users_min")
def get_more(name ="Undefind", age = 18):
    return {"user_name":name,"user_age":age}
@app.get("/users_minn")
def get_moge(name: str, age: int = 18):
    return {"user_name":name,"user_age":age}
@app.get("/categories/{category_id}/products")
def get_mode():
