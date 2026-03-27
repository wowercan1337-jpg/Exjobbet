from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import mysql.connector
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="password own !",  // use own password 
        database="tractor_system",
        port=3306,
        autocommit=True
    )

@app.get("/api/machines")
def get_machines():
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM machines")
    data = cur.fetchall()
    cur.close(); db.close()
    return data

@app.get("/api/charging_stations")
def get_charging_stations():
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM charging_stations")
    data = cur.fetchall()
    cur.close(); db.close()
    return data

@app.get("/")
def index():
    return FileResponse("index.html")

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
