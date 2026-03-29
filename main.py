from fastapi import FastAPI

app = FastAPI()


@app.get("/user")
def get_user_data():
    user = {
        'name':'raj',
        'age':19,
        'aim':'deploy first project on AWS'
    }
    return user
