from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome FastAPI"}

#127.0.0.1:8000/about
@app.get("/about")
def about():
    return {"about": "this website is about ecommerce"}

#127.0.0.1:8000/contact
@app.get("/contact")
def contact():
    return {"contact": "thank you so "}