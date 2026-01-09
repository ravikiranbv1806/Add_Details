
import json
from fastapi import FastAPI,Request, HTTPException
from pydantic import BaseModel
import psycopg2
import uvicorn
import config

app = FastAPI()

class UserCreate(BaseModel):
    name : str
    email : str
    message : str

@app.post("/add_users/")
def create_user(user: UserCreate):
    try:
        conn = config.get_db_connection()
        cur = conn.cursor()

        user_json = json.dumps(user.dict())

        cur.execute(
            "CALL screening_pc(%s::jsonb)",
            (user_json,)
        )
        conn.commit()
        cur.close()
        conn.close()

        return {"message": "User created using JSON procedure"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, port=8080, host='localhost')